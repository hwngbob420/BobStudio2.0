---
name: rubberhose-deadpan-studio
description: Build 16:9 HTML5/GSAP animated story scenes for the user's deadpan, second-person ("Bạn…") satirical series in the "S3 Retro Rubber-Hose" look, using the ready-made sprite library (sleep-deprived duck narrator mascot, the "YOU/BẠN" office worker, extras, props, charts, bubbles, emotes, 8 background plates) and, when something is missing, generate new on-model sheets through Bobdad Hub (Muse). Use when the user asks for a scene/episode/video "with the duck", "với con vịt", "style S3", "rubber-hose", "bộ studio asset", "series deadpan/châm biếm ngôi thứ 2", wants more sprites/poses/props in that style, or says "use the rubberhose studio skill".
---

# Rubber-hose deadpan studio (S3)

A finished art direction plus a sprite library and the tools that made it. The style, cast and animation grammar
are **decided** — read [references/style-bible.md](references/style-bible.md) once and follow it; do not propose
other styles, stick figures or a different mascot.

`SKILL` below means this folder: `~/.claude/skills/rubberhose-deadpan-studio/`.

## What is in here

| Path | What |
|---|---|
| `studio/s3/assets/` | 212 transparent PNG sprites + 8 background plates (the library) |
| `studio/s3/review/sheet_NN.png` | contact sheets: every sprite with its file name, for choosing by eye |
| [references/CATALOG.md](references/CATALOG.md) | every sprite: file, size, what it shows |
| [references/style-bible.md](references/style-bible.md) | style lock, cast, animation grammar, generation lessons, known gaps |
| `templates/scene.html` | working 5-second scene (office, duck + YOU) — the pattern to copy |
| `scripts/new-scene.mjs` | scaffolds a scene + sprite copy into a project |
| `studio/` | generation pipeline: `build-s3-kit.mjs` → `muse-batch.mjs` → `process-assets.mjs` → `contact-sheet.mjs` → `make-catalog.mjs` |

## Making a scene

1. **Get the beats.** You need, per beat: what YOU does, what the duck does, the caption line. If the user gave
   only a topic, write 3–5 deadpan second-person lines yourself (short, flat, the last one lands the joke) and
   show them before building. One question at most.
2. **Cast the sprites** from [references/CATALOG.md](references/CATALOG.md). Pick poses by description; open the
   matching `studio/s3/review/sheet_NN.png` when two candidates are close. Pick one `bg_*` plate.
3. **Scaffold** into the user's project (never build scenes inside the skill folder):
   ```bash
   node ~/.claude/skills/rubberhose-deadpan-studio/scripts/new-scene.mjs <project>/scenes <scene-name>
   ```
   This copies the library to `<project>/scenes/assets/` (once) and the template to `<scene-name>.html`.
4. **Edit the scene file**:
   - Background: the `<img>` in `#L-bg`.
   - Each character is an `.actor` holding `<img class="pose" data-pose="name" src="assets/…">`. Add one `<img>`
     per pose the scene uses. `SPRITE_SCALE` sets size per actor; add `data-k="0.9"` to a single pose when its
     sheet was drawn at a different scale (YOU's sheets vary a little — check this on every pose change).
   - Props and emotes are plain absolutely-positioned `<div>`s.
   - Captions: one `<span class="cap">` per line.
   - Timeline in `buildTimeline()`: `pose('you', 'shrug', 2.65)` cuts to a pose with squash-and-settle;
     `caption(1, 2.5)` shows the second line. Everything else is ordinary GSAP on the paused `tl`.
   - Keep `tl.set({}, {}, <duration>)` as the last line so the timeline has an exact length.
5. **Verify in a browser before saying it works.** Serve the folder over HTTP (file:// will not load sprites) and
   check: `sprites: N/N loaded`, `timeline.duration()` equals the intended length, no console errors, and a
   screenshot at each beat via `seek(t)` — look for feet hidden behind the caption bar, a pose that jumps in
   size, an emote floating away from the head. Also seek backwards once: captions and poses must still be right.

## When the library lacks something

Add sprites in the same style; do not substitute an off-style image.

1. Add a `sheet('<id>', '<group>', <count>, '<layout>', '<items…>')` line to `studio/build-s3-kit.mjs`.
   Character sheets must reuse the `YOU` / `DUCK` constants verbatim. Prefix decides the tone line: `chr_*` gets
   the deadpan-face tone, everything else gets "NO faces".
2. Run, from `studio/` (needs `HUB_KEY` — the user's Bobdad Hub key; ask for it if it is not in the environment,
   never write it into a file):
   ```bash
   node build-s3-kit.mjs
   HUB_KEY=… MANIFEST=s3/manifest.json RAW_DIR=s3/raw node muse-batch.mjs <id>
   KIT=s3 TOL=36 node process-assets.mjs
   KIT=s3 node contact-sheet.mjs
   node make-catalog.mjs
   ```
   120 credits per sheet, 2–4 minutes, at most 2 running at once (the script waits for a free slot). Tell the
   user the cost before a batch of more than a few sheets.
3. **Look at the result** (`studio/s3/raw/<id>.png`, then the review sheet). Check it against the existing
   sheets for the same character. Off-model → move the raw file aside and redraw; do not ship it.
4. Copy the new PNGs into the project's `assets/` (re-running `new-scene.mjs` tops up missing files).

`studio/node_modules` holds `@napi-rs/canvas`; if it is missing run `npm install` in `studio/`.

## Hard rules

- The duck is an original character. Never draw, name or imitate Donald Duck or any existing character.
- Second person, deadpan, satirical. No exclamation-mark enthusiasm in captions; no smiling characters unless the
  smile is the joke.
- Captions are text in HTML, never baked into generated images. Prompts always forbid text, letters and numbers.
- Report honestly what was verified. A scene that was not opened in a browser is "written", not "working".

## Not built yet

MP4 export. Scenes expose `window.seek(t)` and `window.timeline` for frame-accurate capture, but no capture/ffmpeg
script exists. If the user asks for a video file, say so and offer to build that step.
