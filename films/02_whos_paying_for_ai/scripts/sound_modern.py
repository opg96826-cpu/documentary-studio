#!/usr/bin/env python3
"""Modern dark editorial documentary score + UI SFX generator.
Sleek pulsing sub-bass, atmospheric analog pad, crisp minimal arpeggio (D minor / 88 BPM),
soft risers/whooshes on shot transitions, subtle clicks on data reveals.
Ducked under voiceover, loudness-normalized to -14 LUFS / -1.5 dB TP.
Usage: python3 scripts/sound_modern.py modern_shots.json --audio-only mixed_modern.m4a
"""
import json, os, shutil, subprocess, sys
import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

def ffmpeg_bin():
    f = shutil.which("ffmpeg")
    if f: return f
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()

CFGP = sys.argv[1]
PROJ = os.path.dirname(os.path.abspath(CFGP))
cfg = json.load(open(CFGP))
shots = cfg["shots"]
for i, s in enumerate(shots):
    s["end"] = shots[i + 1]["start"] if i + 1 < len(shots) else cfg["duration"]

SR = 44100
DUR = float(cfg["duration"])
N = int(SR * DUR)
T = np.arange(N, dtype=np.float32) / SR
rng = np.random.default_rng(7)
FF = ffmpeg_bin()

def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR/2 - 100), "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, max(20, f), "high", fs=SR, output="sos"), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [max(20, lo), min(hi, SR/2 - 100)], "band", fs=SR, output="sos"), x)
def hz(m): return 440.0 * (2.0 ** ((m - 69) / 12.0))
def at(sig, t0, out):
    i = int(max(0, t0) * SR)
    n = min(len(sig), N - i)
    if n > 0:
        out[i:i + n] += sig[:n].astype(np.float32)

# ---------------- modern synth score ----------------
music = np.zeros(N, np.float32)
BPM = 88.0
BEAT = 60.0 / BPM
# Dark tech progression: Dm - Bb - C - Am (shifts to F - Dm - Gm - A in tension section)
PROG = [
    [38, 50, 57, 62, 65],  # Dm
    [34, 46, 53, 58, 62],  # Bb
    [36, 48, 55, 60, 64],  # C
    [33, 45, 52, 57, 60],  # Am
]
TENSE_FROM = float(cfg.get("music", {}).get("tense_from", DUR * 0.45))

def pad_chord(notes, dur_s, gain=0.12):
    n = int(dur_s * SR)
    t = np.arange(n, dtype=np.float32) / SR
    sig = np.zeros(n, np.float32)
    for m in notes:
        f = hz(m)
        # slight detuned analog saw/sine blend
        sig += (np.sin(2 * np.pi * f * t) * 0.55 +
                np.sin(2 * np.pi * f * 1.003 * t + 0.4) * 0.25 +
                np.sin(2 * np.pi * f * 0.997 * t + 1.1) * 0.20)
    sig /= len(notes)
    # smooth attack/release
    a = min(n, int(0.8 * SR)); r = min(n, int(1.0 * SR))
    env = np.ones(n, np.float32)
    env[:a] = np.linspace(0, 1, a)
    env[n - r:] *= np.linspace(1, 0, r)
    return lp(sig * env, 900).astype(np.float32) * gain

def synth_pluck(f, dur_s=0.42, vel=0.14):
    n = int(dur_s * SR)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.exp(-t * 9.5) * np.minimum(1.0, t / 0.008)
    s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t)) * env * vel
    return s.astype(np.float32)

