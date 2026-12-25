#!/usr/bin/env python3
"""Approved narration text + ASR word times -> words.json whose DISPLAY text is the approved text.
usage: words_from_text.py narration.txt asr_words.json out_words.json
ASR (Whisper) supplies only the timings; spellings, numbers and punctuation come from the approved text.
Spoken-form fixes (TTS spelling -> written form) are merged below."""
import json, re, sys, difflib
txt, asr, out = sys.argv[1:4]
text = open(txt, encoding="utf-8").read().replace("\n", " ")
disp = text.split()
asr_w = json.load(open(asr, encoding="utf-8"))
norm = lambda s: re.sub(r"[^\w']", "", s.lower())
A = [norm(x["w"]) for x in asr_w]
# spoken forms the ASR writes as digits: map to the words the TTS actually said
NUM = {"140": "one forty"}
A2 = []
for a in A: A2.extend(NUM.get(a, a).split() if a in NUM else [a])
# expand asr words accordingly (a number may become two tokens: share its span)
asr_tok = []
for x, a in zip(asr_w, A):
    toks = NUM.get(a, a).split()
    for j, tk in enumerate(toks):
        d = (x["e"] - x["s"]) / len(toks)
        asr_tok.append((tk, x["s"] + j * d, x["s"] + (j + 1) * d))
D = [norm(x) for x in disp]
sm = difflib.SequenceMatcher(None, D, [t[0] for t in asr_tok], autojunk=False)
mp = [None] * len(D)
for a, b, n in sm.get_matching_blocks():
    for k in range(n): mp[a + k] = b + k
res = []
i = 0
while i < len(D):
    if mp[i] is not None: res.append([disp[i], asr_tok[mp[i]][1], asr_tok[mp[i]][2]]); i += 1; continue
    j = i
    while j < len(D) and mp[j] is None: j += 1
    t0 = asr_tok[mp[i - 1]][2] if i > 0 else 0.0
    t1 = asr_tok[mp[j]][1] if j < len(D) else asr_tok[-1][2]
    n = j - i
    for k in range(n): res.append([disp[i + k], t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n])
    i = j
# written forms for spoken letters / numbers
merge = [(["N", "P", "Cs"], "NPCs"), (["I", "P."], "IP."), (["A", "P", "R"], "APR")]
fin = []
i = 0
while i < len(res):
    for seq, rep in merge:
        n = len(seq)
        if [r[0].rstrip(".,!?") for r in res[i:i + n]] == [s.rstrip(".,!?") for s in seq]:
            tail = re.search(r"[.,!?]+$", res[i + n - 1][0])
            fin.append([rep.rstrip(".") + (tail.group(0) if tail and not rep.endswith(tail.group(0)) else (rep[-1] if rep.endswith(".") else "")), res[i][1], res[i + n - 1][2]])
            i += n
            break
    else:
        fin.append(res[i]); i += 1
json.dump([{"w": w, "s": round(s, 3), "e": round(e, 3)} for w, s, e in fin], open(out, "w", encoding="utf-8"), ensure_ascii=False)
print(len(fin), "words ->", out)
