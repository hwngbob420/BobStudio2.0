#!/usr/bin/env python3
"""Act I sound: synthesized ambience + SFX on the event times of the locked narration, mixed under the Kokoro voice.
Standard mix (skill rule): voice unchanged, SFX -6 dB relative to the voice, a final linear gain to reach delivery loudness.
usage: python make_sound_act1.py  -> out/act1/audio/{voice48,amb,sfx,mix}.wav + cues.md"""
import numpy as np, wave, os, subprocess, json
from scipy.signal import butter, sosfilt, resample_poly

SR = 48000
ROOT = "C:/Claude/cartoon3d-longform-lab"
OUT = f"{ROOT}/out/act1/audio"
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)

def load(path):
    w = wave.open(path); n = w.getnframes(); x = np.frombuffer(w.readframes(n), dtype="<i2").astype(np.float32) / 32768
    return x, w.getframerate()
def save(path, x):
    x = np.clip(x, -1, 1); w = wave.open(path, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype("<i2").tobytes()); w.close()
voice, vsr = load(f"{ROOT}/chapters/01/voice.wav")
voice = resample_poly(voice, SR // 1000 * 1, vsr // 1000 * 1)  # 24 kHz -> 48 kHz (x2)
DUR = len(voice) / SR
N = int((DUR + 1.5) * SR)
voice = np.pad(voice, (0, N - len(voice)))
T = np.arange(N) / SR

def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype="band", fs=SR, output="sos"), x)
def lp(x, f, order=2):
    return sosfilt(butter(order, f, btype="low", fs=SR, output="sos"), x)
def hp(x, f, order=2):
    return sosfilt(butter(order, f, btype="high", fs=SR, output="sos"), x)
def noise(n): return rng.standard_normal(n).astype(np.float32)
def env(n, a, d, curve=3.0):
    t = np.arange(n) / SR; e = np.minimum(t / max(a, 1e-4), 1) * np.exp(-t * curve / max(d, 1e-3)); return e.astype(np.float32)
def put(buf, t0, x, gain=1.0):
    i = int(t0 * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(x)); buf[i:j] += x[: j - i] * gain
def smooth(t, a, b, x0, x1):
    u = np.clip((t - a) / (b - a), 0, 1); u = u * u * (3 - 2 * u); return x0 + (x1 - x0) * u

# ---------------- sound atoms ----------------
def tick(f=1500, d=0.05, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * env(n, 0.001, d) * 0.6 + bp(noise(n), 1500, 6000) * env(n, 0.0005, d * 0.5) * 0.4) * g
def thud(f=70, d=0.22, g=1.0, lpf=300):
    n = int(d * SR); t = np.arange(n) / SR
    return lp(np.sin(2 * np.pi * (f + 40 * np.exp(-t * 30)) * t) * env(n, 0.002, d) + 0.25 * noise(n) * env(n, 0.001, d * 0.4), lpf) * g
def clink(f=1900, d=0.45, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * m * t) * a for m, a in [(1, 1), (2.76, 0.6), (5.4, 0.35)]) * env(n, 0.0008, d, 5)
    return x.astype(np.float32) * 0.5 * g
def click(g=1.0):
    n = int(0.03 * SR); x = hp(noise(n), 800) * env(n, 0.0004, 0.012)
    return (x * 1.0 + 0.5 * np.concatenate([np.zeros(int(0.012 * SR)), (hp(noise(n), 1200) * env(n, 0.0004, 0.01))])[:n]) * g
def buzz(d=0.35, f=100, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * f * t)) * 0.4 + np.sin(2 * np.pi * f * 2 * t) * 0.3
    return (x * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 14 * t)))) * env(n, 0.002, d, 2.0) * g
def swish(d=0.5, lo=300, hi=2500, g=1.0):
    n = int(d * SR); e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return bp(noise(n), lo, hi) * e * g
def creak(d=0.8, f=420, g=1.0):
    n = int(d * SR); t = np.arange(n) / SR
    fm = f * (1 + 0.15 * np.sin(2 * np.pi * 7 * t) + 0.25 * t / d)
    ph = 2 * np.pi * np.cumsum(fm) / SR
    return (np.sign(np.sin(ph)) * 0.25 + np.sin(ph) * 0.2) * np.sin(np.linspace(0, np.pi, n)) ** 1.5 * g

