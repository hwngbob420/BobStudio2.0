// S3 "Retro Rubber-Hose" kit — deadpan second-person satire series.
// Run: node studio-asset-kit/build-s3-kit.mjs  →  s3/manifest.json (prompts for muse-batch) + s3/S3_PROMPTS.md
// The narrator mascot is NOT in here yet: it will be designed from the user's reference image.
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const OUT = join(dirname(fileURLToPath(import.meta.url)), 's3');

// ---------- Style lock (identical in every prompt) ----------
const STYLE =
  '1930s rubber-hose cartoon revival illustration, confident black ink outline with thick-to-thin brush variation, flat fills, limited vintage palette of cream #F3E7CF, ink black #1A1A1A, tomato red #D8432F, mustard #E0A526 and a little dusty teal #5E8C8A, no gradients, no soft shading, no photorealism, no 3D';
const TONE =
  'deadpan satirical mood: bored half-lidded eyes, flat mouths, zero enthusiasm, dry understated humor, nothing cute or excited';
// Objects must stay plain: the character TONE line made Muse put bored faces on every prop.
const TONE_OBJ = 'deadpan satirical mood expressed only through bleak, slightly worn everyday design; plain inanimate objects with NO faces, NO eyes, NO mouths';
const TONE_ALIVE = 'deadpan satirical mood: every object is alive and has a small bored face with heavy half-lidded eyes and a flat mouth, zero enthusiasm';
const YOU =
  'the recurring protagonist "YOU": a young office worker with neat black side-parted hair, round head, pie-cut eyes with heavy half-closed eyelids and faint eye bags, small flat mouth, no glasses, tomato red short-sleeve collared shirt, bare thin noodle rubber-hose arms in the same plain cream skin colour as the face with no sleeves below the elbow and no stripes, white cartoon gloves, mustard trousers, brown shoes, short and stubby: exactly 3 heads tall with a large round head, never tall or adult-proportioned';
// Narrator mascot. Mood reference from the user: a classic-cartoon bird sitting up in bed, utterly sleep-deprived.
// Deliberately an ORIGINAL design (own colours, tuft, tie, no sailor outfit) — the mood is borrowed, not the character.
const DUCK =
  'the recurring NARRATOR mascot, an original character: a chronically sleep-deprived cartoon duck with a pear-shaped cream body, a messy tuft of three dusty-teal feathers on top of the head, a wide flat mustard bill, mustard webbed feet, wing-hands with three feather fingers, a loosened tomato red necktie hanging crooked, enormous drooping eyelids with dark grey eye bags and a permanent exhausted squint, the face of someone who has seen everything and expects nothing; original design that does not resemble any existing cartoon character, no sailor suit, no hat';
const ISO =
  'isolated on a pure white #FFFFFF background, every item fully separated from the others with wide empty gaps, nothing touching or overlapping, nothing cropped by the canvas edge, no ground shadows, no floor line';
const NEG =
  'text, letters, numbers, captions, labels, watermark, signature, logo, gradient, soft shading, drop shadow, 3D render, photorealism, extra fingers, extra limbs, items touching each other, items overlapping, cropped items, background scenery behind isolated items';
const NEG_BG = 'characters, people, animals, faces, text, letters, numbers, signs with writing, watermark, gradient, photorealism, 3D render, heavy dark areas, clutter in the lower third';

// sheet(id, group, count, layout, content)
const sheet = (id, group, count, layout, content) => ({
  id, group, items: count, key: 'white', aspect: '16:9',
  prompt: `Sprite sheet for a 2D animation asset kit: ${content}. Layout: ${layout}, all items drawn at the same scale and in exactly the same style. ${STYLE}. ${id.endsWith('_alive') ? TONE_ALIVE : id.startsWith('chr_') && id !== 'chr_hands_gloves' ? TONE : TONE_OBJ}. ${ISO}`,
  negative: NEG,
});
const plate = (id, content) => ({
  id, group: 'Bối cảnh (plate 16:9)', items: 1, key: 'none', aspect: '16:9',
  prompt: `Empty background plate for a 2D animated explainer, wide 16:9, straight-on eye-level view: ${content}. No characters anywhere. Keep the lower third calm and uncluttered so characters can stand in front; background drawn in lighter, lower-contrast tints with thinner lines than foreground characters would have. ${STYLE}. Quiet, slightly bleak, deadpan atmosphere`,
  negative: NEG_BG,
});

