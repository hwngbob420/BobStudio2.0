# Orchestration: who owns what, gates, resume points

## Project layout (in the Remotion project)
```
src/videos/<series>/          shared: Bridge.tsx(renamed Film.tsx) build.ts world.ts lights.ts shade.ts paint.ts toon.ts cast.ts
                              cardshade.ts ink.ts lensblur.ts grade.ts frame.ts Captions.tsx
src/videos/<series>/ch01/     story_ch01.ts  captions/ch01_cues.json
src/Root.tsx                  one <Composition> per chapter (e.g. Ch01 ... Ch06), 1920x1080 @30
chapters/NN/                  SCRIPT.md words.json voice.wav captions.srt audio/ (timeline, mix.wav, cues.md)
out/<series>/chNN/            stills, qa/, video.mp4, final.mp4
SERIES.md                     approved plan + voice profile + bible
```

## Ownership (one owner per file, from the parent look-match loop)
| Owner | Files |
|---|---|
| cam | `story_chNN.ts` (shots, camera keys, DOF, foreground props) |
| world | `world.ts`, `lights.ts`, `shade.ts`, `grade.ts` |
| mat | `paint.ts`, `build.ts` |
| char | `toon.ts`, `cast.ts`, `cardshade.ts` |
| post | `ink.ts`, Film.tsx, `lensblur.ts`, `Captions.tsx`, `frame.ts` |
| director (you) | `SERIES.md`, `SCRIPT.md`, voice, `words.json`, caption cues, sound script, audio, QA, joins |

Sandbox + merge procedure is the parent's (steps 2-3 of "Look-match loop"). In a long series, changes to shared files (world/mat/char/post) go through a sandbox round and then a re-render check of chapter 1's stills, so earlier chapters don't silently change. Contracts (`NOINK` layer, `dofAt`, `FOREGROUND`, `LIGHTS`, `FRAME`, `CAPTION`) are exported constants: changing one means telling every owner.

## Gates (nothing proceeds past a failing gate)
1. **Series approval** (user, once): `SERIES.md`.
2. **Port gate:** 10 landscape stills match the vertical look numbers (ink ~3 px at 1080, no void at the sides, bloom/blur proportions).
3. **Chapter script gate:** sourced facts, ~3.7 words/s, beat formula complete, hooks/callbacks wired.
4. **Voice/words gate:** `words.json` hand-fixed; every visual reaction lands 0-3 frames before its word.
5. **Caption gate** ([captions.md](captions.md)): review file clear, at-most-one-line verified in stills.
6. **Look gate:** per-chapter stills + side-by-sides + a fresh strongest-model verifier (1-3 images, ≤200-word verdict, scores per area, numbered fixes with frame numbers). Chapter 1 gets 2-3 rounds, later chapters 1.
7. **Sound gate:** sound script covers the full text; measured loudness and true peak recorded; voice intelligible; no clipping; motivated silence; music motif present. Stickman `autopilot-sound-system.md` is the checklist.
8. **Chapter render QA:** `python scripts/short_qa.py final.mp4 out/<series>/chNN/qa shots.json` with the caption band masked; fix and re-run.
9. **Whole-film gate:** inactivity >2.5 s in the picture excluding the caption band; chronological contact sheet; whole cue sequence vs aligned words; no downgrade after chapter 1; chapter joins free of pops/black/duplicate frames; loudness consistent across chapters (±1 LU).

## Agents (use when the user wants parallel/deep checks; otherwise do it inline)
- Verifier agents: fresh, strongest model, read-only, images + a ≤200-word verdict, you write the report file.
- Parallel chapter work is possible once the shared files are frozen after chapter 1: stories/voice/captions/sound per chapter are independent. Rendering is not (disk and CPU); render sequentially.

## Resume points
State lives in files. After any interruption: read `SERIES.md`, list `chapters/*/` and `out/<series>/*/`, resume at the first chapter missing its next artifact (script → words → captions → sound → stills → video → qa).

## Delivery
Final mp4 (2560x1440, h264 crf 16), `captions.srt`, per-chapter srt, contact sheet, thumbnail/publishing kit (stickman `thumbnail-publishing-kit.md`, offered once, never blocking). Update memory with what was non-obvious. Use SendUserFile for the final files.

## Disk
Remotion bundles copy `public/` (~1.3 GB) per render: set `TEMP`/`TMP` to a big drive, ask before deleting old `remotion-webpack-bundle-*` folders, delete them only when nothing is rendering and the project is done.
