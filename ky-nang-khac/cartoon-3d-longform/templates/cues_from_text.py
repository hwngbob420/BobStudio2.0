#!/usr/bin/env python3
"""Hand-reviewed caption cues: one line of text per cue (cues.txt) + words.json -> cues.json + srt.
usage: cues_from_text.py words.json cues.txt OUT_PREFIX [--fps 30] [--offset S]
The lines, joined, must equal the words in order (checked). Each cue starts at its first aligned word and ends
at its last word + a short hold (never overlapping the next cue). Run make_captions.py first, dump its cues to
cues.txt (python make_captions.py ... --dump-text), edit boundaries by hand, then run this."""
import json, sys, re
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from make_captions import load_words, write, review, to_cues  # noqa

a = sys.argv[1:]
words = load_words(a[0]); lines = [l.strip() for l in open(a[1], encoding="utf-8") if l.strip()]
prefix = a[2]; fps = int(a[a.index("--fps") + 1]) if "--fps" in a else 30
off = float(a[a.index("--offset") + 1]) if "--offset" in a else 0.0
groups, i = [], 0
for l in lines:
    n = len(l.split())
    g = words[i:i + n]
    if [x["w"] for x in g] != l.split():
        sys.exit(f"mismatch at word {i}: expected {l!r}, words say {' '.join(x['w'] for x in g)!r}")
    groups.append(g); i += n
if i != len(words): sys.exit(f"{len(words) - i} words left over")
for w in words: w["s"] += off; w["e"] += off
cues = to_cues(groups)
write(cues, prefix, fps)
notes = review(cues, 46, fps)
open(prefix + "_review.txt", "w", encoding="utf-8").write("\n".join(notes) if notes else "no automatic flags (still read every cue)")
print(len(cues), "cues;", len(notes), "flags")
