// raw/<id>.png  →  assets/<id>.png (background keyed to alpha, trimmed) and assets/<id>_NN.png for sprite sheets.
// Usage: node studio-asset-kit/process-assets.mjs [id ...]
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const ROOT = dirname(fileURLToPath(import.meta.url));
// KIT=s3 processes s3/manifest.json + s3/raw → s3/assets; default is the flat-vector kit in this folder.
const DIR = process.env.KIT ? join(ROOT, process.env.KIT) : ROOT;
const MANIFEST = process.env.KIT ? 'manifest.json' : 'asset-manifest.json';
const require = createRequire(import.meta.url);
const { loadImage, createCanvas } = require('@napi-rs/canvas');

// Sprite sheets: how many separate items to cut out (reading order: rows, then left→right).
const SHEETS = {
  viz_candles_set: 8, viz_funnel_tiers: 3, ico_gears_set: 3, ico_coin_spin_sheet: 4, ico_card_broken_halves: 2,
  ico_invoice_torn_halves: 2, ico_scale_parts: 4, ico_lock_parts: 2, fx_speedlines_set: 3, bg_office_layer_near: 3, bg_market_layer_near: 3, bg_mind_layer_near: 6, bg_mind_layer_mid: 5, fx_sparkles_set: 6, fx_arrow_curvy_set: 4,
};
const TOL = Number(process.env.TOL) || 60;   // colour distance to the key colour that still counts as background
const PAD = 4;    // transparent margin kept around trimmed sprites

const KEY = { white: [255, 255, 255], green: [0, 255, 0] };
const dist = (d, i, k) => Math.hypot(d[i] - k[0], d[i + 1] - k[1], d[i + 2] - k[2]);

function keyOut(img, key, global, holes) {
  const { width: w, height: h, data: d } = img;
  const bg = new Uint8Array(w * h);
  if (global) {
    // Line-art layers: every background-coloured pixel goes, with alpha proportional to distance (keeps anti-aliasing).
    for (let p = 0; p < w * h; p++) {
      const a = Math.min(1, dist(d, p * 4, key) / 30); // steep ramp: light-grey grid lines must stay visible
      d[p * 4 + 3] = Math.round(a * 255);
      bg[p] = a === 0;
    }
    return bg;
  }
  // Flood fill from the canvas border so enclosed fills of the key colour (white head, white screens) survive.
  const stack = [];
  const push = (p) => { if (!bg[p] && dist(d, p * 4, key) < TOL) { bg[p] = 1; stack.push(p); } };
  for (let x = 0; x < w; x++) { push(x); push((h - 1) * w + x); }
  for (let y = 0; y < h; y++) { push(y * w); push(y * w + w - 1); }
  while (stack.length) {
    const p = stack.pop(), x = p % w;
    if (x > 0) push(p - 1);
    if (x < w - 1) push(p + 1);
    if (p >= w) push(p - w);
    if (p < w * (h - 1)) push(p + w);
  }
  for (let p = 0; p < w * h; p++) {
    // holes: enclosed pure-key areas (gear holes, a padlock shackle) are background too. Only for objects —
    // characters keep their white eyes and gloves.
    if (holes && !bg[p] && dist(d, p * 4, key) < 22) bg[p] = 1;
  }
  for (let p = 0; p < w * h; p++) {
    if (bg[p]) { d[p * 4 + 3] = 0; continue; }
    // Soften the 1px fringe next to removed background.
    const x = p % w;
    const edge = (x > 0 && bg[p - 1]) || (x < w - 1 && bg[p + 1]) || (p >= w && bg[p - w]) || (p < w * (h - 1) && bg[p + w]);
    if (edge) d[p * 4 + 3] = Math.round(Math.min(1, dist(d, p * 4, key) / 200) * 255);
  }
  return bg;
}

function components(bg, w, h) {
  const label = new Int32Array(w * h), boxes = [];
  for (let s = 0; s < w * h; s++) {
    if (bg[s] || label[s]) continue;
    const b = { x0: w, y0: h, x1: 0, y1: 0, n: 0 }, stack = [s];
    label[s] = boxes.length + 1;
    while (stack.length) {
      const p = stack.pop(), x = p % w, y = (p / w) | 0;
      b.n++; b.x0 = Math.min(b.x0, x); b.x1 = Math.max(b.x1, x); b.y0 = Math.min(b.y0, y); b.y1 = Math.max(b.y1, y);
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) {
        const nx = x + dx, ny = y + dy;
        if (nx < 0 || ny < 0 || nx >= w || ny >= h) continue;
        const q = ny * w + nx;
        if (!bg[q] && !label[q]) { label[q] = boxes.length + 1; stack.push(q); }
      }
    }
    boxes.push(b);
  }
  return boxes.filter((b) => b.n > w * h * 0.0002); // drop specks
}

const gap = (a, b) => Math.max(0, Math.max(a.x0 - b.x1, b.x0 - a.x1), Math.max(a.y0 - b.y1, b.y0 - a.y1));
const union = (a, b) => ({ x0: Math.min(a.x0, b.x0), y0: Math.min(a.y0, b.y0), x1: Math.max(a.x1, b.x1), y1: Math.max(a.y1, b.y1), n: a.n + b.n });

