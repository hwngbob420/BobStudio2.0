// Act I "The Suburban Crypt": 32 narration beats (chapters/01/beats.json, aligned to the locked Kokoro voice) become
// ~27 shots in the basement. Timing comes from the voice words; every visual reaction lands a few frames before its word.
import * as THREE from "three";
import beats from "../../../chapters/01/beats.json";
import { JPose, drawBubble, drawMark, drawPhone, drawPillow, drawNeckPillow, drawCard, drawDust } from "./jason";
import { RoomState, FxSpec, V3 } from "./room";
import { Pen } from "../film/toon";

export const FPS = 30;
export const AUDIO_SECONDS = 133.9;
export const TOTAL = Math.round((AUDIO_SECONDS + 1.2) * FPS);
const fr = (t: number) => Math.round(t * FPS);
const bt = (n: number) => beats.find((b) => b.n === n)!;
const sm = (x: number) => { const u = Math.max(0, Math.min(1, x)); return u * u * (3 - 2 * u); };

export type Cam = { pos: V3; look: V3; fov: number; roll: number };
export type Shot = {
  id: number; a: number; b: number; beats: number[];
  cam: (f: number) => Cam;
  jason?: (t: number, f: number, cam: Cam) => RoomState["jason"];
  fx?: (t: number, f: number, cam: Cam) => FxSpec[];
  sun?: [number, number];
  cInf: number; focus?: V3;
  glass?: boolean;
  shake?: (t: number) => number;
};

// ---------------- global events (seconds on the voice timeline) ----------------
const T_FLIP = 111.2, T_LIGHTS = 113.45;
export const rgbAt = (t: number) => (t < T_LIGHTS ? 0 : 1);
export const flickerAt = (t: number) => {
  if (t < T_LIGHTS) return 1;
  const u = t - T_LIGHTS;
  if (u > 1.1) return 1;
  return [1, 0.15, 1, 0.1, 0.9, 0.3, 1][Math.floor(u / 0.16) % 7];
};

// ---------------- camera helpers ----------------
const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
const V = (p: V3) => new THREE.Vector3(...p);
/** a slow push-in (creep) toward the look point, 0.2 %/frame by default; never a static hold */
const cam = (pos: V3, look: V3, fov = 44, a = 0, rate = 0.002, roll = 0) => (f: number): Cam => {
  const k = 1 - rate * Math.max(0, f - a), p = V(look).add(V(pos).sub(V(look)).multiplyScalar(k));
  return { pos: [p.x, p.y, p.z], look, fov, roll };
};
/** glide between two camera poses over the shot */
const glide = (p0: V3, l0: V3, p1: V3, l1: V3, a: number, b: number, fov = 44, roll = 0) => (f: number): Cam => {
  const u = sm((f - a) / Math.max(1, b - a));
  return { pos: [lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u), lerp(p0[2], p1[2], u)], look: [lerp(l0[0], l1[0], u), lerp(l0[1], l1[1], u), lerp(l0[2], l1[2], u)], fov, roll };
};

// ---------------- Jason helpers ----------------
const breath = (t: number, a = 1.2) => a * Math.sin((2 * Math.PI * t) / 3.4);
/** blink: 4 frames every ~2.6 s unless the eyes are meant to be shut */
const blinkAt = (t: number, seed = 0) => { const p = (t + seed) % 2.6; return p < 0.13; };
/** lying card: `center` = body centre; head toward screen-right (+1) or left (-1) from the camera `c` */
const lying = (c: Cam, headAt: V3, head: 1 | -1, scale = 1) => {
  const yaw = Math.atan2(c.pos[0] - headAt[0], c.pos[2] - headAt[2]); // the card faces the camera from the head
  const right = new THREE.Vector3(Math.cos(yaw), 0, -Math.sin(yaw));
  const roll = head > 0 ? -Math.PI / 2 : Math.PI / 2, up = right.clone().multiplyScalar(-Math.sin(roll)).add(new THREE.Vector3(0, Math.cos(roll), 0));
  const o = V(headAt).addScaledVector(up, -(0.61 + 0.84) * scale);
  return { at: [o.x, o.y, o.z] as V3, roll, yaw };
};
const BED: V3 = [-2.04, 0.68, -1.5]; // head position on the pillow
const SIT_BED: V3 = [-1.38, 0.17, -0.42];
const SIT_DESK: V3 = [1.25, 0.4, -1.0];

const phoneFx = (at: V3, w: number, tint = "#7c9bff", lines = 4, rot = 0): FxSpec => ({ key: `phone|${tint}|${lines}`, cw: 400, ch: 600, draw: drawPhone(tint, lines), at, w, h: w * 1.5, rot });

