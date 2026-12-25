# Building a new world (interior, non-bridge) on the film engine

Proven on Act I of "The Digital Purgatory" (a basement room, 134 s, 28 shots). Example sources: `templates/interior-example/`
(`room.ts` world, `jason.ts` character + props, `shots1.ts` shot table, `Act1.tsx` composition), sound: `templates/audio/make_sound_example.py`.
Leave `world.ts`/`cast.ts`/`story.ts` (the bridge) untouched; add a new module folder and register one `<Composition>` per chapter.

## Structure
- `room.ts`: one class building the set from `Batch` boxes + painted `ctex` canvases + `twoTone` Lambert materials, a `Pool/Actor/Fx` card layer reused from `cast.ts`, and `update(cam, scene, state, sun, t)`.
- `shots1.ts`: shots derived from `beats.json` (start of the first beat -0.1 s). Each shot = camera function, Jason pose function, fx cards, DOF, sun. Global events (lights on, switch click) are functions of time.
- `Act1.tsx`: `ThreeCanvas` + the post chain from `Bridge.tsx` (ink, lens pre/main, bloom, NEUTRAL tone map; grade amount 0) + `<Captions/>` + `<Audio/>`.

## Lighting in a room (what bites)
- `twoTone` overwrites direct/indirect diffuse: **point and spot lights do nothing** on world materials, and it needs one directional light. The window/monitor key is that directional light (camera-relative az/el per shot, like `world.ts`); neon and screens are HDR `MeshBasicMaterial` colours (>1 -> bloom); the purple spill is `TONE.uShadeLift` + `CHAR` tints. Interpolate two looks (`leak` -> `rgb`) with one scalar.
- Walls and ceiling do not cast shadows (otherwise the window light is blocked). Hide any wall/ceiling the camera is behind (cut-away): visible iff `dot(cam - wallPoint, inwardNormal) > -0.05`.
- Hide furniture that sits between a monitor-side camera and the character (`chairG`, `micG` visible rules by camera z).

## Character cards: the five traps
1. **Canvas size**: `pool.req(key, 300, 500, 0.5, draw)`. 600x1000 at k=0.5 draws the figure into a quarter of the card (tiny, off-centre).
2. **Camera-local time**: camera helpers (`cam`, `glide`) take the frame relative to the shot start; wrap them (`cam: f => s.cam(f - start)`), or the push-in creep runs away over the film and the camera ends up inside the subject.
3. **Lying figure**: a standing card rolled +-90 degrees. Compute `yaw = atan2(cam.x - head.x, cam.z - head.z)` from the HEAD (not the sole), `right = (cos yaw, 0, -sin yaw)`, origin = head - up * (0.61 + 0.84) with `up = -sin(roll) * right + cos(roll) * Y`, and pass `yaw` explicitly. Yawing from the sole puts the plane behind a wall.
4. **Seated figure at a desk**: cards always face the camera, so the monitors/chair must be arranged so that the camera sees his face (chair back on the monitor side, camera on the room side). For a face close-up from the monitor side, hide the chair and mic.
5. **Soldier leftovers**: `bodyFront` always paints four jacket buttons; paint a hoodie seam/strings/pocket over them (`hoodie()` in `jason.ts`). The headset position depends on the mode (`dims(mode)`).

## Screens and props
Phones, monitors and cards show glow and abstract bars only (no readable UI or brand marks); the narration/captions carry the words.

## Sound for a satire/drama chapter
`templates/audio/make_sound_example.py`: numpy ambience (room tone, lawnmower, 60 Hz hum swell with the lights, fans) + event SFX (taps, keys in a bowl, muffled footsteps, switch click, flicker pops, cloth) placed on the voice timeline. Scale stems relative to the voice (SFX peak = voice peak -6 dB, ambience ~-14 dB re speech RMS) instead of absolute gains (unit-variance noise peaks at +-4 and wrecks the mix). Delivery: one linear gain + `alimiter` at mux, never touching the voice itself.

## Captions from an approved text
`templates/words_from_text.py narration.txt asr_words.json words.json` keeps the APPROVED display text (spelled-out TTS forms such as "N P Cs" become "NPCs") and takes only timings from the ASR. Then `make_captions.py` for a draft, dump to `cues.txt`, hand-edit the semantic boundaries and rebuild with `cues_from_text.py words.json cues.txt prefix`.
