// Sends every manifest prompt to Bobdad Hub (agent muse, kind image) and saves results to raw/<id>.png.
// Resumable: state lives in raw/_state.json. Usage: HUB_KEY=... node studio-asset-kit/muse-batch.mjs [id ...]
import { readFileSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const DIR = dirname(fileURLToPath(import.meta.url));
const RAW = process.env.RAW_DIR ? join(DIR, process.env.RAW_DIR) : join(DIR, 'raw'); // override for side batches (style samples)
const STATE = join(RAW, '_state.json');
const CONCURRENCY = 2; // hub allows at most 2 running requests per key
const require = createRequire(import.meta.url);
const { loadImage, createCanvas } = require('@napi-rs/canvas');

const URL_ = 'https://bobdad.afetech.pro/mcp';
const H = { 'content-type': 'application/json', accept: 'application/json, text/event-stream', authorization: `Key ${process.env.HUB_KEY}` };
let rpcId = 0;
async function rpc(method, params, notify = false) {
  const body = { jsonrpc: '2.0', method, params };
  if (!notify) body.id = ++rpcId;
  const res = await fetch(URL_, { method: 'POST', headers: H, body: JSON.stringify(body) });
  const sid = res.headers.get('mcp-session-id');
  if (sid) H['mcp-session-id'] = sid;
  if (notify) return;
  const text = await res.text();
  if (!res.ok) throw new Error(`${res.status} ${text.slice(0, 300)}`);
  if (res.headers.get('content-type')?.includes('event-stream')) {
    const data = text.split('\n').filter((l) => l.startsWith('data:')).map((l) => JSON.parse(l.slice(5)));
    return data.find((d) => d.id === body.id) ?? data.at(-1);
  }
  return JSON.parse(text);
}
const call = async (name, args) => {
  const r = await rpc('tools/call', { name, arguments: args });
  const t = r.result?.content?.find((c) => c.type === 'text')?.text;
  if (!t) throw new Error(JSON.stringify(r).slice(0, 300));
  try { return JSON.parse(t); } catch { throw new Error(t.slice(0, 300)); }
};
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

mkdirSync(RAW, { recursive: true });
const state = existsSync(STATE) ? JSON.parse(readFileSync(STATE, 'utf8')) : {};
const save = () => writeFileSync(STATE, JSON.stringify(state, null, 1));

const only = process.argv.slice(2);
const assets = JSON.parse(readFileSync(join(DIR, process.env.MANIFEST || 'asset-manifest.json'), 'utf8')).assets
  .filter((a) => (only.length ? only.includes(a.id) : true))
  .filter((a) => only.length || !existsSync(join(RAW, `${a.id}.png`)));

await rpc('initialize', { protocolVersion: '2025-03-26', capabilities: {}, clientInfo: { name: 'asset-kit', version: '1' } });
await rpc('notifications/initialized', {}, true);

async function produce(a) {
  let s = state[a.id];
  if (!s?.request_id || only.length) {
    let r;
    // The hub rejects a 3rd running request; wait for a free slot instead of failing.
    for (;;) {
      try { r = await call('hub_run', { kind: 'image', agent: a.agent || process.env.AGENT || 'muse', prompt: a.muse_prompt, images: 1, wait_seconds: 0 }); break; }
      catch (e) { if (!/already have/.test(String(e))) throw e; await sleep(20000); }
    }
    s = state[a.id] = { request_id: r.request_id, status: r.status };
    save();
  }
  for (let i = 0; i < 60; i++) {
    const r = await call('hub_get_result', { request_id: s.request_id });
    if (r.status !== 'IN_PROGRESS' && r.status !== 'QUEUED' && r.status !== 'PENDING') {
      s.status = r.status; s.charged = r.cost?.charged; save();
      const d = r.downloads?.[0];
      if (r.status !== 'COMPLETED' || !d) { state[a.id] = { status: 'FAILED', detail: JSON.stringify(r).slice(0, 400) }; save(); return; }
      const buf = Buffer.from(await (await fetch(d.url, { headers: { authorization: H.authorization } })).arrayBuffer());
      const img = await loadImage(buf);
      const c = createCanvas(img.width, img.height);
      c.getContext('2d').drawImage(img, 0, 0);
      writeFileSync(join(RAW, `${a.id}.png`), c.toBuffer('image/png'));
      s.size = `${img.width}x${img.height}`; save();
      console.log(`ok   ${a.id} ${s.size}`);
      return;
    }
    await sleep(20000);
  }
  s.status = 'TIMEOUT'; save();
}

const queue = [...assets];
await Promise.all(Array.from({ length: CONCURRENCY }, async () => {
  for (let a; (a = queue.shift());) {
    try { await produce(a); } catch (e) { state[a.id] = { status: 'FAILED', detail: String(e).slice(0, 300) }; save(); console.log(`FAIL ${a.id} ${e}`); }
  }
}));
const failed = Object.entries(state).filter(([, s]) => s.status !== 'COMPLETED').map(([k]) => k);
console.log(`done. failed: ${failed.join(', ') || 'none'}`);