// ---------------- shots ----------------
const S: Omit<Shot, "a" | "b" | "id">[] = [
  // 1 wide, bed + window shaft + cans, from the right wall side
  { beats: [1], cam: glide([3.0, 1.75, 1.0], [-1.9, 0.35, -0.8], [2.8, 1.7, 0.8], [-1.9, 0.4, -0.85], 0, 84, 48),
    jason: (t, f, c) => { const l = lying(c, BED, 1); return { at: l.at, roll: l.roll, yaw: l.yaw, pose: { mode: "stand", blink: 1, expr: "neutral" } }; }, cInf: 0, sun: [130, 40] },
  // 2 close on the face, eyes crack open
  { beats: [2], cam: cam([-0.1, 1.15, 0.2], [-2.02, 0.62, -1.5], 32, 0, 0.0015),
    jason: (t, f, c) => { const l = lying(c, BED, 1); const open = sm((t - 3.6) / 1.2); return { at: l.at, roll: l.roll, yaw: l.yaw, pose: { mode: "stand", blink: 1 - open * 0.55, expr: open > 0.5 ? "pained" : "neutral" } }; }, cInf: 9, sun: [110, 30] },
  // 3 pillow over the head, window vibrates
  { beats: [3], cam: cam([1.4, 1.15, 0.3], [-2.0, 0.45, -1.0], 40, 0, 0.0015),
    jason: (t, f, c) => { const l = lying(c, BED, 1); return { at: l.at, roll: l.roll, yaw: l.yaw, pose: { mode: "stand", blink: 1, expr: "pained" } }; },
    fx: (t, f, c) => [{ key: "pillow", cw: 600, ch: 400, draw: drawPillow(), at: [-1.95, 0.85, -1.55], w: 0.8, h: 0.54, rot: -0.12 }],
    shake: (t) => 0.012 * (0.5 + 0.5 * Math.sin(t * 3.1)), cInf: 7, sun: [120, 40] },
  // 4 dry throat: empty glass on the floor, hand/throat via Jason partly in frame
  { beats: [4], cam: cam([0.0, 0.45, 0.1], [-1.6, 0.34, -1.2], 42, 0, 0.0015),
    jason: (t, f, c) => { const l = lying(c, BED, 1); return { at: l.at, roll: l.roll, yaw: l.yaw, pose: { mode: "stand", blink: 1, expr: "pained" } }; }, cInf: 8, focus: [-1.35, 0.1, -0.9], sun: [120, 35] },
  // 5 neck at 15 degrees on the huge ergonomic pillow
  { beats: [5], cam: cam([-0.1, 1.0, 0.15], [-2.05, 0.6, -1.55], 34, 0, 0.0015),
    jason: (t, f, c) => { const l = lying(c, BED, 1); return { at: l.at, roll: l.roll, yaw: l.yaw, pose: { mode: "stand", blink: 0, expr: "pained", headTilt: 15 } }; },
    fx: () => [{ key: "neckpillow", cw: 600, ch: 400, draw: drawNeckPillow(), at: [-2.15, 0.52, -1.9], w: 0.9, h: 0.6, rot: 0 }], cInf: 8, sun: [115, 32] },
  // 6 sits on the bed edge, feet above the cold carpet, thumb moving
  { beats: [6], cam: cam([1.2, 1.0, 2.0], [-1.4, 0.65, -0.4], 44, 0, 0.0015),
    jason: (t, f, c) => ({ at: SIT_BED, pose: { mode: "sit", expr: "neutral", blink: blinkAt(t), look: 0.4, tilt: breath(t) } }),
    fx: () => [phoneFx([-1.05, 0.52, -0.1], 0.14)], cInf: 5, sun: [120, 35] },
  // 7 insert: phone, thumb taps
  { beats: [7], cam: cam([-0.35, 0.75, 0.8], [-1.1, 0.5, -0.1], 28, 0, 0.002), fx: (t) => [phoneFx([-1.1, 0.5, -0.1], 0.17, "#7c9bff", 3 + (Math.floor(t * 3) % 3)), { key: "thumb", cw: 80, ch: 80, draw: (p: Pen) => p.ell(40, 40, 28, 28, "#ffe2c2", 6), at: [-1.07, 0.43, -0.08], w: 0.04, h: 0.04 }], cInf: 8 },
  // 8 reaction, slumped
  { beats: [8], cam: cam([0.5, 0.95, 1.8], [-1.4, 0.7, -0.4], 38, 0, 0.002),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "dazed", look: 0.2, tilt: 3 } }), cInf: 8 },
  // 9 insert: second app
  { beats: [9], cam: cam([-0.35, 0.75, 0.8], [-1.1, 0.5, -0.1], 28, 0, 0.002), fx: (t) => [phoneFx([-1.1, 0.5, -0.1], 0.17, "#5fd0ff", 5)], cInf: 8 },
  // 10 wide: lying back, phone on chest, staring at the ceiling
  { beats: [10], cam: glide([3.3, 1.7, 1.4], [-1.9, 0.5, -0.6], [3.1, 1.6, 1.1], [-1.9, 0.5, -0.6], 0, 190, 48),
    jason: (t, f, c) => { const l = lying(c, BED, 1); return { at: l.at, roll: l.roll, yaw: l.yaw, pose: { mode: "stand", blink: blinkAt(t, 1), expr: "neutral", look: 0.3 } }; },
    fx: (t, f, c) => [phoneFx([-1.95, 0.95, -0.9], 0.2, "#7c9bff", 2)], cInf: 0 },
  // 11 insert top-down: thumb on the phone again
  { beats: [11], cam: cam([-1.1, 1.3, 0.12], [-1.1, 0.4, -0.1], 30, 0, 0.002), fx: (t) => [{ ...phoneFx([-1.1, 0.4, -0.1], 0.3, "#3fe3a5", 4, 0), flat: true }], cInf: 10 },
  // 12 reaction: frozen, shoulders dropped
  { beats: [12], cam: cam([0.5, 0.95, 1.8], [-1.4, 0.7, -0.4], 36, 0, 0.0022),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "shock", look: 0.1, tilt: 2 } }), cInf: 8 },
  // 13 wide looking up at the ceiling; keys drop upstairs
  { beats: [13], cam: glide([0.9, 0.45, 1.9], [-1.1, 1.2, -0.4], [0.8, 0.45, 1.8], [-1.0, 1.5, -0.4], 0, 195, 58),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "nervous", look: -0.6, headTilt: -6 } }),
    shake: (t) => (t > 57.5 && t < 58.5 ? 0.02 * Math.sin(t * 90) * (1 - (t - 57.5)) : 0), cInf: 0 },
  // 14 close, listening, eyes up
  { beats: [14], cam: cam([-0.25, 1.15, 0.3], [-1.38, 1.0, -0.42], 30, 0, 0.002),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "nervous", look: -0.6, headTilt: -5 } }), cInf: 8 },
  // 15 frozen, one foot raised
  { beats: [15], cam: cam([0.6, 0.9, 1.7], [-1.4, 0.65, -0.4], 38, 0, 0.0025),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "shock", look: 0, lift: 0 } }), cInf: 8 },
  // 16+17 wide, waiting; dust from the footsteps, then the held breath
  { beats: [16, 17], cam: glide([2.4, 1.2, 2.0], [-1.5, 0.8, -0.5], [2.1, 1.2, 1.8], [-1.4, 1.0, -0.5], 0, 230, 52),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "nervous", look: -0.4, tilt: 0 } }),
    fx: (t) => (t > 69 && t < 73.6 ? [{ key: "dust", cw: 480, ch: 280, draw: drawDust(), at: [-0.2 + 0.5 * Math.sin(t), 2.2, 0.2], w: 1.0, h: 0.6, soft: true }] : []),
    shake: (t) => (t > 69 ? 0.004 * Math.abs(Math.sin(t * 2.3)) : 0), cInf: 0 },
  // 18-20 the conversation by heart: thought bubble with cousin Mark
  { beats: [18, 19, 20], cam: cam([0.6, 1.2, 2.0], [-1.1, 1.1, -0.3], 48, 0, 0.0016),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "stern", look: 0.5, tilt: breath(t, 1) } }),
    fx: (t) => { const u = sm((t - 74.8) / 0.5); return [{ key: "bubble" + (t > 80 ? "G" : "P"), cw: 800, ch: 900, draw: drawBubble(drawMark(t > 80 ? 1 : 0)), at: [-0.55, 1.95, -0.4], w: 1.3 * u, h: 1.5 * u }]; },
    cInf: 8 },
  // 21-22 pushes the thought away, sits up and waves dental off
  { beats: [21, 22], cam: cam([0.7, 1.15, 2.0], [-1.1, 1.0, -0.3], 46, 0, 0.0016),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "stern", look: 0.3, wave: t > 87.8 ? 1 : 0, tilt: breath(t, 2) } }),
    fx: (t) => { const u = 1 - sm((t - 85.2) / 0.7); return u > 0.02 ? [{ key: "bubbleG", cw: 800, ch: 900, draw: drawBubble(drawMark(1)), at: [-0.55, 1.95, -0.4], w: 1.3 * u, h: 1.5 * u }] : []; }, cInf: 7 },
  // 23 chest out
  { beats: [23], cam: cam([-0.25, 1.05, 0.5], [-1.38, 0.95, -0.42], 34, 0, 0.002),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "smile", tilt: -2 + breath(t, 1) } }), cInf: 8 },
  // 24 hand taps his own chest
  { beats: [24], cam: cam([-0.35, 0.95, 0.4], [-1.38, 0.8, -0.42], 32, 0, 0.002),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "smile", tilt: 1 + 2 * Math.sin(t * 9) } }), cInf: 9 },
  // 25 nods toward the dark desk monitors
  { beats: [25], cam: glide([-1.2, 1.25, 1.9], [0.3, 0.9, -1.0], [-1.0, 1.2, 1.6], [0.6, 0.9, -1.2], 0, 100, 50),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: "smile_closed", look: 0.8, headTilt: 4 } }), cInf: 6 },
  // 26 places the pouch under his top lip (close on the face)
  { beats: [26], cam: cam([-0.3, 1.12, 0.35], [-1.38, 1.02, -0.42], 28, 0, 0.002),
    jason: (t) => ({ at: SIT_BED, pose: { mode: "sit", expr: t > 104 ? "lick" : "neutral", blink: blinkAt(t) } }), cInf: 9 },
  // 27 insert: the power strip switch on the floor (red lamp lights at the click)
  { beats: [27], cam: cam([0.2, 0.4, -0.35], [0.74, 0.04, -1.1], 32, 0, 0.002), cInf: 8, focus: [0.9, 0.05, -1.1] },
  // 28 wide: the basement hums to life
  { beats: [28], cam: glide([-1.7, 1.4, 1.5], [1.1, 0.85, -1.3], [-1.3, 1.3, 1.1], [1.2, 0.9, -1.3], 0, 90, 52),
    jason: (t) => ({ at: SIT_DESK, pose: { mode: "sit", expr: "smile", headset: true, tilt: 1 } }), cInf: 0, sun: [150, 25] },
  // 29 seated at the desk among the equipment; three cards = the three credit cards
  { beats: [29], cam: glide([0.0, 1.3, 1.2], [1.25, 0.95, -1.2], [0.5, 1.2, 0.7], [1.3, 0.95, -1.2], 0, 270, 46),
    jason: (t) => ({ at: SIT_DESK, pose: { mode: "sit", expr: "smile", headset: true, tilt: breath(t, 1) } }),
    fx: (t) => ["#c8423a", "#2d6fb0", "#3a8a4a"].map((col, i) => ({ key: "cc" + i, cw: 420, ch: 280, draw: drawCard(col), at: [0.75 + i * 0.28, 0.79, -1.45 + 0.02 * i], w: 0.25, h: 0.17, flat: true, rot: -0.2 + i * 0.25 })), cInf: 0, sun: [150, 25] },
  // 30 boom arm
  { beats: [30], cam: cam([0.25, 1.35, -0.1], [1.05, 1.15, -1.5], 40, 0, 0.002),
    jason: (t) => ({ at: SIT_DESK, pose: { mode: "sit", expr: "neutral", headset: true } }), cInf: 8, sun: [150, 25] },
  // 31 straightens the hoodie
  { beats: [31], cam: cam([0.4, 1.2, 0.55], [1.25, 1.0, -1.0], 36, 0, 0.002),
    jason: (t) => ({ at: SIT_DESK, pose: { mode: "sit", expr: "neutral", headset: true, tilt: 3 * Math.sin(t * 5) } }), cInf: 8, sun: [150, 25] },
  // 32 puts on the face: forced smile at the monitor
  { beats: [32], cam: cam([1.25, 1.12, -1.76], [1.25, 1.0, -1.0], 46, 0, 0.0025),
    jason: (t) => ({ at: SIT_DESK, pose: { mode: "sit", expr: sm((t - 132.0) / 0.4) > 0.5 ? "grin" : "neutral", headset: true } }), cInf: 9, sun: [170, 30] },
];

export const SHOTS: Shot[] = S.map((s, i) => {
  const first = bt(s.beats[0]) as { start: number | null };
  const start = i === 0 ? 0 : fr((first.start ?? 0) - 0.1) - 0;
  const next = S[i + 1] ? fr(((bt(S[i + 1].beats[0]) as { start: number | null }).start ?? 0) - 0.1) : TOTAL;
  return { ...s, id: i + 1, a: start, b: next, cam: (f: number) => s.cam(f - start) };
});

export const shotAt = (f: number) => SHOTS.find((s) => f >= s.a && f < s.b) ?? SHOTS[SHOTS.length - 1];

/** assemble the RoomState for a frame */
export const stateAt = (s: Shot, f: number, c: Cam): RoomState => {
  const t = f / FPS;
  return {
    rgb: rgbAt(t), flicker: flickerAt(t), powerOn: t >= T_FLIP, shake: s.shake?.(t) ?? 0,
    jason: s.jason?.(t, f, c) ?? null, fx: s.fx?.(t, f, c) ?? [], glass: s.glass,
  };
};
