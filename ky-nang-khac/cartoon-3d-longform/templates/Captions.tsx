// Burned-in captions as a plain 2D Remotion layer ABOVE the three.js canvas (never inside the 3D scene or the
// post chain, so ink / lens blur / bloom / grade cannot touch it). One visible line at a time, never wrapped,
// type is never squeezed: cues that are too wide are split in make_captions.py, not shrunk here.
//
// Usage inside the chapter composition, after <ThreeCanvas ... />:
//   import cues from "./captions/ch01_cues.json";
//   <Captions cues={cues.cues} />
import React from "react";
import { AbsoluteFill, useCurrentFrame, interpolate } from "remotion";
import { CAPTION, FRAME } from "./frame";

export type Cue = { text: string; startFrame: number; endFrame: number };

export const Captions: React.FC<{ cues: Cue[]; fade?: number }> = ({ cues, fade = 3 }) => {
  const f = useCurrentFrame();
  const cue = cues.find((c) => f >= c.startFrame && f < c.endFrame);
  if (!cue) return null;
  if (cue.text.length > CAPTION.maxChars + 4) console.warn(`caption too wide for one line: "${cue.text}"`);
  const a = Math.min(
    interpolate(f, [cue.startFrame, cue.startFrame + fade], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
    interpolate(f, [cue.endFrame - fade, cue.endFrame], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
  );
  const s = CAPTION.fontSize;
  return (
    <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", pointerEvents: "none" }}>
      <div
        style={{
          marginBottom: CAPTION.bottomMargin,
          maxWidth: FRAME.w - 2 * CAPTION.sideMargin,
          whiteSpace: "nowrap", // one line, always
          fontFamily: "'Baloo 2', 'Nunito', 'Segoe UI', system-ui, sans-serif",
          fontWeight: 800,
          fontSize: s,
          lineHeight: 1.1,
          letterSpacing: 0.2,
          color: "#fffdf4",
          opacity: a,
          // dark plum outline (same family as the character ink #241726) + soft drop, readable on day and golden sky
          WebkitTextStroke: `${Math.round(s * 0.11)}px #241726`,
          paintOrder: "stroke fill",
          textShadow: `0 ${Math.round(s * 0.06)}px ${Math.round(s * 0.18)}px rgba(20,10,25,0.45)`,
        }}
      >
        {cue.text}
      </div>
    </AbsoluteFill>
  );
};
