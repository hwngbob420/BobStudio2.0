import React from "react";
import { AbsoluteFill, Composition } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "./videos/film/Bridge";
import { Captions } from "./videos/film/Captions";
import { FRAME, FPS } from "./videos/film/frame";
import testCues from "./videos/film/captions/test_cues.json";

// port-gate composition: the film plus the 2D caption layer on top (never inside the 3D post chain)
const Captioned: React.FC = () => (
  <AbsoluteFill>
    <BridgeShort />
    <Captions cues={testCues.cues} />
  </AbsoluteFill>
);

export const Root: React.FC = () => (
  <>
    <Composition id="BridgeShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={FPS} width={FRAME.w} height={FRAME.h} />
    <Composition id="BridgeCaptioned" component={Captioned} durationInFrames={BRIDGE_FRAMES} fps={FPS} width={FRAME.w} height={FRAME.h} />
  </>
);