const ASSETS = [
  // ───── Nhân vật BẠN ─────
  sheet('chr_you_turnaround', 'Nhân vật BẠN', 4, 'four full-body figures in one row',
    `character turnaround of ${YOU} — front view, three-quarter view, side view, back view, all standing neutral with arms hanging`),
  sheet('chr_you_poses_idle', 'Nhân vật BẠN', 6, '3x2 grid of six full-body poses',
    `six idle poses of ${YOU} — standing blank with arms hanging, hands clasped awkwardly in front, slow shrug with palms up, slumped shoulders looking at the floor, hands in pockets, arms crossed unimpressed`),
  sheet('chr_you_poses_action', 'Nhân vật BẠN', 6, '3x2 grid of six full-body poses',
    `six action poses of ${YOU} — mid-step walking to the right, pointing to the right with one arm, staring down at a smartphone held in one hand, carrying a cardboard box, facepalm with one glove over the face, waving half-heartedly`),
  sheet('chr_you_poses_reaction', 'Nhân vật BẠN', 6, '3x2 grid of six full-body poses',
    `six reaction poses of ${YOU} — small startled hop with stiff limbs, thumbs up with a completely blank face, lying flat on the back staring upward, face-down collapsed on the ground, running away to the left with noodle legs, frozen in place with one finger raised about to speak`),
  sheet('chr_you_poses_sitting', 'Nhân vật BẠN', 4, 'four figures in one row',
    `four sitting poses of ${YOU} — sitting at a small desk typing on a laptop, slouched on an armchair looking at a phone, sitting on the floor hugging knees, sitting on an office swivel chair leaning back staring at nothing`),
  sheet('chr_you_heads_a', 'Biểu cảm BẠN', 6, '3x2 grid of six heads only, no bodies',
    `expression sheet, heads only, of ${YOU} — blank deadpan, mildly inconvenienced with one raised eyebrow, confused with tilted head, nervous with one sweat drop, dead inside with empty eyes, forced polite smile`),
  sheet('chr_you_heads_b', 'Biểu cảm BẠN', 6, '3x2 grid of six heads only, no bodies',
    `expression sheet, heads only, of ${YOU} — skeptical side-eye, tiny fragile hope with slightly wider eyes, quiet regret looking down, exhausted with drooping eyelids, minimal shock with small round mouth, smug half-smile`),
  sheet('chr_hands_gloves', 'Bàn tay', 6, '3x2 grid of six detached hands',
    'six detached white cartoon gloves with black ink outline and three back-of-hand lines, each ending in a short plain wrist cuff with no face — index finger pointing, gripping an invisible handle, one finger tapping downward, thumbs up, flat open palm, two gloves shaking hands'),
  sheet('chr_extras', 'Vai phụ', 6, '3x2 grid of six full-body figures',
    'six supporting characters in the same rubber-hose style, each about 3 heads tall with half-lidded bored eyes — a boss in a tie holding a folder, a coworker sipping coffee, a landlord jingling a ring of keys, an influencer holding up a smartphone, an elderly relative with hands behind the back, a delivery rider holding a parcel'),

  // ───── Mascot dẫn chuyện ─────
  sheet('chr_duck_turnaround', 'Mascot dẫn chuyện', 4, 'four full-body figures in one row',
    `character turnaround of ${DUCK} — front view, three-quarter view, side view, back view, all standing with wings hanging limp`),
  sheet('chr_duck_poses_narrator', 'Mascot dẫn chuyện', 6, '3x2 grid of six full-body poses',
    `six narrator poses of ${DUCK} — wings crossed with a smug side-eye, lazily pointing to the right with a thin stick, slow shrug as if saying told you so, leaning on one elbow against nothing looking bored, holding a coffee mug with a thousand-yard stare, slow sarcastic clap`),
  sheet('chr_duck_poses_attitude', 'Mascot dẫn chuyện', 6, '3x2 grid of six full-body poses',
    `six attitude poses of ${DUCK} — facepalm with one wing, dramatic eye-roll with wings on hips, walking away to the left without looking back, sipping coffee with eyes closed, checking a wristwatch impatiently, huge yawn with bill wide open`),
  sheet('chr_duck_poses_tired', 'Mascot dẫn chuyện', 4, 'four figures in one row',
    `four exhausted poses of ${DUCK} — sitting up in bed under a rumpled blanket with a pillow behind, completely wrecked and squinting; slumped at a desk with the head resting on one wing; lying face-down flat on the floor; standing wrapped in a blanket holding a mug`),
  sheet('chr_duck_heads_a', 'Biểu cảm mascot', 6, '3x2 grid of six heads only, no bodies',
    `expression sheet, heads only, of ${DUCK} — exhausted squint, flat unimpressed stare, smug smirk with one eyebrow up, dramatic eye-roll, fake polite customer-service smile, deeply done with everything with eyes fully closed`),
  sheet('chr_duck_heads_b', 'Biểu cảm mascot', 6, '3x2 grid of six heads only, no bodies',
    `expression sheet, heads only, of ${DUCK} — suspicious side-eye, mild disgust, about to say something sarcastic with bill half open, silent judgement looking down, briefly startled with one eye wide and one still half shut, falling asleep mid-sentence`),
  sheet('chr_duo_scenes', 'Cặp đôi', 4, '2x2 grid of four small two-character vignettes',
    `four vignettes with both recurring characters together, ${DUCK}, and ${YOU} — the duck lazily pointing a stick at a declining paper bar chart while YOU stares at it blankly; the duck patting YOU on the shoulder with zero sincerity; the duck handing YOU a very long blank receipt; both standing side by side staring straight at the viewer in silence`),

  // ───── Đạo cụ ─────
  sheet('prop_office', 'Đạo cụ', 8, '4x2 grid of eight objects',
    'eight office props — coffee mug, open laptop with blank screen, smartphone with one blank notification card, tall stack of papers, stapler, blank desk calendar, office swivel chair, water cooler'),
  // Bonus: the first Muse pass gave these props bored faces; kept as an optional 'living props' set.
  sheet('prop_office_alive', 'Đạo cụ có mặt (bonus)', 8, '4x2 grid of eight objects',
    'eight living office props — coffee mug, open laptop, smartphone, tall stack of papers, stapler, desk calendar, office swivel chair, water cooler'),
  sheet('prop_life_alive', 'Đạo cụ có mặt (bonus)', 8, '4x2 grid of eight objects',
    'eight living everyday-life props — ringing alarm clock, instant noodle cup with steam, single bed, small scooter motorbike, wilted potted plant, tiny trophy, rolled diploma with ribbon, dumbbell covered in a cobweb'),
  sheet('prop_money', 'Đạo cụ', 8, '4x2 grid of eight objects',
    'eight money props — cracked piggy bank, short stack of coins, banknote with little wings flying away, empty open wallet with a moth, blank credit card, long blank receipt, blank price tag, empty shopping cart'),
  sheet('prop_life', 'Đạo cụ', 8, '4x2 grid of eight objects',
    'eight everyday-life props — ringing alarm clock, instant noodle cup with steam, single bed with rumpled blanket, small scooter motorbike, wilted potted plant, tiny trophy, rolled diploma with ribbon, dumbbell covered in a cobweb'),
  sheet('prop_concept', 'Đạo cụ', 10, '5x2 grid of ten objects',
    'ten concept-metaphor props — lightbulb, two separate cog gears, small rocket, balance scales, padlock, hourglass, magnifying glass, archery target, a single arrow lying apart from the target'),
  sheet('prop_tech', 'Đạo cụ', 6, '3x2 grid of six objects',
    'six technology props — a brain wired to a microchip, a boxy robot head with bored eyes, a server cabinet, a wifi signal symbol, a cluster of blank app icon squares, a circular loading spinner'),

  // ───── Data viz / UI / FX ─────
  sheet('viz_charts', 'Data viz', 6, '3x2 grid of six chart objects',
    'six blank chart graphics drawn as physical paper charts with ink lines and no labels — declining bar chart with a downward arrow, rising bar chart with an upward arrow, pie chart with one slice pulled out, line graph that spikes then crashes, half-circle gauge dial with a separate detached needle beside it, three-tier funnel'),
  sheet('ui_bubbles', 'UI', 6, '3x2 grid of six empty containers',
    'six completely empty containers with closed black ink outlines and cream or white fill — round speech bubble with tail, cloud thought bubble with trailing circles, spiky shout bubble, phone notification card with a blank icon square, simple browser window with three dots and an empty address bar, sticky note with a curled corner'),
  sheet('ui_signs', 'UI', 6, '3x2 grid of six empty sign objects',
    'six completely blank sign objects — wooden signpost, ornate 1930s cartoon title-card frame, ribbon banner, round rubber-stamp ring, warning triangle with a blank center, clipboard checklist with empty boxes and blank lines'),
  sheet('fx_emotes', 'FX', 10, '5x2 grid of ten small symbols',
    'ten comic emote symbols — question mark, exclamation mark, three sweat drops, anger vein mark, broken heart, small glowing lightbulb, dizzy spiral, two steam puffs, four-point sparkle, small rain cloud'),
  sheet('fx_motion', 'FX', 6, '3x2 grid of six effect graphics',
    'six motion effect graphics in black ink — cluster of horizontal speed lines, starburst impact flash, puffy dust cloud, curved swoosh arrow, concentric ripple rings, zigzag smoke trail'),

  // ───── Bối cảnh ─────
  plate('bg_office_openplan', 'an open-plan office with rows of identical desks and monitors receding into the distance, a wall clock without numerals, ceiling lamps, one sad potted plant'),
  plate('bg_office_meeting', 'a meeting room with a long table, empty chairs, a blank whiteboard on an easel and a blank projector screen'),
  plate('bg_room_rented', 'a tiny rented bedroom with a single bed, a small desk under a window, a clothes rack, a bare hanging lightbulb'),
  plate('bg_street_city', 'a city street with a row of shopfronts with blank awnings, a lamp post, a bus stop, simple skyline behind'),
  plate('bg_cafe', 'a cafe interior with a counter, an espresso machine, small round tables, pendant lamps, a blank menu board'),
  plate('bg_bank_counter', 'a bank lobby with a teller counter behind glass, a queue rope barrier, a blank ticket display, marble columns'),
  plate('bg_void_spotlight', 'an empty abstract stage: plain cream backdrop, one soft-edged flat spotlight circle on the floor, a few tiny floating ink specks'),
  plate('bg_title_card', 'a 1930s cartoon title-card backdrop: radiating sunburst stripes in cream and mustard from the center with an empty round medallion in the middle and decorative corner flourishes, nothing written'),
];

