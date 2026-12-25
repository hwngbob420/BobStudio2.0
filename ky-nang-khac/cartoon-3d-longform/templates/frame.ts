// One source of truth for the frame. Import this instead of writing 1080 / 1920 / 9/16 anywhere.
// Landscape: compose at 1920x1080, final export 2560x1440 with `--scale 1.3333`.
// Everything that used to scale with (height / 1920) in the vertical template scales with PX instead.
export const FPS = 30;
export const FRAME = { w: 1920, h: 1080 } as const;
/** Reference height for every pixel-sized look parameter (ink, blur, rim, bloom, grain): they are specified in px
 *  of a 1920x1080 frame and scaled by renderHeight / REF_H. (The vertical template used 1920.) */
export const REF_H = FRAME.h;
export const ASPECT = FRAME.w / FRAME.h; // 16/9

/** Output pixels per composed pixel. Multiply every pixel-sized post parameter (ink width, blur radius,
 *  rim width, bloom mip) by `pxScale(renderHeight)`. Replaces `height / 1920` in ink.ts, cast.ts, lensblur.ts. */
export const pxScale = (renderHeight: number) => renderHeight / REF_H;

/** half-extent ratio of the view frustum: tx = ty * ASPECT (replaces 9/16 in world.ts sight-line culling) */
export const frustumX = (fovDeg: number) => Math.tan((fovDeg * Math.PI) / 360) * ASPECT;

/** Caption band, in composed pixels. Keep faces and key props out of it (see references/landscape-16x9.md). */
export const CAPTION = {
  bottomMargin: Math.round(FRAME.h * 0.07), // 76 px from the bottom edge to the text baseline box
  bandHeight: Math.round(FRAME.h * 0.16),   // 173 px: the region shots must leave clear
  fontSize: Math.round(FRAME.h * 0.052),    // 56 px
  maxChars: 46,                             // one line at this size across the 1920 width with side margins
  sideMargin: Math.round(FRAME.w * 0.08),   // 154 px
} as const;