amb = np.zeros(N, np.float32); sfx = np.zeros(N, np.float32); cues = []
def S(t, label, x, g=1.0):
    put(sfx, t, x.astype(np.float32), g); cues.append((t, label))

# ---------------- ambience ----------------
room = lp(noise(N), 450) * 0.045                                  # basement room tone
fridge = np.sin(2 * np.pi * 50 * T) * 0.02 + np.sin(2 * np.pi * 100 * T) * 0.012  # upstairs fridge, always
mower = bp(noise(N), 120, 700) * (0.55 + 0.45 * np.sin(2 * np.pi * 23 * T + 3 * np.sin(2 * np.pi * 0.4 * T)))
mower *= smooth(T, 1.0, 3.2, 0, 1) * (1 - smooth(T, 11, 15.5, 0, 1)) * 0.11                  # distant lawnmower, beats 1-4
street = bp(noise(N), 200, 2500) * 0.012 * (1 - smooth(T, 30, 60, 0, 0.7))                       # afternoon outside through the window
on = smooth(T, 113.4, 114.6, 0, 1)
hum = (np.sin(2 * np.pi * 60 * T) * 0.5 + np.sin(2 * np.pi * 120 * T) * 0.25 + np.sin(2 * np.pi * 180 * T) * 0.08) * on * 0.09  # PC tower 60 Hz hum
fans = bp(noise(N), 300, 1800) * on * 0.035 * (0.9 + 0.1 * np.sin(2 * np.pi * 0.7 * T))
swell = lp(np.sin(2 * np.pi * (110 + 12 * smooth(T, 113.4, 116, 0, 1)) * T), 400) * smooth(T, 113.3, 115.4, 0, 1) * (1 - smooth(T, 115.5, 119, 0, 0.55)) * 0.07
amb = room + fridge + mower + street + hum + fans + swell

# ---------------- events (times in seconds on the voice timeline; beat-aligned, 0-3 frames before the word) ----------------
S(1.2, "lawnmower starts (ambience)", np.zeros(10))
S(7.0, "pillow over head: swish", swish(0.5, 200, 1800, 0.5), 1.0)
S(7.2, "window vibrates under the mower: rattle", bp(noise(int(2.0 * SR)), 900, 2600) * np.abs(np.sin(2 * np.pi * 31 * np.arange(int(2.0 * SR)) / SR)) * env(int(2.0 * SR), 0.05, 1.8, 2), 0.18)
S(16.4, "dry swallow", lp(noise(int(0.25 * SR)), 900) * env(int(0.25 * SR), 0.01, 0.12) * np.linspace(1, 0.2, int(0.25 * SR)), 0.9)
S(16.65, "dry swallow: click", tick(900, 0.04), 0.5)
S(22.2, "neck: pillow crunch", swish(0.35, 150, 900, 0.5), 0.8)
S(27.4, "feet to the carpet: sheet rustle", swish(0.6, 300, 3000, 0.6), 0.8)
for t in (34.2, 39.1, 48.3): S(t, "phone tap", tick(1700, 0.05), 0.9)
for t in (36.6, 42.1, 43.5): S(t, "phone buzz", buzz(0.22, 120, 0.5), 0.5)
S(54.0, "balance: low sting", thud(55, 0.9, 0.7, 250), 0.9)
S(57.55, "keys into the ceramic bowl (upstairs)", lp(clink(2300, 0.5, 1.0), 4200), 0.7)
S(57.7, "keys: second clink", lp(clink(1700, 0.35, 0.7), 4200), 0.5)
S(62.6, "front door closes upstairs", thud(48, 0.55, 1.0, 180), 1.0)
for k, t in enumerate(np.arange(69.3, 73.3, 0.62)):
    S(float(t), "heavy footsteps cross the kitchen (muffled)", thud(62 + 6 * (k % 2), 0.28, 1.0, 220), 0.95)
