// Review aid: tiles every assets/*.png on a tinted backdrop so alpha cutouts are visible. Writes review/sheet_NN.png.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
const ROOT = dirname(fileURLToPath(import.meta.url));
const DIR = process.env.KIT ? join(ROOT, process.env.KIT) : ROOT;
const require = createRequire(import.meta.url);
const { loadImage, createCanvas } = require('@napi-rs/canvas');
const files = readdirSync(join(DIR, 'assets')).filter((f) => f.endsWith('.png')).sort();
const COLS = 5, ROWS = 4, CW = 380, CH = 300;
mkdirSync(join(DIR, 'review'), { recursive: true });
for (let s = 0; s * COLS * ROWS < files.length; s++) {
  const c = createCanvas(COLS * CW, ROWS * CH), ctx = c.getContext('2d');
  ctx.fillStyle = '#F2B8D0'; ctx.fillRect(0, 0, c.width, c.height);
  const page = files.slice(s * COLS * ROWS, (s + 1) * COLS * ROWS);
  for (const [i, f] of page.entries()) {
    const im = await loadImage(readFileSync(join(DIR, 'assets', f)));
    const x = (i % COLS) * CW, y = ((i / COLS) | 0) * CH;
    const k = Math.min((CW - 20) / im.width, (CH - 50) / im.height);
    ctx.drawImage(im, x + (CW - im.width * k) / 2, y + 10 + (CH - 50 - im.height * k) / 2, im.width * k, im.height * k);
    ctx.fillStyle = '#1B1F3B'; ctx.font = '17px sans-serif';
    ctx.fillText(f.replace('.png', '') + ` ${im.width}x${im.height}`, x + 8, y + CH - 14);
    ctx.strokeStyle = '#fff'; ctx.strokeRect(x, y, CW, CH);
  }
  writeFileSync(join(DIR, 'review', `sheet_${String(s + 1).padStart(2, '0')}.png`), c.toBuffer('image/png'));
}
console.log(files.length, 'files');
