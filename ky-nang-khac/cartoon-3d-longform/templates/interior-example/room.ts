// The basement: one cut-away room built from boxes and painted canvases, lit by the shared two-tone shader (shade.ts).
// twoTone discards point/spot lights, so: the "sun" is the window / monitor key (camera-relative, per shot), the neon
// and screens are HDR emissives (bloom threshold 1.0) and the purple spill is the shade lift + character tint.
import * as THREE from "three";
import { TONE, CHAR, untone } from "../film/shade";
import { Batch, boxGeo, V, lam } from "../film/build";
import { ctex, rep, rng } from "../film/paint";
import { NOINK } from "../film/ink";
import { Pool, Actor, Fx, SU } from "../film/cast";
import { Pen } from "../film/toon";
import { drawJason, JPose } from "./jason";

export type V3 = [number, number, number];
export const ROOM = { x0: -2.6, x1: 2.6, z0: -2.2, z1: 2.2, h: 2.35 };

// ---------------- look presets ----------------
type C3 = [number, number, number];
type Look = { lit: C3; shade: C3; lift: C3; charTint: C3; charShade: number; sideTint: C3; sun: string; sunI: number; sat: number; bg: string };
export const LOOKS: Record<"leak" | "rgb", Look> = {
  leak: { lit: [1.15, 1.0, 0.8], shade: [0.27, 0.28, 0.4], lift: [0.04, 0.045, 0.09], charTint: [1, 0.93, 0.84], charShade: 0.8, sideTint: [0.84, 0.86, 1.0], sun: "#ffe2b8", sunI: 2.0, sat: 1.0, bg: "#14111c" },
  rgb: { lit: [0.66, 0.42, 1.0], shade: [0.13, 0.1, 0.27], lift: [0.05, 0.03, 0.14], charTint: [0.95, 0.82, 1.0], charShade: 0.78, sideTint: [0.7, 0.62, 1.0], sun: "#b58bff", sunI: 2.0, sat: 1.05, bg: "#0d0a1a" },
};
const lerp3 = (a: C3, b: C3, k: number): C3 => [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];

