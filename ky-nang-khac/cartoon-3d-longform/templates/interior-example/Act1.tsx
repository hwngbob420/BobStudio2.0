// Act I composition: the basement room posed per frame by act1.ts, the shared look pipeline (ink -> lens blur -> bloom ->
// neutral tone map, MSAA 4), the 2D caption layer and the locked narration track.
import React, { useMemo } from "react";
import * as THREE from "three";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame, getInputProps } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import { EffectComposer } from "@react-three/postprocessing";
import { BlendFunction, BloomEffect, ToneMappingEffect, ToneMappingMode } from "postprocessing";
import { Room } from "./room";
import { InkPass, noInkFallback } from "../film/ink";
import { LensBlur } from "../film/lensblur";
import { GradeEffect, GRADES } from "../film/grade";
import { REF_H, FRAME } from "../film/frame";
import { Captions } from "../film/Captions";
import { shotAt, stateAt, TOTAL } from "./shots1";
import cues from "./captions/act1_cues.json";

export const ACT1_FRAMES = TOTAL;

const makeBloom = () => {
  const b = new BloomEffect({ blendFunction: BlendFunction.ADD, intensity: 0.55, luminanceThreshold: 1.0, luminanceSmoothing: 0.2, mipmapBlur: true, levels: 6, radius: 0.65 });
  const mip = b.mipmapBlurPass, setSize = mip.setSize.bind(mip);
  mip.setSize = (w: number, h: number) => setSize(Math.round((REF_H * w) / Math.max(h, 1)), REF_H);
  return b;
};
const fwd = new THREE.Vector3(), fpt = new THREE.Vector3();

const Inner: React.FC = () => {
  const f = useCurrentFrame();
  const { camera, scene } = useThree();
  const room = useMemo(() => new Room(), []);
  const fx = useMemo(() => ({
    ink: new InkPass(scene, camera as THREE.PerspectiveCamera),
    lens: new LensBlur({ maxCoC: 24, nearScale: 1.2 }),
    bloom: makeBloom(),
    tone: new ToneMappingEffect({ mode: ToneMappingMode.NEUTRAL }),
    grade: new GradeEffect(GRADES.day, 0),
  }), [camera, scene]);
  const post = useMemo(() => (
    <EffectComposer multisampling={4}>
      <primitive object={fx.ink} dispose={null} />
      <primitive object={fx.lens.pre} dispose={null} />
      <primitive object={fx.lens.main} dispose={null} />
      <primitive object={fx.bloom} dispose={null} />
      <primitive object={fx.tone} dispose={null} />
    </EffectComposer>
  ), [fx]);
  const cam = camera as THREE.PerspectiveCamera;
  const s = shotAt(f), c = s.cam(f);
  cam.position.set(...c.pos); cam.up.set(0, 1, 0); cam.lookAt(...c.look); cam.rotateZ(c.roll);
  cam.fov = c.fov; cam.near = 0.05; cam.far = 60; cam.updateProjectionMatrix(); cam.updateMatrixWorld();
  const stt = stateAt(s, f, c);
  room.update(cam, scene, stt, s.sun ?? [120, 35], f / 30);
  noInkFallback(room.root);
  cam.getWorldDirection(fwd);
  fpt.set(...(s.focus ?? c.look));
  fx.lens.focus = Math.max(0.2, fpt.sub(cam.position).dot(fwd));
  fx.lens.cInf = s.cInf;
  return (<><primitive object={room.root} dispose={null} />{post}</>);
};

const dpr = () => (getInputProps() as { post?: { dpr?: number } }).post?.dpr;
export const Act1Film: React.FC = () => (
  <AbsoluteFill style={{ background: "#0d0a1a" }}>
    <ThreeCanvas width={FRAME.w} height={FRAME.h} {...(dpr() ? { dpr: dpr() } : {})} shadows
      gl={{ antialias: false, stencil: false, powerPreference: "high-performance", toneMappingExposure: 1.0 }} camera={{ fov: 44, near: 0.05, far: 60 }}>
      <Inner />
    </ThreeCanvas>
    <Captions cues={cues.cues} />
    <Audio src={staticFile("ch01/voice.wav")} />
  </AbsoluteFill>
);
