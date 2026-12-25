// Jason (the streamer) and the small cast of drawings for Act I: reuses toon.ts (bean head, stick limbs, plum ink).
// Everything on screen is abstract: no readable UI, no brand marks.
import { Pen, bodyFront, Outfit, Expr, INK, SKIN, mix, headBlob } from "../film/toon";

export const JASON: Outfit = { jacket: "#566078", pants: "#9a9ca6", boots: "#e4dfd4", hat: "hair", hair: "#3a281e", skin: SKIN };
export const MARK: Outfit = { jacket: "#2f6b9a", pants: "#2b3140", boots: "#3a2a20", hat: "hair", hair: "#6a4a2a" };

export type JPose = {
  mode?: "stand" | "sit" | "stroll"; expr?: Expr; blink?: boolean | number; look?: number; headTilt?: number; tilt?: number;
  lift?: number; headset?: boolean; wave?: number; light?: number;
};

/** headset on top of bodyFront: head centre recomputed with the same numbers bodyFront uses (adult build) */
const dims = (mode: string) => {
  const H = headBlob(1, 118, 0), HH = 2 * H.b, sole = 975, torsoBot = mode === "sit" ? sole - 0.2 * HH : sole - 1.4 * HH, chin = torsoBot - 1.1 * HH;
  return { H, HH, torsoBot, chin, hc: chin - H.b, a: H.a, u: (2 * H.a) / 100 };
};
const headset = (p: Pen, mode: string, headTilt = 0) => {
  const { hc, a } = dims(mode), tall = 0;
  p.g.save();
  p.g.translate(300, hc); p.g.rotate((headTilt * Math.PI) / 180); p.g.translate(-300, -hc);
  p.arc(300, hc - 6, a * 1.04, a * 1.06, 195, 345, 14, "#1d1b26");
  p.arc(300, hc - 6, a * 1.04, a * 1.06, 200, 340, 7, "#8b5cf6");
  for (const s of [-1, 1]) { p.ell(300 + s * a * 1.04, hc + 6, 20, 30, "#1d1b26", 5); p.ell(300 + s * a * 1.04, hc + 6, 9, 16, "#8b5cf6", 0); }
  p.g.restore();
  void tall;
};

/** hoodie: paint over the soldier buttons with a centre seam, drawstrings and a kangaroo pocket */
const hoodie = (p: Pen, mode: string) => {
  const { HH, torsoBot, chin, u } = dims(mode), g = JASON.jacket;
  p.poly([[300 - 9 * u, chin + 0.04 * HH], [300 + 9 * u, chin + 0.04 * HH], [300 + 9 * u, torsoBot - 0.02 * HH], [300 - 9 * u, torsoBot - 0.02 * HH]], mix(g, "#ffffff", 0.06), 0);
  p.stroke([[300 - 12 * u, chin + 0.02 * HH], [300 - 14 * u, chin + 0.3 * HH]], 2.4 * u, "#e9e4d8");
  p.stroke([[300 + 12 * u, chin + 0.02 * HH], [300 + 14 * u, chin + 0.3 * HH]], 2.4 * u, "#e9e4d8");
  p.poly([[300 - 38 * u, torsoBot - 0.42 * HH], [300 + 38 * u, torsoBot - 0.42 * HH], [300 + 44 * u, torsoBot - 0.1 * HH], [300 - 44 * u, torsoBot - 0.1 * HH]], mix(g, INK, 0.18), 3.5 * u);
};

export const drawJason = (j: JPose, seed = 1) => (p: Pen) => {
  bodyFront(p, JASON, {
    mode: j.mode === "stand" ? "stand" : j.mode ?? "stand", expr: j.expr ?? "neutral", blink: j.blink ?? false, look: j.look ?? 0,
    headTilt: j.headTilt ?? 0, tilt: j.tilt ?? 0, lift: j.lift ?? 60, wave: j.wave, light: j.light, seed,
  } as never);
  hoodie(p, j.mode ?? "stand");
  if (j.headset) headset(p, j.mode ?? "stand", j.headTilt ?? 0);
};

