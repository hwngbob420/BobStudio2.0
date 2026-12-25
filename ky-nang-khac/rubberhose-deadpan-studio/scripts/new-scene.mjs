// Scaffolds a scene in a project: node new-scene.mjs <target-dir> <scene-name>
// Copies the sprite library to <target-dir>/assets (once) and the scene template to <target-dir>/<scene-name>.html.
import { cpSync, existsSync, mkdirSync, copyFileSync, readdirSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const SKILL = join(dirname(fileURLToPath(import.meta.url)), '..');
const [target, name] = process.argv.slice(2);
if (!target || !name || !/^[a-z0-9][a-z0-9-]*$/.test(name)) {
  console.error('usage: node new-scene.mjs <target-dir> <scene-name>   (scene-name: lowercase letters, digits, dashes)');
  process.exit(1);
}
const dir = resolve(target);
mkdirSync(dir, { recursive: true });

const assets = join(dir, 'assets');
if (!existsSync(assets)) {
  cpSync(join(SKILL, 'studio/s3/assets'), assets, { recursive: true, filter: (src) => !src.endsWith('_report.json') });
  console.log(`copied ${readdirSync(assets).length} sprites → ${assets}`);
} else {
  // Never overwrite: the project may have added or replaced sprites. Only top up files that are missing.
  let added = 0;
  for (const f of readdirSync(join(SKILL, 'studio/s3/assets'))) {
    if (f.endsWith('.png') && !existsSync(join(assets, f))) { copyFileSync(join(SKILL, 'studio/s3/assets', f), join(assets, f)); added++; }
  }
  console.log(`assets/ already exists; added ${added} missing sprite(s)`);
}

const scene = join(dir, `${name}.html`);
if (existsSync(scene)) { console.error(`${scene} already exists — not overwritten`); process.exit(1); }
copyFileSync(join(SKILL, 'templates/scene.html'), scene);
console.log(`scene → ${scene}`);
console.log(`preview: npx --yes http-server "${dir}" -p 4173 -c-1   then open http://localhost:4173/${name}.html`);
