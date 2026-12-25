# S3 style bible

Decisions made with the user on 2026-11-10. Do not re-open them unless the user asks.

## The series

- HTML5/GSAP animated storytelling, 16:9, 1920x1080 stage.
- Narration in **second person** ("Bạn…"), **satirical**, **deadpan**. Vietnamese captions.
- The joke is in the gap between a flat delivery and a bleak fact. Nothing is cute, nobody is excited.

## Style S3 — Retro Rubber-Hose

Chosen over five other directions (sticker cartoon, flat mascot, pastel doodle, sitcom, gouache). An earlier
flat-vector stickman kit was rejected: the user wants characters with "thần thái" (attitude), never stick figures.

Style lock used verbatim in every prompt (source of truth: `STYLE` in `studio/build-s3-kit.mjs`):

> 1930s rubber-hose cartoon revival illustration, confident black ink outline with thick-to-thin brush variation,
> flat fills, limited vintage palette of cream #F3E7CF, ink black #1A1A1A, tomato red #D8432F, mustard #E0A526
> and a little dusty teal #5E8C8A, no gradients, no soft shading, no photorealism, no 3D

## Cast

**NARRATOR — the duck (mascot "M1")**: an original, chronically sleep-deprived cartoon duck. Pear-shaped cream
body, messy tuft of three dusty-teal feathers, wide flat mustard bill, mustard feet, loosened tomato-red necktie,
enormous drooping eyelids with grey eye bags. He has seen everything and expects nothing.
The user's mood reference was the "sleepy Donald Duck in bed" meme. Borrow the mood only: **never draw Donald
Duck**, no sailor suit, no sailor hat. Keep the tuft and the tie — they are what make him his own character.

**YOU ("BẠN")**: a young office worker. Neat black side-parted hair with a front swoop, round head, pie-cut eyes
with heavy half-closed lids and faint eye bags, small flat mouth, no glasses, tomato-red short-sleeve collared
shirt, bare cream noodle arms, white cartoon gloves, mustard trousers, brown shoes. Short and stubby: 3 heads tall.

Exact prompt wording for both is in `DUCK` and `YOU` in `studio/build-s3-kit.mjs`. Reuse it verbatim.

## Animation grammar

- Characters are **pose sprites**, not rigs. A move is a hard cut to another pose plus squash-and-settle
  (the `pose()` helper in the template). Rubber-hose characters lose their charm when cut into joints.
- Add life with: bob while travelling, lean on stop, elastic settle on a pose change, small repeated wobble on a hold.
- Emotes (`fx_emotes_*`) carry reactions: pop in with `back.out`, wobble, pop out.
- Backgrounds are single 16:9 plates, shown at ~55% opacity so characters own the frame. Slow camera push-in.
- Captions sit outside the camera layer and are switched with tweens, never `.call()`, so any frame can be seeked.

## Lessons from generation (Bobdad Hub)

- Use agent **`muse`**, kind `image`: 120 credits per image, at most **2 requests running** at once, 2–4 minutes each.
  Failed requests are still charged.
- Agent `agy` is geo-blocked ("User location is not supported") and still charges. Agent `codex` returns SVG files
  that cannot be used. Do not use either for images.
- The hub takes one `prompt` string and **no reference images**. Consistency comes only from identical wording.
- Draw **sheets** (4–10 items per image): items on one sheet match each other far better than items from
  separate images.
- A mood line like "bored half-lidded eyes" applied to a prop sheet makes Muse put faces on every object.
  Objects use `TONE_OBJ` ("NO faces"); only `chr_*` sheets use `TONE`. The faced props were kept as `*_alive`.
- YOU drifts between sheets (head size, hair, sleeve colour). After drawing a new YOU sheet, compare it with
  `chr_you_poses_idle` and `chr_you_heads_a`; redraw if it is off-model. The duck is much more stable.
- Sheets that came back off-model were moved aside, not deleted; keep doing that so a redraw can be compared.

## Known gaps

- No MP4 export yet. The scene exposes `window.seek(t)`; a headless capture + ffmpeg script has not been written.
- Only `bg_office_openplan` has been used in a real scene; the other seven plates are unverified in motion.
- `prop_tech_02` was meant to be a robot head and came out as a box with a lever.
- White highlights on a few props may be transparent, because enclosed white is keyed out for `prop_*` and `fx_*`.