/** cousin Mark in the thought bubble: certificate in hand, grin */
export const drawMark = (grin: number) => (p: Pen) => {
  bodyFront(p, MARK, { mode: "stand", expr: grin > 0.5 ? "grin" : "smile", seed: 5 } as never);
  // certificate scroll held at the chest
  p.poly([[330, 560], [440, 540], [452, 640], [342, 660]], "#fff6dc", 5);
  p.stroke([[352, 580], [430, 568]], 5, mix("#a33", INK, 0.2)); p.stroke([[356, 604], [434, 592]], 5, "#7a6f55");
  p.ell(395, 640, 14, 14, "#c9a43a", 4);
};

/** soft cloud thought bubble (outline only; contents are drawn by the caller) */
export const drawBubble = (inner: (p: Pen) => void) => (p: Pen) => {
  const g = p.g;
  g.save();
  const lobes: [number, number, number][] = [[250, 250, 150], [420, 230, 170], [600, 260, 150], [680, 400, 130], [560, 520, 160], [380, 540, 150], [220, 470, 140], [160, 360, 120]];
  for (const [x, y, r] of lobes) p.ell(x, y, r, r * 0.86, "#fffdf6", 7);
  for (const [x, y, r] of lobes) p.ell(x, y, r - 5, r * 0.86 - 5, "#fffdf6", 0);
  p.ell(430, 400, 360, 220, "#fffdf6", 0);
  p.ell(150, 700, 44, 36, "#fffdf6", 6); p.ell(90, 790, 26, 22, "#fffdf6", 5);
  g.translate(210, 190); g.scale(0.46, 0.46);
  inner(p);
  g.restore();
};

/** abstract phone: rounded slab with a glowing screen (no readable UI) */
export const drawPhone = (tint: string, lines: number) => (p: Pen) => {
  p.poly([[110, 40], [290, 40], [300, 70], [300, 530], [290, 560], [110, 560], [100, 530], [100, 70]], "#2a2833", 7);
  p.poly([[124, 78], [276, 78], [276, 520], [124, 520]], tint, 0);
  for (let i = 0; i < lines; i++) p.poly([[140, 110 + i * 58], [140 + 90 + ((i * 37) % 40), 110 + i * 58], [140 + 90 + ((i * 37) % 40), 130 + i * 58], [140, 130 + i * 58]], "rgba(255,255,255,.55)", 0);
  p.ell(200, 540, 10, 10, "#15131c", 0);
};

/** pillow over the head: soft white slab with a crease */
export const drawPillow = () => (p: Pen) => {
  p.poly([[40, 140], [250, 90], [520, 110], [560, 300], [330, 360], [80, 330]], "#f1efe8", 7);
  p.stroke([[120, 220], [300, 190], [470, 220]], 6, "#cfc8bb");
};

/** big ergonomic neck pillow (bulky, contoured) */
export const drawNeckPillow = () => (p: Pen) => {
  p.poly([[30, 220], [150, 120], [330, 100], [470, 130], [580, 230], [560, 330], [330, 310], [90, 340]], "#8fb7d9", 7);
  p.stroke([[110, 230], [330, 180], [520, 235]], 6, "#6c94b8");
  p.ell(330, 215, 70, 34, "#a9cbe8", 0);
};

/** a credit card, abstract (stripe + chip only) */
export const drawCard = (col: string) => (p: Pen) => {
  p.poly([[40, 40], [380, 40], [400, 60], [400, 240], [380, 260], [40, 260], [20, 240], [20, 60]], col, 7);
  p.poly([[20, 90], [400, 90], [400, 125], [20, 125]], "#1c1a24", 0);
  p.poly([[60, 170], [110, 170], [110, 210], [60, 210]], "#e6c76a", 4);
};

/** dust puff under a ceiling when footsteps cross it */
export const drawDust = () => (p: Pen) => {
  for (const [x, y, r] of [[120, 160, 70], [240, 130, 90], [360, 160, 75], [200, 210, 60], [320, 215, 55]] as [number, number, number][])
    p.ell(x, y, r, r * 0.7, "rgba(230,222,205,0.55)", 0);
};