S(71.2, "floor creak", lp(creak(1.0, 380, 0.6), 1500), 0.7)
S(98.3, "chest tap", thud(95, 0.18, 1.0, 400), 0.9)
S(98.55, "chest tap 2", thud(100, 0.16, 1.0, 400), 0.7)
S(104.1, "zyn pouch pop", tick(700, 0.05), 0.8)
S(104.28, "zyn pouch: wet tss", hp(noise(int(0.12 * SR)), 3000) * env(int(0.12 * SR), 0.005, 0.06), 0.25)
S(110.0, "swallow", lp(noise(int(0.22 * SR)), 800) * env(int(0.22 * SR), 0.01, 0.1), 0.7)
S(111.2, "power strip switch click", click(1.0), 1.1)
S(111.26, "power strip relay clack", tick(2200, 0.03), 0.7)
# lights stutter on (flicker steps from act1.ts: 0.16 s each from 113.45)
for k, tt in enumerate([113.45, 113.61, 113.77, 113.93, 114.09, 114.25]):
    S(tt, "light flicker pop", np.pad(tick(300, 0.02, 0.6), (0, int(0.12 * SR) - int(0.02 * SR))) + buzz(0.12, 100 + 20 * k, 0.8), 0.7)
S(113.4, "electrical power-up zzzt", hp(noise(int(0.5 * SR)), 2000) * env(int(0.5 * SR), 0.003, 0.25, 4) * 0.6, 0.6)
S(126.8, "boom arm creak", creak(0.55, 520, 0.8), 0.9)
S(126.7, "boom arm: stiff click", click(0.5), 0.5)
S(129.3, "hoodie fabric rustle", swish(0.7, 400, 4000, 0.6), 0.8)
S(129.9, "hoodie rustle 2", swish(0.4, 600, 4500, 0.4), 0.5)
S(132.0, "settle into the chair", np.pad(thud(80, 0.2, 0.7, 350), (0, int(0.35 * SR) - int(0.2 * SR))) + swish(0.35, 300, 2000, 0.4), 0.6)

# ---------------- mix (voice unchanged; SFX -6 dB re voice peaks; ambience ~-14 dB re speech RMS) ----------------
vpk = float(np.max(np.abs(voice))); act = voice[np.abs(voice) > 0.01]; vrms = float(np.sqrt(np.mean(act ** 2)))
sfx_n = sfx * (vpk * 10 ** (-6 / 20) / max(float(np.max(np.abs(sfx))), 1e-6))          # loudest effect = voice peak - 6 dB
bed = amb * (vrms * 10 ** (-14 / 20) / max(float(np.sqrt(np.mean(amb[: int(100 * SR)] ** 2))), 1e-6))
env_v = np.convolve(np.abs(voice), np.ones(int(0.12 * SR)) / int(0.12 * SR), "same"); duck = 1 - 0.25 * np.clip(env_v / 0.06, 0, 1)
mix = voice + bed * duck + sfx_n * (1 - 0.15 * np.clip(env_v / 0.06, 0, 1))
sfx = sfx_n; sfx_g = 1.0
# fades
mix *= np.minimum(T / 0.08, 1) * np.minimum((N / SR - T) / 0.6, 1)
for name, x in (("voice48", voice), ("amb", bed), ("sfx", sfx), ("mix_raw", mix)): save(f"{OUT}/{name}.wav", x)
# delivery gain: one linear gain on the whole mix (voice level relative to SFX unchanged) to about -16 LUFS, peak <= -1 dBFS
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{OUT}/mix_raw.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = float([l for l in r.splitlines() if "I:" in l][-1].split("I:")[1].split("LUFS")[0])
gain = 10 ** ((-16 - lufs) / 20); peak = np.max(np.abs(mix)) * gain
if peak > 0.89: gain *= 0.89 / peak
save(f"{OUT}/mix.wav", mix * gain)
open(f"{OUT}/cues.md", "w", encoding="utf-8").write("# Act I sound cues\n\n" + "\n".join(f"- {t:7.2f}s  {l}" for t, l in sorted(cues)) + f"\n\nraw {lufs:.1f} LUFS, delivery gain {20*np.log10(gain):+.1f} dB\n")
print("done", f"raw {lufs:.1f} LUFS gain {20*np.log10(gain):+.1f} dB", "dur", N / SR)