// ---------------- painted textures ----------------
const carpet = () => ctex("carpet", 512, 512, (g, r) => {
  g.fillStyle = "#6a7388"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 2600; i++) { g.fillStyle = ["#5c657b", "#7b849a", "#646d83", "#737c92"][i % 4]; g.fillRect(r() * 512, r() * 512, 2 + r() * 4, 2 + r() * 3); }
  for (let i = 0; i < 24; i++) { g.fillStyle = "rgba(40,36,60,.10)"; g.beginPath(); g.ellipse(r() * 512, r() * 512, 20 + r() * 50, 12 + r() * 30, r() * 3, 0, 7); g.fill(); }
});
const panel = () => ctex("panel", 512, 512, (g, r) => {
  g.fillStyle = "#7c5a44"; g.fillRect(0, 0, 512, 512);
  for (let x = 0; x < 512; x += 64) {
    g.fillStyle = ["#86614a", "#76553f", "#815d46"][(x / 64) % 3]; g.fillRect(x, 0, 62, 512);
    g.fillStyle = "rgba(30,18,12,.55)"; g.fillRect(x + 62, 0, 2, 512);
    for (let i = 0; i < 12; i++) { g.strokeStyle = "rgba(60,36,24,.25)"; g.lineWidth = 1.5; g.beginPath(); const y = r() * 512; g.moveTo(x + 6, y); g.lineTo(x + 56, y + (r() - 0.5) * 14); g.stroke(); }
  }
});
const plaster = () => ctex("plaster", 512, 512, (g, r) => {
  g.fillStyle = "#9a8f86"; g.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 40; i++) { g.fillStyle = "rgba(60,50,60,.07)"; g.beginPath(); g.ellipse(r() * 512, r() * 512, 20 + r() * 60, 12 + r() * 40, r() * 3, 0, 7); g.fill(); }
});
const tiles = () => ctex("ceilTiles", 512, 512, (g, r) => {
  g.fillStyle = "#b9b2a4"; g.fillRect(0, 0, 512, 512);
  g.strokeStyle = "#4b4538"; g.lineWidth = 5;
  for (let i = 0; i <= 512; i += 128) { g.beginPath(); g.moveTo(i, 0); g.lineTo(i, 512); g.moveTo(0, i); g.lineTo(512, i); g.stroke(); }
  for (let i = 0; i < 500; i++) { g.fillStyle = "rgba(70,60,50,.28)"; g.fillRect(r() * 512, r() * 512, 2, 2); }
  g.fillStyle = "rgba(150,120,60,.28)"; g.beginPath(); g.ellipse(300, 300, 70, 46, 0.4, 0, 7); g.fill();
});
const mattress = () => ctex("mattress", 256, 256, (g, r) => {
  g.fillStyle = "#a9b2c4"; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 18; i++) { g.strokeStyle = "rgba(70,80,110,.22)"; g.lineWidth = 3; g.beginPath(); g.moveTo(0, i * 15 + r() * 4); g.lineTo(256, i * 15 + r() * 4); g.stroke(); }
});
/** abstract chat-like screen: coloured bars only, nothing readable */
const screenTex = (key: string, seed: number, hue: string, busy: boolean) => ctex(key, 512, 320, (g, r) => {
  void seed;
  g.fillStyle = "#17142a"; g.fillRect(0, 0, 512, 320);
  g.fillStyle = hue; g.fillRect(0, 0, 512, 26);
  if (busy) {
    for (let i = 0; i < 11; i++) { g.fillStyle = ["#9d7bff", "#5fd3ff", "#ff7bb8", "#ffd35f", "#7bffb0"][i % 5]; g.fillRect(14, 44 + i * 24, 18, 14); g.fillStyle = "rgba(235,235,255,.55)"; g.fillRect(40, 46 + i * 24, 70 + r() * 260, 9); }
  } else {
    g.fillStyle = "#231f3d"; g.fillRect(14, 44, 360, 250);
    g.fillStyle = "#9d7bff"; g.fillRect(14, 44, 360, 8);
    g.fillStyle = "#1c1932"; g.fillRect(386, 44, 112, 250);
    for (let i = 0; i < 6; i++) { g.fillStyle = "rgba(235,235,255,.35)"; g.fillRect(394, 56 + i * 36, 60 + r() * 36, 8); }
  }
});
const shaftTex = () => ctex("shaft", 64, 256, (g) => {
  const gr = g.createLinearGradient(0, 0, 0, 256);
  gr.addColorStop(0, "rgba(255,226,170,0.55)"); gr.addColorStop(0.6, "rgba(255,226,170,0.16)"); gr.addColorStop(1, "rgba(255,226,170,0)");
  g.fillStyle = gr; g.fillRect(0, 0, 64, 256);
  const gh = g.createLinearGradient(0, 0, 64, 0); gh.addColorStop(0, "rgba(0,0,0,.9)"); gh.addColorStop(0.2, "rgba(0,0,0,0)"); gh.addColorStop(0.8, "rgba(0,0,0,0)"); gh.addColorStop(1, "rgba(0,0,0,.9)");
  g.globalCompositeOperation = "destination-out"; g.fillStyle = gh; g.fillRect(0, 0, 64, 256);
});

const M = (key: string, color: string, extra: THREE.MeshLambertMaterialParameters = {}) => lam(key, () => ({ color, ...extra }));
const T = (key: string, tex: THREE.Texture, color = "#ffffff") => lam(key, () => ({ color, map: tex }));
const bx = (b: Batch, mat: THREE.Material, x0: number, y0: number, z0: number, x1: number, y1: number, z1: number, tile = 0) =>
  b.add(boxGeo(V(x0, y0, z0), V(x1, y1, z1), tile, true), mat);
const emissive = (color: string, k: number, map?: THREE.Texture) => new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(k), map: map ?? null });

type Wall = { mesh: THREE.Mesh; n: THREE.Vector3; p: THREE.Vector3 };

export type FxSpec = { key: string; cw: number; ch: number; draw: (p: Pen) => void; at: V3; w: number; h: number; rot?: number; soft?: boolean; flat?: boolean };
export type RoomState = {
  rgb: number;            // 0 = afternoon leak, 1 = RGB on
  flicker?: number;       // 0..1 multiplies neon/screen intensity
  powerOn?: boolean;      // power strip switch lit
  shake?: number;         // ceiling / window vibration amplitude (m)
  jason?: { at: V3; pose: JPose; scale?: number; roll?: number; yaw?: number; mirror?: boolean; seed?: number } | null;
  fx?: FxSpec[];
  glass?: boolean;
};

