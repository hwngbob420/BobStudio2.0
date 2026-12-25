#!/usr/bin/env python3
"""words.json -> DRAFT semantic single-line caption cues (cues.json + captions.srt + review.txt).

Usage: python make_captions.py words.json OUT_PREFIX [--max-chars 46] [--fps 30] [--offset SECONDS]

The result is a draft. The stickman caption gate says automatic grouping is NOT semantic acceptance:
read review.txt, fix cue boundaries by editing cues.json, then rebuild the srt with --from-cues.

Accepted word formats: [{"word","start","end"}], [{"w","s","e"}], {"words":[...]}, whisper {"segments":[{"words":[...]}]}.
Times in seconds. `--offset` shifts a chapter's cues when joining the film.
"""
import argparse, json, re, sys

# words a cue should not END on (they belong to the next phrase) ...
STRAND_END = set("""a an the of to in on at by for with from into onto over under about as than that this these those
his her its their our your my and but or nor so if when while because though although which who whom whose is are was
were be been being not no than then""".split())
# ... and a cue should not START on a closing particle
STRAND_START = set("""s ll ve re d t n't 'll 're 've 's 'd""".split())
# good places to start a new cue (the cut falls BEFORE these words)
BREAK_BEFORE = set("""and but or so because while when if that which who by with from into onto over under across through
about after before near at on in of for to as than just then a an the""".split())
HARD = re.compile(r"[.!?…]$")
SOFT = re.compile(r"[,;:—–-]$")


def load_words(path):
    d = json.load(open(path, encoding="utf-8"))
    if isinstance(d, dict) and "segments" in d:
        d = [w for s in d["segments"] for w in s.get("words", [])]
    elif isinstance(d, dict) and "words" in d:
        d = d["words"]
    out = []
    for w in d:
        t = (w.get("word") or w.get("text") or w.get("w") or "").strip()
        st, en = w.get("start", w.get("s")), w.get("end", w.get("e"))
        if t and st is not None and en is not None:
            out.append({"w": t, "s": float(st), "e": float(en)})
    if not out:
        sys.exit("no words found")
    return out


def clean(t):
    return re.sub(r"[^\w']", "", t.lower())


def group(words, max_chars, pause=0.38):
    cues, cur = [], []

    def flush():
        nonlocal cur
        if cur:
            cues.append(cur)
            cur = []

    def text(ws):
        return " ".join(x["w"] for x in ws)

    for i, w in enumerate(words):
        if cur and len(text(cur + [w])) > max_chars:
            # over width: break at the latest soft point, else move stranded tail words to the next cue
            cut = next((j for j in range(len(cur) - 1, 0, -1) if SOFT.search(cur[j - 1]["w"])), None)
            if cut is None:  # no punctuation: cut before the latest preposition/conjunction in the tail half
                cut = next((j for j in range(len(cur) - 1, max(len(cur) - 5, 0), -1)
                            if clean(cur[j]["w"]) in BREAK_BEFORE), len(cur))
            head, tail = cur[:cut], cur[cut:]
            while len(head) > 1 and clean(head[-1]["w"]) in STRAND_END:
                tail.insert(0, head.pop())
            cur = head
            flush()
            cur = tail
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        gap = (nxt["s"] - w["e"]) if nxt else 9
        n = len(cur)
        if HARD.search(w["w"]):
            flush()
        elif gap >= pause and n >= 2 and clean(w["w"]) not in STRAND_END:
            flush()
        elif SOFT.search(w["w"]) and len(text(cur)) >= max_chars * 0.55:
            flush()
    flush()
    return cues


def merge_short(groups, max_chars, min_chars=16):
    """merge a tiny cue into its neighbour when the pair fits one line and no sentence end lies between"""
    t = lambda g: " ".join(x["w"] for x in g)
    out = []
    for g in groups:
        if out and not HARD.search(out[-1][-1]["w"]) and (len(t(g)) < min_chars or len(t(out[-1])) < min_chars)                 and len(t(out[-1] + g)) <= max_chars and g[0]["s"] - out[-1][-1]["e"] < 0.6:
            out[-1] = out[-1] + g
        else:
            out.append(g)
    return out


def to_cues(groups, min_dur=0.9, tail_hold=0.25):
    cues = []
    for g in groups:
        cues.append({"text": " ".join(x["w"] for x in g), "start": g[0]["s"], "end": g[-1]["e"] + tail_hold,
                     "words": [[x["w"], x["s"], x["e"]] for x in g]})
    for i, c in enumerate(cues):
        nxt = cues[i + 1]["start"] if i + 1 < len(cues) else 1e9
        c["end"] = min(c["end"], nxt - 0.02)           # never overlap the next cue
        c["end"] = max(c["end"], min(c["start"] + min_dur, nxt - 0.02))
    return cues


def review(cues, max_chars, fps):
    notes = []
    for i, c in enumerate(cues):
        t, d = c["text"], c["end"] - c["start"]
        last, first = clean(t.split()[-1]), clean(t.split()[0])
        if len(t) > max_chars:
            notes.append(f"#{i} {c['start']:.2f}s TOO WIDE ({len(t)}>{max_chars}): {t}")
        if last in STRAND_END:
            notes.append(f"#{i} {c['start']:.2f}s ends on '{last}' (stranded): {t}")
        if first in STRAND_START:
            notes.append(f"#{i} {c['start']:.2f}s starts on '{first}': {t}")
        cps = len(t) / max(d, 1e-3)
        if cps > 21:
            notes.append(f"#{i} {c['start']:.2f}s reads fast ({cps:.0f} chars/s): {t}")
        if d < 0.7:
            notes.append(f"#{i} {c['start']:.2f}s very short ({d:.2f}s): {t}")
        if i and c["start"] < cues[i - 1]["end"]:
            notes.append(f"#{i} overlaps previous cue")
    return notes


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def write(cues, prefix, fps):
    json.dump({"fps": fps, "cues": [{"text": c["text"], "start": round(c["start"], 3), "end": round(c["end"], 3),
                                     "startFrame": round(c["start"] * fps), "endFrame": round(c["end"] * fps)} for c in cues]},
              open(prefix + "_cues.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(prefix + ".srt", "w", encoding="utf-8") as f:
        for i, c in enumerate(cues, 1):
            f.write(f"{i}\n{srt_time(c['start'])} --> {srt_time(c['end'])}\n{c['text']}\n\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("prefix")
    ap.add_argument("--max-chars", type=int, default=46)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--offset", type=float, default=0.0)
    ap.add_argument("--from-cues", action="store_true", help="src is an edited *_cues.json: only rebuild the srt")
    a = ap.parse_args()
    if a.from_cues:
        d = json.load(open(a.src, encoding="utf-8"))
        cues = [{"text": c["text"], "start": c["start"] + a.offset, "end": c["end"] + a.offset} for c in d["cues"]]
        fps = d.get("fps", a.fps)
    else:
        words = load_words(a.src)
        for w in words:
            w["s"] += a.offset
            w["e"] += a.offset
        cues, fps = to_cues(merge_short(group(words, a.max_chars), a.max_chars)), a.fps
    write(cues, a.prefix, fps)
    notes = review(cues, a.max_chars, fps)
    open(a.prefix + "_review.txt", "w", encoding="utf-8").write("\n".join(notes) if notes else "no automatic flags (still read every cue)")
    print(f"{len(cues)} cues -> {a.prefix}_cues.json / .srt ; {len(notes)} flags in {a.prefix}_review.txt")


if __name__ == "__main__":
    main()