const GRID = { chr_duo_scenes: [2, 2], prop_office_alive: [4, 2] }; // sheets sliced by cell instead of by blob clustering
const manifest = ASSETS.map((a) => ({ ...a, ...(GRID[a.id] ? { grid: GRID[a.id] } : {}), file: `${a.id}.png`, agent: 'muse', muse_prompt: `${a.prompt}. Aspect ratio ${a.aspect}. Avoid: ${a.negative}.` }));
mkdirSync(OUT, { recursive: true });
writeFileSync(join(OUT, 'manifest.json'), JSON.stringify({ version: 1, style: STYLE, tone: TONE, you: YOU, isolation: ISO, assets: manifest }, null, 1));

let md = `# S3 Retro Rubber-Hose — Muse Prompt Catalog

> Sinh tự động từ \`build-s3-kit.mjs\`. Chuỗi đầy đủ cho từng asset nằm ở \`s3/manifest.json\` → \`muse_prompt\`.
> Mascot dẫn chuyện chưa có ở đây: sẽ thiết kế theo ảnh tham chiếu riêng.

**STYLE** (khóa cho mọi prompt)\n\n\`\`\`\n${STYLE}\n\`\`\`\n
**TONE**\n\n\`\`\`\n${TONE}\n\`\`\`\n
**Nhân vật BẠN**\n\n\`\`\`\n${YOU}\n\`\`\`\n
**ISOLATION**\n\n\`\`\`\n${ISO}\n\`\`\`\n
**NEGATIVE (sprite)**\n\n\`\`\`\n${NEG}\n\`\`\`\n
**NEGATIVE (bối cảnh)**\n\n\`\`\`\n${NEG_BG}\n\`\`\`\n
Đặt tên: \`<chr|prop|viz|ui|fx|bg>_<chủ đề>[_<biến thể>].png\`; sheet cắt ra thành \`<id>_01.png\`, \`<id>_02.png\`… theo thứ tự trái→phải, trên→dưới.
`;
let g = '';
for (const a of manifest) {
  if (a.group !== g) { g = a.group; md += `\n## ${g}\n\n| File | Số item | Nội dung |\n|---|---|---|\n`; }
  md += `| \`${a.file}\` | ${a.items} | ${a.prompt.replace(/\|/g, '\\|').split(`. ${STYLE}`)[0].replace(/^Sprite sheet for a 2D animation asset kit: |^Empty background plate for a 2D animated explainer, wide 16:9, straight-on eye-level view: /, '')} |\n`;
}
writeFileSync(join(OUT, 'S3_PROMPTS.md'), md);
console.log(`${manifest.length} assets → s3/manifest.json, s3/S3_PROMPTS.md`);
