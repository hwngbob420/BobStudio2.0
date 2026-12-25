# Porting `templates/bridge/` to 16:9 (1920x1080, final 2560x1440)

Source of every line number below: `~/.claude/skills/claude-animated-shorts-main/templates/bridge/`. Grep before trusting a number; the file may have drifted.

## Mechanical port (do first, prove with stills)
Add `templates/frame.ts` from this skill to `src/videos/<series>/`, then:

| Where | Vertical now | Landscape |
|---|---|---|
| `Bridge.tsx` `ThreeCanvas width height` (~l.98) | 1080 x 1920 | `FRAME.w` x `FRAME.h` |
| `Bridge.tsx` bloom mip `setSize` (~l.36) | height anchored to 1920, width by ratio | anchor to `FRAME.h/2` = 540; keep "glow ~1.5 % of frame height" |
| `ink.ts` `pxScale` (~l.118, 157) | output px per 1080x1920 px | `pxScale(renderHeight)`; re-tune base widths so lines are ~3 px at 1080 tall |
| `cast.ts` ~l.79 `CARD_K.uPx` | `height / 1920` | `pxScale(height)` |
| `lensblur.ts` + `dofAt` in `story.ts` | `cInf` px at 1080x1920 | same numbers at 1080 tall, but re-judge per shot (more frame width = more visible background) |
| `world.ts` ~l.81 culler `tx = ty * (9/16)` | portrait | `frustumX(fov)` (ASPECT = 16/9). The culler now removes much more; re-check |
| `story.ts` ~l.280 `3 / 640` ink-metre conversion | portrait half-width 640 | derive from `FRAME`: half-height px = 540 |
| `Root.tsx` composition `width/height` | 1080 / 1920 | `FRAME.w` / `FRAME.h`, one `<Composition>` per chapter |
| `scripts/short_qa.py`, `bridge-stills.mjs` | 1080x1920 / 1440x2560 | 1920x1080 / 2560x1440 |
| `three` camera fov | vertical fov | unchanged. **Vertical fov is kept**; horizontal view widens automatically. |

Prove with stills: `node scripts/bridge-stills.mjs out/<series>/x_ 100,400,900 0.5` (stills at 0.5 still render a 1920x1080 buffer when dpr clamps to 1). Look for: ink width, bloom size, blur size, and cards' rim width matching the vertical look.

## Re-composition (the real work)
The vertical shots were framed to fill a tall column. Re-frame, don't just widen.
- **Reveal more world.** Landscape shows ~3x the horizontal field at the same vertical fov. Props, houses, trees that were culled by the vertical frustum now show. Re-run the sight-line culler and look for empty sides or visible set edges (no void, no unpainted ground, no sky-box seam at the horizon).
- **Wide-first grammar.** Establishing wides, two-shots, and groups read well in 16:9: use them as the default and cut to close-ups only for reactions and punch words. Vertical favoured stacked depth (front row, bridge, towers); landscape favours lateral depth (a line of characters, a skyline, a bridge crossing the frame).
- **Close-ups.** A character card at close-up scale in 16:9 will have large empty sides. Fill with 3-4 world planes at different depths (foreground prop, mid building, far skyline) rather than one blurred wall; push the camera lower/closer instead of raising fov; consider an off-centre card (rule of thirds) with the second character or a prop on the other third.
- **Crowds.** The march/column formations need wider spreads: more files, lateral stagger, or camera angled along the line. Re-check the 74-card instancing budget if a chapter shows a larger crowd.
- **Camera moves.** Peak speed limit is in px/frame at 720p tall. At 16:9 a horizontal glide covers more distance per frame for the same metres; recheck "≤ 25 px/f at 720p" for horizontal truck moves, and keep the push-in creep (0.15-0.35 %/f) on every hold. Roll stays 4-5 deg but is less pleasant on very wide shots; reduce roll on wides.
- **Caption band.** Keep the bottom 16 % free of faces and key props (see `captions.md`).
- **Readability traps** from the parent skill still apply; also check: props near the lens at the *sides* of the frame (more visible now), and characters cut by the left/right edge.

## Long-form specifics
- Reuse one `world.ts`/`build.ts` across chapters; parameterise by chapter (`WORLD_ID`, light preset, extra props) rather than copying the folder per chapter.
- Keep chapter compositions at 60-90 s so a still/render cycle stays minutes, not hours. 2K renders ~4 fps.
- Share textures (`paint.ts` caches) and characters (`toon.ts`/`cast.ts`) across chapters; only `story.ts` is per-chapter (`story_ch01.ts`, ...).

## Port gate result (done 2026-11-10, lab at `C:\Claude\cartoon3d-longform-lab`)
The bridge template ported to 1920x1080 with exactly the edits in the table above, using one constant `REF_H` (= 1080) from `frame.ts` instead of the literal 1920 (ink.ts, lensblur.ts incl. the grain shader, cast.ts, Bridge.tsx bloom mip, story.ts `3 / (640 * REF_H / 1920)`), `ASPECT` in `world.ts`, `FRAME` in `ThreeCanvas` and `Root.tsx`. Stills at 0.5 and 1.0 rendered cleanly: ink ~3-4 px at 1080p, no void at the sides, bloom/blur proportions fine, wide shots (bridge column, river, park) read better than vertical; close-ups need no change for faces. Captions (`Captions.tsx`) render crisp and single line, over the feet band.
- **Set up a fresh lab:** `templates/package.json` is the dependency set that worked (remotion 4.0.250, three 0.169, @react-three/fiber 8.17.10, @react-three/postprocessing 2.16.3, postprocessing 6.36.4, React 18). `npm install` (~25 s, ~200 packages). `npx tsc --noEmit` reports 6 harmless type errors on `EffectComposer` children in `Bridge.tsx` (library typing); runtime is fine.
- **Stills:** `COMP=BridgeCaptioned node scripts/bridge-stills.mjs out/port/C_ 60,300 1` (the script reads `COMP`, default `BridgeShort`). ~6 s per still after bundling.
- **Kenney CC0 kit (installed in the lab, not shipped in the skill).** `world.ts` loads 26 GLBs from `public/bridge/kenney/`. They come from two free packs: *Nature Kit* (trees, bushes, flowers, grass, lily, canoe; no textures) and *Fantasy Town Kit 2.0* (tree, tree-high-round, hedge, lantern, cart, stalls, banners, windmill; needs `Textures/colormap.png`). kenney.nl returns 403 to curl, so download in a browser: on the pack page fetch `https://kenney.nl/download-link/<hex of "assets/<slug>">` from the page's own JS (the same call the "Continue without donating" button makes) and navigate to the signed `url` it returns; the zip lands in Downloads. Copy the 26 `.glb` by name plus `Textures/colormap.png` and both `License.txt` files (CC0) into `public/bridge/kenney/`. Verified: no 404 or texture errors, props visible in stills.
- Open question the port gate left for the first chapter: ink thickness relative to frame height is 1.78x the vertical version (REF_H 1080 vs 1920). It looks right at 1080p; if a verifier finds it heavy, set `REF_H` to 1440 for 0.75x without touching other files.
