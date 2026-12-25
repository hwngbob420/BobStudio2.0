# Captions (semantic, single line, burned in + sidecar)

Adapted from the stickman director's caption gate (`directing-stickman-videos/references/autopilot-production-qa.md`, section "Natural captions and semantic sound"). Read that section too; this file is the working checklist.

## Contract
- **At most one visible line at a time.** Never a second line, never smaller/squeezed type to make a cue fit. A too-wide cue is split into successive semantic cues.
- Preserve every spoken word, in order. Each cue starts at its own first aligned spoken word (from `words.json`).
- Keep together: noun phrases ("an iron bridge"), a verb with its needed object or particle ("knocked down"), modifiers, names, numbers with units, phrasal verbs.
- Never strand a preposition, determiner, conjunction or auxiliary at the end of a cue, or a contraction tail at the start.
- A cue is a full sentence or a coherent clause/phrase. Don't split a clause only to hit a fixed character count.
- Same rules for the burned-in layer and every sidecar (`.srt` per chapter plus a joined one).

## Workflow per chapter
1. `python templates/make_captions.py chapters/NN/words.json chapters/NN/captions --max-chars 46`
   (a DRAFT: `*_cues.json`, `*.srt`, `*_review.txt`). The script's grouping is not semantic acceptance.
2. Read the entire cue list against the script and the audio. Fix boundaries by editing `chapters/NN/captions_cues.json` (`text`, `start`, `end` in seconds), then rebuild: `python templates/make_captions.py chapters/NN/captions_cues.json chapters/NN/captions --from-cues` (recomputes `startFrame/endFrame` and the srt; never re-run the draft mode over hand edits).
3. Clear every line in `*_review.txt`: wide, stranded endings, fast reading (>21 chars/s), very short cues (<0.7 s), overlaps.
4. Render stills at cue starts of the widest cues and check single-line fit at the final size, not just "no newline in the string".
5. Joining the film: for each chapter run `--from-cues --offset <chapter start seconds>` with a DIFFERENT prefix (e.g. `film/chNN`) so the chapter's own cues stay unshifted, then concatenate the srt files and renumber.

## Design (frame is 1920x1080; values in `templates/frame.ts`)
- Bottom-centre, text box bottom at 7 % of frame height, size 5.2 % of height (56 px), weight 800, off-white `#fffdf4` with a plum `#241726` stroke (same family as the character ink) and a soft shadow. 3-frame fade in/out.
- Max about 46 characters per cue at that size inside 84 % of the width. Change size and max together, never one alone.
- No per-word karaoke highlight by default (it competes with the picture); allow it only if the user asks.
- Captions are not placed in the 3D scene. No labels or on-screen annotations other than captions.

## Caption-safe composition (picture side)
- Bottom 16 % of the frame (`CAPTION.bandHeight`) must stay free of faces, eyes and key props in every shot. Characters' feet and ground may sit in it.
- Dutch rolls and foreground props stay out of the band too. Check this in the look-check stills, with captions burned in.
- The inactivity gate and `short_qa.py` freeze detection must mask the caption band (the text changes while the picture may be static; and a moving caption must not hide a frozen picture).

## Honest reporting
Say explicitly which of these were not verified (full playback at speed, listening to alignment). Encoding success, frame counts and static sheets do not prove natural phrasing.