export class Room {
  root = new THREE.Group();
  private pool = new Pool();
  private actors: Actor[] = [];
  private fxs: Fx[] = [];
  private sun: THREE.DirectionalLight; private hemi: THREE.HemisphereLight;
  private walls: Wall[] = [];
  private neon: THREE.MeshBasicMaterial[] = []; private screens: THREE.MeshBasicMaterial[] = []; private screenCols: THREE.Color[] = [];
  private doorGlow: THREE.MeshBasicMaterial; private windowGlow: THREE.MeshBasicMaterial; private strip: THREE.MeshBasicMaterial;
  private shaft: THREE.Mesh; private windowG = new THREE.Group(); private ceiling: THREE.Mesh;
  private shakeObjs: THREE.Object3D[] = [];
  private chairG = new THREE.Group();
  private micG = new THREE.Group();
  private glassMesh: THREE.Mesh;
  private v = new THREE.Vector3();

  constructor() {
    const R = this.root, b = new Batch(), { x0, x1, z0, z1, h } = ROOM;
    // ---- shell: planes with inward normals, hidden when the camera is behind them ----
    const plane = (w: number, hh: number, mat: THREE.Material, pos: V3, rot: V3, n: V3) => {
      const m = new THREE.Mesh(new THREE.PlaneGeometry(w, hh), mat);
      m.position.set(...pos); m.rotation.set(...rot); m.receiveShadow = true; R.add(m);
      this.walls.push({ mesh: m, n: new THREE.Vector3(...n), p: new THREE.Vector3(...pos) });
      return m;
    };
    const floorMat = T("fl", rep(carpet(), 5, 4.4)), wallMat = T("wl", rep(panel(), 3, 1)), wallB = T("wlB", rep(plaster(), 4, 2)), ceilMat = T("cl", rep(tiles(), 5, 4.4));
    plane(5.2, 4.4, floorMat, [0, 0, 0], [-Math.PI / 2, 0, 0], [0, 1, 0]);
    this.ceiling = plane(5.2, 4.4, ceilMat, [0, h, 0], [Math.PI / 2, 0, 0], [0, -1, 0]);
    plane(5.2, h, wallB, [0, h / 2, z0], [0, 0, 0], [0, 0, 1]);
    plane(5.2, h, wallMat, [0, h / 2, z1], [0, Math.PI, 0], [0, 0, -1]);
    plane(4.4, h, wallMat, [x0, h / 2, 0], [0, Math.PI / 2, 0], [1, 0, 0]);
    plane(4.4, h, wallB, [x1, h / 2, 0], [0, -Math.PI / 2, 0], [-1, 0, 0]);
    // skirting + wainscot band so the walls read as a room, not a box
    bx(b, M("skirt", "#d8d0c4"), x0, 0, z0, x1, 0.12, z0 + 0.03); bx(b, M("skirt", "#d8d0c4"), x0, 0, z0, x0 + 0.03, 0.12, z1); bx(b, M("skirt", "#d8d0c4"), x1 - 0.03, 0, z0, x1, 0.12, z1);

    // ---- bed (twin mattress on the floor, left wall, head to the back) ----
    const sheet = M("mat", "#aab3c6");
    bx(b, sheet, -2.58, 0.0, -1.95, -1.55, 0.3, 0.12);
    bx(b, M("pillow", "#d9d3c8"), -2.5, 0.3, -1.9, -1.8, 0.41, -1.45);
    bx(b, M("blanket", "#4f6a94"), -2.55, 0.3, -0.75, -1.58, 0.4, 0.1);
    bx(b, M("blanket2", "#44597c"), -2.5, 0.4, -0.55, -1.7, 0.46, -0.05);
    bx(b, M("sheetrum", "#8f98ad"), -2.55, 0.3, -0.15, -1.9, 0.37, 0.1);

    // ---- desk, chair, PC ----
    const wood = M("desk", "#2f2c3b"), metal = M("metal", "#3a3a46");
    bx(b, wood, 0.25, 0.72, -2.18, 2.58, 0.77, -1.42);
    for (const [lx, lz] of [[0.3, -2.12], [2.5, -2.12], [0.3, -1.48], [2.5, -1.48]]) bx(b, metal, lx - 0.025, 0, lz - 0.025, lx + 0.025, 0.72, lz + 0.025);
    // PC tower on the floor beside the desk, with an RGB window
    bx(b, M("tower", "#23212e"), 2.05, 0, -2.1, 2.5, 0.5, -1.7);
    // keyboard + mouse
    bx(b, M("kb", "#17151f"), 0.95, 0.77, -1.72, 1.55, 0.8, -1.5);
    bx(b, M("mouse", "#17151f"), 1.72, 0.77, -1.64, 1.8, 0.795, -1.56);
    // chair (gaming): seat, back, base
    // gaming chair: its back is on the monitor side so the front-facing Jason card sits against it from the room side
    const cb = new Batch(), chair = M("chair", "#2a2438"), chairAcc = M("chairAcc", "#6f3fc9");
    bx(cb, chair, 1.0, 0.44, -1.2, 1.5, 0.5, -0.72);
    bx(cb, chair, 1.0, 0.5, -1.3, 1.5, 1.25, -1.22);
    bx(cb, chairAcc, 1.02, 0.52, -1.28, 1.08, 1.2, -1.22); bx(cb, chairAcc, 1.42, 0.52, -1.28, 1.48, 1.2, -1.22);
    bx(cb, metal, 1.23, 0.1, -0.98, 1.27, 0.44, -0.94);
    for (let i = 0; i < 5; i++) { const a = (i / 5) * Math.PI * 2; bx(cb, metal, 1.25 + Math.cos(a) * 0.22 - 0.02, 0.04, -0.96 + Math.sin(a) * 0.22 - 0.02, 1.25 + Math.cos(a) * 0.22 + 0.02, 0.1, -0.96 + Math.sin(a) * 0.22 + 0.02); }
    cb.build(this.chairG, true); R.add(this.chairG);
    // salt lamp, iPad on a stand, power strip on the floor
    bx(b, M("lampBase", "#5a4638"), 2.2, 0.77, -1.9, 2.4, 0.8, -1.7);
    bx(b, M("ipad", "#bdbfc9"), 0.35, 0.77, -1.55, 0.7, 0.95, -1.5);
    bx(b, M("strip", "#e8e4d6"), 0.5, 0.0, -1.16, 0.98, 0.06, -1.04);
    bx(b, M("stripSw", "#2a2a33"), 0.86, 0.06, -1.13, 0.94, 0.075, -1.07);
    bx(b, M("cable", "#1d1b24"), 0.98, 0.0, -1.12, 2.05, 0.02, -1.09);
    // dresser + laundry basket + junk
    bx(b, M("dresser", "#6a5242"), -2.55, 0, 0.9, -1.95, 0.8, 1.9);
    // thin door in the front wall (+z) with a lit gap under it
    bx(b, M("door", "#7b6a58"), 1.2, 0, z1 - 0.03, 2.1, 2.05, z1);

    // ---- monitors (frames are batched; screens are emissive quads) ----
    const frame = M("mon", "#14121c");
    for (const [mx, key, hue, busy] of [[0.88, "scrA", "#6c4bd8", true], [1.62, "scrB", "#2f9fd8", false]] as [number, string, string, boolean][]) {
      bx(b, frame, mx - 0.34, 0.95, -1.9, mx + 0.34, 1.34, -1.86);
      bx(b, metal, mx - 0.03, 0.77, -1.9, mx + 0.03, 0.95, -1.84);
      const sm = emissive("#ffffff", 1.35, screenTex(key, 1, hue, busy));
      const s = new THREE.Mesh(new THREE.PlaneGeometry(0.62, 0.34), sm); s.position.set(mx, 1.145, -1.855); R.add(s);
      this.screens.push(sm); this.screenCols.push(new THREE.Color(1.35, 1.35, 1.35));
    }
    // boom arm: pole + arm + mic capsule
    bx(b, metal, 0.4, 0.77, -1.95, 0.44, 1.3, -1.91);
    bx(b, metal, 0.4, 1.28, -1.95, 1.18, 1.32, -1.91);
    const mb = new Batch(); bx(mb, metal, 1.14, 1.26, -1.95, 1.18, 1.3, -1.3); bx(mb, M("mic", "#1b1a24"), 1.1, 1.14, -1.34, 1.22, 1.28, -1.26); mb.build(this.micG, true); R.add(this.micG);

    // ---- cans (instanced), laundry basket ----
    const canG = new THREE.CylinderGeometry(0.033, 0.033, 0.13, 10), canM = M("can", "#a6e22e"), canTop = M("canTop", "#cfd3da");
    const cans: V3[] = [];
    for (let l = 0; l < 4; l++) for (let i = 0; i < 4 - l; i++) for (let j = 0; j < 4 - l; j++) cans.push([-1.2 + (i + l * 0.5) * 0.068, 0.065 + l * 0.12, 0.95 + (j + l * 0.5) * 0.068]);
    const rnd = rng(11);
    for (let i = 0; i < 16; i++) cans.push([-1.9 + rnd() * 3.2, 0.033, -0.2 + rnd() * 2.2]);
    const im = new THREE.InstancedMesh(canG, canM, cans.length), it = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.031, 0.031, 0.012, 10), canTop, cans.length);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion();
    cans.forEach((c, i) => {
      const lying = i >= cans.length - 16;
      q.setFromEuler(new THREE.Euler(lying ? Math.PI / 2 : 0, rnd() * 3, 0));
      m4.compose(V(c[0], c[1], c[2]), q, V(1, 1, 1)); im.setMatrixAt(i, m4);
      m4.compose(V(c[0], c[1] + (lying ? 0 : 0.071), c[2]), q, V(1, 1, 1)); it.setMatrixAt(i, m4);
    });
    im.castShadow = true; it.castShadow = true; R.add(im, it);
    const basket = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.24, 0.5, 14, 1, true), M("basket", "#5a6a8a", { side: THREE.DoubleSide }));
    basket.position.set(-2.1, 0.25, 1.3); basket.castShadow = true; R.add(basket);
    for (const [cx, cy, cz, cc] of [[-2.1, 0.5, 1.3, "#c9564a"], [-2.0, 0.55, 1.38, "#4a8fc9"], [-2.2, 0.52, 1.22, "#e3d27a"], [-2.05, 0.48, 1.15, "#7a9a5a"]] as [number, number, number, string][]) {
      const s = new THREE.Mesh(new THREE.SphereGeometry(0.15, 10, 8), M("cloth" + cc, cc)); s.position.set(cx, cy, cz); s.scale.set(1.3, 0.8, 1); R.add(s);
    }
    // empty glass on the floor (beat 4)
    this.glassMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.04, 0.032, 0.12, 12, 1, true), M("glass", "#bfe3f2", { side: THREE.DoubleSide, transparent: true, opacity: 0.6 }));
    this.glassMesh.position.set(-1.35, 0.06, -1.2); R.add(this.glassMesh);
    b.build(R, true);

    // ---- window (high, back wall) + blinds + light shaft ----
    this.windowGlow = emissive("#fff0cf", 2.4);
    const win = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 0.4), this.windowGlow); win.position.set(-1.55, 1.8, z0 + 0.035); this.windowG.add(win);
    for (let i = 0; i < 6; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(0.97, 0.022, 0.02), M("slat", "#b9b0a2")); s.position.set(-1.55, 1.64 + i * 0.065, z0 + 0.05); this.windowG.add(s); }
    const wf = new THREE.Mesh(new THREE.BoxGeometry(1.05, 0.5, 0.03), M("winFrame", "#3a3040")); wf.position.set(-1.55, 1.8, z0 + 0.0); this.windowG.add(wf);
    R.add(this.windowG); this.shakeObjs.push(this.windowG);
    this.shaft = new THREE.Mesh(new THREE.PlaneGeometry(0.95, 3.4), new THREE.MeshBasicMaterial({ map: shaftTex(), transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
    this.shaft.position.set(-1.45, 0.95, -1.25); this.shaft.rotation.set(-0.35, 0, 0.12); this.shaft.layers.set(NOINK); R.add(this.shaft);

    // ---- neon: vertical corner strip + horizontal strip on the back wall + tower RGB + salt lamp ----
    const neonM = emissive("#a65bff", 3.0); this.neon.push(neonM);
    const nA = new THREE.Mesh(new THREE.BoxGeometry(0.04, 1.9, 0.04), neonM); nA.position.set(x1 - 0.03, 1.1, z0 + 0.03); R.add(nA);
    const nB = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.04, 0.04), neonM); nB.position.set(1.5, 1.72, z0 + 0.03); R.add(nB);
    const nC = new THREE.Mesh(new THREE.BoxGeometry(0.04, 1.9, 0.04), neonM); nC.position.set(x1 - 0.03, 1.1, z0 + 0.03); void nC;
    const rgbM = emissive("#ff4fa8", 2.6); this.neon.push(rgbM);
    const tw = new THREE.Mesh(new THREE.PlaneGeometry(0.34, 0.3), rgbM); tw.position.set(2.275, 0.28, -1.695); R.add(tw);
    const lampM = emissive("#ff9a4a", 1.8); const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.1, 12, 10), lampM); lamp.position.set(2.3, 0.88, -1.8); lamp.scale.set(1, 1.15, 1); R.add(lamp); this.neon.push(lampM);
    // door glow (lit gap under the door) and the power-strip switch lamp
    this.doorGlow = emissive("#ffe9b8", 2.2);
    const dg = new THREE.Mesh(new THREE.PlaneGeometry(0.88, 0.012), this.doorGlow); dg.position.set(1.65, 0.006, z1 - 0.012); dg.rotation.y = Math.PI; R.add(dg);
    this.strip = emissive("#ff3030", 0);
    const sw = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.02, 0.04), this.strip); sw.position.set(0.7, 0.07, -1.1); R.add(sw);

    // ---- lights ----
    this.hemi = new THREE.HemisphereLight("#8a86b0", "#2a2030", 0.0); R.add(this.hemi);
    this.sun = new THREE.DirectionalLight("#ffe2b8", 2.0);
    this.sun.castShadow = true; this.sun.shadow.mapSize.set(2048, 2048);
    const sc = this.sun.shadow.camera; sc.left = -4; sc.right = 4; sc.top = 4; sc.bottom = -4; sc.near = 1; sc.far = 30;
    this.sun.shadow.bias = -0.0004; this.sun.shadow.normalBias = 0.02;
    R.add(this.sun, this.sun.target);
    R.traverse((o) => { const mm = o as THREE.Mesh; if (mm.isMesh && !(mm.material as THREE.Material & { map?: unknown }).map) mm.receiveShadow = true; });
    for (const w of this.walls) w.mesh.castShadow = false;
  }

  private actor(i: number) { while (this.actors.length <= i) this.actors.push(new Actor(this.root)); return this.actors[i]; }
  private fx(i: number) { while (this.fxs.length <= i) this.fxs.push(new Fx(this.root)); return this.fxs[i]; }

  /** sun direction (towards the light) from camera-relative az/el degrees: az 0 = straight ahead of the camera (backlight) */
  private sunDir(cam: THREE.PerspectiveCamera, az: number, el: number) {
    cam.getWorldDirection(this.v); const fx = this.v.x, fz = this.v.z, n = Math.hypot(fx, fz) || 1;
    const a = THREE.MathUtils.degToRad(az), e = THREE.MathUtils.degToRad(el), ux = fx / n, uz = fz / n;
    const hx = ux * Math.cos(a) - uz * Math.sin(a), hz = uz * Math.cos(a) + ux * Math.sin(a);
    return new THREE.Vector3(hx * Math.cos(e), Math.sin(e), hz * Math.cos(e)).normalize();
  }

  update(cam: THREE.PerspectiveCamera, scene: THREE.Scene, st: RoomState, sun: [number, number], t: number) {
    // shell visibility: a wall/ceiling is drawn only while the camera is on its inner side
    for (const w of this.walls) w.mesh.visible = this.v.copy(cam.position).sub(w.p).dot(w.n) > -0.05;
    // look
    const k = THREE.MathUtils.clamp(st.rgb, 0, 1), A = LOOKS.leak, B = LOOKS.rgb;
    TONE.uLitCol.value.set(...lerp3(A.lit, B.lit, k)); TONE.uShadeCol.value.set(...lerp3(A.shade, B.shade, k)); TONE.uShadeLift.value.set(...lerp3(A.lift, B.lift, k));
    TONE.uLambert.value = 0.4; TONE.uSideK.value = 0.9; TONE.uTerm.value = 0.3; TONE.uBounce.value.set(0, 0, 0); TONE.uSat.value = A.sat + (B.sat - A.sat) * k;
    CHAR.uCharTint.value.set(...lerp3(A.charTint, B.charTint, k)); CHAR.uCharShade.value = A.charShade + (B.charShade - A.charShade) * k;
    CHAR.uGrad.value = 0.07; CHAR.uBodyGrad.value = 0.2; CHAR.uSideTint.value.set(...lerp3(A.sideTint, B.sideTint, k));
    this.sun.color.set(k < 0.5 ? A.sun : B.sun);
    scene.background = new THREE.Color(k < 0.5 ? A.bg : B.bg);
    scene.fog = new THREE.Fog("#14111c", 40, 90); untone("#14111c", scene.fog.color);
    // sun: camera-relative, frozen per shot
    const dir = this.sunDir(cam, sun[0], sun[1]);
    this.sun.position.copy(dir).multiplyScalar(12); this.sun.target.position.set(0, 0.6, 0); this.sun.target.updateMatrixWorld();
    // emissives
    const fl = st.flicker ?? 1, on = THREE.MathUtils.smoothstep(k, 0, 1);
    this.neon.forEach((m, i) => { const base = [3.0, 2.6, 1.8][i] ?? 2; m.color.set(i === 0 ? "#a65bff" : i === 1 ? "#ff4fa8" : "#ff9a4a").multiplyScalar(base * on * fl + (i === 2 ? 0.25 : 0)); });
    this.screens.forEach((m, i) => m.color.copy(this.screenCols[i]).multiplyScalar(0.06 + 0.94 * on * fl));
    this.windowGlow.color.set("#fff0cf").multiplyScalar(2.4);
    (this.shaft.material as THREE.MeshBasicMaterial).opacity = 0.9 * (1 - 0.7 * on);
    this.doorGlow.color.set("#ffe9b8").multiplyScalar(2.2);
    this.strip.color.set("#ff3030").multiplyScalar(st.powerOn ? 3.2 : 0.0);
    const sh = st.shake ?? 0;
    this.windowG.position.set(Math.sin(t * 61) * sh * 0.4, Math.sin(t * 47) * sh * 0.3, 0);
    this.ceiling.position.y = ROOM.h + Math.sin(t * 53) * sh * 0.25;
    this.glassMesh.visible = st.glass !== false;
    this.chairG.visible = cam.position.z > -1.15;
    this.micG.visible = cam.position.z > -1.5;

    // ---- cards ----
    const flushTargets: Actor[] = [], fused: Fx[] = [];
    let ai = 0;
    if (st.jason) {
      const j = st.jason, a = this.actor(ai++), sc = j.scale ?? 1;
      a.r = this.pool.req(`jason|${JSON.stringify(j.pose)}|${j.seed ?? 1}`, 300, 500, 0.5, drawJason(j.pose, j.seed ?? 1));
      a.mesh.visible = true; a.mesh.position.set(...j.at);
      a.mesh.rotation.set(0, j.yaw ?? Math.atan2(cam.position.x - j.at[0], cam.position.z - j.at[2]), j.roll ?? 0);
      a.mesh.scale.set(j.mirror ? -sc : sc, sc, sc);
      a.mesh.castShadow = false; flushTargets.push(a);
    }
    for (let i = ai; i < this.actors.length; i++) this.actors[i].mesh.visible = false;
    let fi = 0;
    for (const p of st.fx ?? []) {
      const e = this.fx(fi++);
      e.r = this.pool.req(p.key, p.cw, p.ch, 1, p.draw); e.use(!!p.soft); e.mesh.visible = true;
      e.mesh.position.set(...p.at);
      if (p.flat) e.mesh.rotation.set(-Math.PI / 2, 0, p.rot ?? 0); else { e.mesh.quaternion.copy(cam.quaternion); e.mesh.rotateZ(p.rot ?? 0); }
      e.mesh.scale.set(p.w, p.h, 1); fused.push(e);
    }
    for (let i = fi; i < this.fxs.length; i++) this.fxs[i].mesh.visible = false;
    this.pool.flush();
    for (const a of flushTargets) a.bind();
    for (const e of fused) e.bind();
  }
}
export { SU };
