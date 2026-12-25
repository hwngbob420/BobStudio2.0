---
name: cartoon-3d-longform
description: Make a long-form (3-12 min) landscape 16:9 cartoon story video with CAPTIONS in the "2D characters in a colourful 3D world" look (three.js inside Remotion), directed with the stickman director's script/voice/sound/caption discipline. Chapter-based (4-8 chapters of 60-90 s, each a full short beat formula), 1920x1080 composed, 2560x1440 final, semantic single-line captions burned in as a 2D layer plus an SRT sidecar. Use when the user wants a longer / horizontal / YouTube-style / 16:9 version of the cartoon-3d-short look, "cartoon 3D long video with subtitles", or says "use the longform cartoon skill".
---

# Cartoon 3D long-form (16:9, captioned)

A composite skill. It does not replace its two parents; it fixes which one rules each decision.

| Parent | Path | Owns here |
|---|---|---|
| `cartoon-3d-short` | `~/.claude/skills/claude-animated-shorts-main/` (SKILL.md, `templates/bridge/`, `templates/audio/`, `templates/scripts/`, `references/`) | **All picture:** world, characters, ink, lens, grade, camera grammar, synthesized sound tooling, look-match loop |
| `directing-stickman-videos` | `<project>/skills/directing-stickman-videos/` (`references/autopilot*.md`, `voice-continuity.md`, `autopilot-sound-system.md`, `thumbnail-publishing-kit.md`) | **Direction and finishing:** long script/storyboard discipline, voice freeze, sound-script, semantic captions, whole-film QA gate, thumbnail/publish kit |

Read the parent files you need when you reach that step; do not paraphrase them from memory.

## Rule precedence (the conflicts, resolved)

1. **Captions: ON.** The user overrides cartoon-3d-short's "no captions". Captions are a 2D layer above the three.js canvas, never inside the 3D scene, so ink, lens blur, bloom and grade never touch them. Stickman's semantic-caption rules govern them: [references/captions.md](references/captions.md).
2. **Picture: cartoon-3d-short wins** (look values, camera, ink, light presets). Stickman's A/B drawing grammars, 10-second clip prompts and approval rhythm do not apply.
3. **Voice: one frozen narrator for the whole film** (stickman `voice-continuity` idea, cartoon-3d "one steady tone"). Chosen once, never changed per chapter. Real TTS/recording, English default unless the user says otherwise.
4. **Sound:** cartoon-3d audio pipeline (`templates/audio`) for synthesis and mix, stickman `autopilot-sound-system.md` for the scene-by-scene sound script and mix checks. Standard mix: music +3 dB, SFX -6 dB, voice unchanged.
5. **QA:** both gates. cartoon-3d `short_qa.py` per chapter (with the caption band masked) plus stickman's whole-film delivery gate over the joined film.
6. **Facts:** jokes are researched real facts; every claim has a source at the top of the chapter script.

## Pipeline

0. **Brief.** One question max: topic or story, target length, voice language. Defaults: 8 min, English, 16:9.
1. **Series plan** ([references/chapter-structure.md](references/chapter-structure.md)): premise, 4-8 chapters, each a mini cause-and-effect story with its own hook/snap/callback, plus a running thread and open loop between chapters. Write `SERIES.md` + one `chapters/NN/SCRIPT.md` each with sourced facts. Get user approval of the series plan once. After that, "just do it".
2. **Cast and world bible** (once): characters (bean-head cards, `toon.ts` faces), light presets per chapter, recurring props, palette. Every chapter reads the same bible. Never redesign mid-series.
3. **16:9 port of the template** ([references/landscape-16x9.md](references/landscape-16x9.md)): copy `templates/bridge/` to `src/videos/<series>/`, add `frame.ts` (from this skill's `templates/frame.ts`), replace every hard-coded 1080/1920/9:16 with `FRAME`, register one composition per chapter. Do the port and prove it with 10 stills before writing more story.
4. **Voice** per chapter: generate with the frozen voice, then `words.json` with hand-fixed word times.
5. **Captions** per chapter: `python templates/make_captions.py words.json chapters/NN/captions` makes a draft; semantic review by hand against the checklist; then `templates/Captions.tsx` burns it in.
6. **Shot plan** per chapter in `story.ts` (cartoon-3d step 4), re-composed for landscape: wide-first, two-shot and group framing; close-ups keep the caption band (bottom 16 %) clear of faces and key props.
7. **Sound** per chapter: sound script, synth, mix (`templates/audio`), then lock. Add a small series music motif so chapters feel like one film.
8. **Look checks** per chapter: stills at 0.5, side-by-sides, verifier round (cartoon-3d step 9). Caption legibility checked in the same stills.
9. **Render** one chapter at a time, 2560x1440 (`--scale 1.3333`), TEMP on a big drive (disk gotcha in the parent skill), mux with `-map 0:v:0 -map 1:a:0`.
10. **Join and whole-film QA**: ffmpeg concat of chapters (same codec/params, so `-c copy`), cross-chapter audio fade of ~12 frames, then the stickman whole-film gate (inactivity >2.5 s in the picture excluding the caption band, cue sequence vs aligned words, loudness).
11. **Deliver:** final mp4, `captions.srt` (+ per-chapter srt), contact sheet, thumbnail via the stickman publishing kit, notes in memory. Save after every step.

## Always

- Save files after every step; one chapter is the unit of work, resumable at any chapter.
- Render and QA chapter 1 completely before starting chapter 2; carry its fixes into the template.
- Never copy the private reference channel's scripts, characters, shots or name (parent skill rule).
- Report honestly what was not verified (listening, full playback) instead of claiming it.
- Ask before deleting Remotion temp bundles.

## Files in this skill

- `references/landscape-16x9.md` — exact port list, framing rules, caption-safe zones
- `references/chapter-structure.md` — how to stretch the short formula into a series
- `references/captions.md` — semantic single-line caption contract and review checklist
- `references/interior-worlds.md` — new interior world on the film engine: lighting traps, card traps, sound, caption workflow (example sources in `templates/interior-example/`)
- `references/orchestration.md` — file ownership, sandbox rounds, agents, gates, resume points
- `templates/frame.ts` — one source of truth for frame size and scaling
- `templates/Captions.tsx` — Remotion caption layer
- `templates/make_captions.py` — `words.json` to draft cues + SRT + review flags; `templates/cues_from_text.py` — hand-reviewed cue lines to timed cues; `templates/words_from_text.py` — approved text + ASR timings to `words.json`