def sub_kick(vel=0.30):
    n = int(0.32 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = 46.0 + 70.0 * np.exp(-t * 28.0)
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = np.exp(-t * 10.0)
    return (np.sin(ph) * env * vel).astype(np.float32)

def soft_tick():
    n = int(0.03 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    return (np.sin(2 * np.pi * 1650 * t) * np.exp(-t * 180) * 0.07).astype(np.float32)

bar_len = 4 * BEAT
tt = 0.0
bar = 0
while tt < DUR:
    chord = PROG[bar % len(PROG)]
    tense = tt >= TENSE_FROM
    at(pad_chord(chord, bar_len + 0.8, gain=0.18 if tense else 0.14), tt, music)
    # 8th-note minimal synth pulse arpeggio
    arp_notes = chord[2:] + [chord[2] + 12]
    for step in range(8):
        st_t = tt + step * (BEAT * 0.5)
        if st_t >= DUR: break
        freq = hz(arp_notes[(step + bar) % len(arp_notes)])
        vel = 0.10 if not tense else 0.14
        at(synth_pluck(freq, 0.36, vel=vel), st_t, music)
        if tense and step % 2 == 0:
            at(soft_tick(), st_t, music)
    # Deep pulse kick on beat 1 (and 3 when tense)
    at(sub_kick(0.28 if not tense else 0.38), tt, music)
    if tense:
        at(sub_kick(0.26), tt + 2 * BEAT, music)
    tt += bar_len
    bar += 1

# Apply silence drops before major chapter hits
for a0, a1 in cfg.get("music", {}).get("silence", []):
    i0, i1 = int(a0 * SR), int(a1 * SR)
    if i1 > i0 and i0 < N:
        music[i0:min(i1, N)] *= 0.05

# ---------------- modern UI SFX ----------------
sfx = np.zeros(N, np.float32)

def whoosh_soft(dur_s=0.38, gain=0.16):
    n = int(dur_s * SR)
    nz = rng.normal(0, 1, n).astype(np.float32)
    env = np.sin(np.pi * np.linspace(0, 1, n)).astype(np.float32) ** 1.5
    return bp(nz, 450, 2600).astype(np.float32) * env * gain

def low_hit(gain=0.28):
    n = int(0.85 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = 42.0 + 48.0 * np.exp(-t * 16.0)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.5) * gain).astype(np.float32)

def data_chime(gain=0.11):
    n = int(0.45 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    s = np.sin(2 * np.pi * 880 * t) * 0.6 + np.sin(2 * np.pi * 1318.5 * t) * 0.4
    return (s * np.exp(-t * 9.0) * gain).astype(np.float32)

ws = whoosh_soft()
lh = low_hit()
dc = data_chime()
for i, s in enumerate(shots):
    if i == 0: continue
    st = s["start"]
    if s["type"] in ("hero_stat", "headline", "matrix_2x2", "imf_stack", "line_crash", "dual_collapse", "endcard"):
        at(lh, st, sfx)
        at(dc, st + 0.04, sfx)
    else:
        at(ws, st - 0.16, sfx)

# Chunked float32 overlap-add reverb
def oa_reverb(sig, ir, blk=44100 * 30):
    out = np.zeros(len(sig), np.float32)
    for p in range(0, len(sig), blk):
        conv = fftconvolve(sig[p:p + blk], ir).astype(np.float32)
        end = min(len(sig), p + len(conv))
        out[p:end] += conv[:end - p]
    return out

ir_n = int(1.4 * SR)
ir = (rng.normal(0, 1, ir_n) * np.exp(-np.arange(ir_n) / SR * 3.8)).astype(np.float32)
ir /= np.sqrt(np.sum(ir ** 2))
music = 0.78 * music + 0.28 * oa_reverb(music, ir)
sfx = 0.85 * sfx + 0.20 * oa_reverb(sfx, ir)

# ---------------- duck + mix ----------------
vo_path = os.path.join(PROJ, cfg.get("voiceover", "voiceover.mp3"))
vo = np.frombuffer(subprocess.run(
    [FF, "-v", "error", "-i", vo_path, "-t", str(DUR), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
    capture_output=True, check=True).stdout, np.float32)
vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]

e = np.sqrt(np.maximum(lp(vo.astype(np.float64) ** 2, 8), 0)).astype(np.float32)
e = np.clip(e / (np.percentile(e, 95) + 1e-9), 0, 1)
kk = int(0.12 * SR)
e = np.convolve(e, np.ones(kk, np.float32) / kk, "same")
duck = (10 ** (-14 * np.clip(e * 1.6, 0, 1) / 20)).astype(np.float32)

def norm(x, peak):
    return x / (np.max(np.abs(x)) + 1e-9) * np.float32(peak)

mn = norm(music, 0.34)
bed = mn * duck + norm(sfx, 0.42) * (0.60 + 0.40 * duck)
fade_tail = np.clip((DUR - T) / 0.6, 0, 1).astype(np.float32)
mix = np.nan_to_num((vo + bed) * fade_tail)
st = np.empty((N, 2), np.float32)
w = mn * duck * np.float32(0.05)
st[:, 0] = mix + w
st[:, 1] = mix - w
wav = os.path.join(PROJ, "_mix_mod.f32")
st.tofile(wav)

out_audio = sys.argv[3]
subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", wav,
                "-filter:a", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out_audio],
               check=True)
os.remove(wav)
print("wrote", out_audio)