// Reduce the blobs to `count` items (a sparkle burst or a line cluster is many blobs but one item).
function cluster(boxes, count, grid, W, H) {
  boxes = [...boxes];
  if (grid) {
    // [cols, rows]: every blob goes to the cell its centre falls in (multi-figure vignettes).
    const cells = new Map();
    for (const b of boxes) {
      const k = Math.min(grid[1] - 1, ((b.y0 + b.y1) / 2 / H * grid[1]) | 0) * grid[0] + Math.min(grid[0] - 1, ((b.x0 + b.x1) / 2 / W * grid[0]) | 0);
      cells.set(k, cells.has(k) ? union(cells.get(k), b) : b);
    }
    return [...cells.entries()].sort((x, y) => x[0] - y[0]).map(([, b]) => b);
  }
  // Merge the cheapest pair, where cost = gap x sqrt(size of the smaller blob): small sub-parts (steam, drops,
  // a detached question mark) join their owner across a wide gap before two big neighbouring items ever merge.
  const cost = (a, b) => gap(a, b) * Math.sqrt(Math.min(a.n, b.n));
  while (boxes.length > count) {
    let best = [0, 1, Infinity];
    for (let i = 0; i < boxes.length; i++) for (let j = i + 1; j < boxes.length; j++) {
      const c = cost(boxes[i], boxes[j]);
      if (c < best[2]) best = [i, j, c];
    }
    const [i, j] = best;
    boxes[i] = union(boxes[i], boxes[j]);
    boxes.splice(j, 1);
  }
  // Reading order: bucket into rows by vertical overlap, then left→right.
  boxes.sort((a, b) => a.y0 - b.y0);
  const rows = [];
  for (const b of boxes) {
    const cy = (b.y0 + b.y1) / 2;
    const row = rows.find((r) => cy > r.y0 && cy < r.y1);
    if (row) { row.items.push(b); row.y1 = Math.max(row.y1, b.y1); } else rows.push({ y0: b.y0, y1: b.y1, items: [b] });
  }
  return rows.flatMap((r) => r.items.sort((a, b) => a.x0 - b.x0));
}

function crop(canvas, b) {
  const x = Math.max(0, b.x0 - PAD), y = Math.max(0, b.y0 - PAD);
  const w = Math.min(canvas.width, b.x1 + PAD + 1) - x, h = Math.min(canvas.height, b.y1 + PAD + 1) - y;
  const c = createCanvas(w, h);
  c.getContext('2d').drawImage(canvas, x, y, w, h, 0, 0, w, h);
  return c;
}

mkdirSync(join(DIR, 'assets'), { recursive: true });
const only = process.argv.slice(2);
const manifest = JSON.parse(readFileSync(join(DIR, MANIFEST), 'utf8')).assets;
// A partial run (ids given) must not forget the sprites it did not touch.
const REPORT = join(DIR, 'assets', '_report.json');
const report = only.length && existsSync(REPORT) ? JSON.parse(readFileSync(REPORT, 'utf8')) : {};
for (const a of manifest) {
  if (only.length && !only.includes(a.id)) continue;
  const src = join(DIR, 'raw', `${a.id}.png`);
  if (!existsSync(src)) continue;
  const im = await loadImage(readFileSync(src));
  const canvas = createCanvas(im.width, im.height), ctx = canvas.getContext('2d');
  ctx.drawImage(im, 0, 0);
  const px = ctx.getImageData(0, 0, im.width, im.height);
  if (a.items > 1) SHEETS[a.id] = a.items; // S3 manifest carries the item count itself
  const isBg = a.id.startsWith('bg_');
  if (a.key === 'none') { writeFileSync(join(DIR, 'assets', `${a.id}.png`), canvas.toBuffer('image/png')); report[a.id] = { size: [im.width, im.height], plate: true }; continue; }
  const bg = keyOut(px, KEY[a.key], isBg && a.id.endsWith('_far'), !!process.env.KIT && /^(prop|fx)_/.test(a.id));
  ctx.putImageData(px, 0, 0);

  const out = (name, c) => writeFileSync(join(DIR, 'assets', `${name}.png`), c.toBuffer('image/png'));
  if (isBg || a.id === 'chr_stickman_rig_sheet') {
    out(a.id, canvas); // full-frame layers keep their 16:9 canvas so they stack 1:1
    report[a.id] = { size: [im.width, im.height] };
    if (!SHEETS[a.id]) continue;
  }
  const boxes = components(bg, im.width, im.height);
  if (!boxes.length) { report[a.id] = { error: 'empty after keying' }; continue; }
  const all = boxes.reduce(union);
  if (!isBg) {
    const whole = crop(canvas, all);
    out(a.id, whole);
    report[a.id] = { size: [whole.width, whole.height], blobs: boxes.length };
  }
  if (SHEETS[a.id]) {
    const items = cluster(boxes, SHEETS[a.id], a.grid, im.width, im.height);
    report[a.id].items = items.map((b, i) => {
      const c = crop(canvas, b);
      out(`${a.id}_${String(i + 1).padStart(2, '0')}`, c);
      return [c.width, c.height];
    });
    if (items.length !== SHEETS[a.id]) report[a.id].warn = `expected ${SHEETS[a.id]} items, got ${items.length}`;
  }
}
writeFileSync(join(DIR, 'assets', '_report.json'), JSON.stringify(report, null, 1));
for (const [k, v] of Object.entries(report)) console.log(k, JSON.stringify(v));
