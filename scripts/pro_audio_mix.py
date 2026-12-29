#!/usr/bin/env python3
"""
Stereo layered SFX & 120 BPM synthwave bed mixer for One-Shot Pro Reels.
Produces a broadcast-ready 48 kHz stereo WAV mastered to -14 LUFS / -1.5 dBTP.

Usage:
  python scripts/pro_audio_mix.py <voice_tight.wav> <output_master.wav> [--dur 16.0] [--bpm 120]

Customize the CUE SHEET section to lock reverse swells, panning whooshes,
sub-bass impacts, glitch bursts, camera clicks, power-up sweeps, and chimes
to your storyboard timestamps.
"""
import argparse
import math
import subprocess
import tempfile
import wave
import numpy as np

SR = 48000

def add_stereo(buf_l, buf_r, start_sec, clip, gain=1.0, pan=0.0):
    n = len(buf_l)
    s = int(round(start_sec * SR))
    if s < 0:
        clip = clip[-s:]
        s = 0
    e = min(n, s + len(clip))
    if e <= s:
        return
    seg = clip[:e - s] * gain
    theta = (pan + 1.0) * 0.25 * math.pi
    buf_l[s:e] += seg * math.cos(theta)
    buf_r[s:e] += seg * math.sin(theta)

def add_pan_sweep(buf_l, buf_r, start_sec, clip, gain=1.0, pan0=-0.9, pan1=0.9):
    n = len(buf_l)
    s = int(round(start_sec * SR))
    if s < 0:
        clip = clip[-s:]
        s = 0
    e = min(n, s + len(clip))
    if e <= s:
        return
    m = e - s
    seg = clip[:m] * gain
    thetas = (np.linspace(pan0, pan1, m, dtype=np.float32) + 1.0) * 0.25 * math.pi
    buf_l[s:e] += seg * np.cos(thetas)
    buf_r[s:e] += seg * np.sin(thetas)

def make_sub_impact(rng, dur=0.68, f0=140.0, f1=30.0):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    ph = np.cumsum(2 * math.pi * (f1 + (f0 - f1) * np.exp(-tt * 10.5)) / SR)
    body = np.sin(ph) * np.exp(-tt * 4.8)
    punch = np.exp(-tt * 65.0) * rng.normal(0, 0.55, len(tt)).astype(np.float32)
    return np.tanh(body * 1.35 + punch * 0.7) * 0.90

def make_reverse_suction(rng, dur=0.36):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    u = tt / dur
    noise = rng.normal(0, 1, len(tt)).astype(np.float32)
    low = np.convolve(noise, np.ones(22) / 22.0, mode="same")
    high = noise - np.convolve(noise, np.ones(5) / 5.0, mode="same")
    tone = np.sin(2 * math.pi * (140.0 + 620.0 * u * u) * tt) * 0.35
    return ((low * (1.0 - u) + high * u) * 0.85 + tone) * (u ** 2.8) * 0.85

def make_whoosh(rng, dur=0.34):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    u = tt / dur
    noise = rng.normal(0, 1, len(tt)).astype(np.float32)
    low = np.convolve(noise, np.ones(16) / 16.0, mode="same")
    high = noise - np.convolve(noise, np.ones(4) / 4.0, mode="same")
    return (low * (1.0 - u) + high * u) * (np.sin(math.pi * u) ** 1.4) * 0.92

def make_glitch_burst(rng, dur=0.22):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    raw = rng.normal(0, 1, len(tt)).astype(np.float32)
    crushed = np.repeat(raw[::18], 18)[:len(tt)]
    gate = (np.sin(2 * math.pi * 46.0 * tt) > -0.15).astype(np.float32)
    beep = np.sign(np.sin(2 * math.pi * (880.0 + 440.0 * (tt > 0.08)) * tt)) * 0.35
    return (crushed * 0.65 + beep) * gate * np.exp(-tt * 8.5) * 0.72

def make_camera_click(rng, dur=0.075):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    n1 = rng.normal(0, 1, len(tt)).astype(np.float32) * np.exp(-tt * 140.0)
    n2 = rng.normal(0, 0.8, len(tt)).astype(np.float32) * (tt >= 0.025) * np.exp(-np.clip(tt - 0.025, 0, 1) * 160.0)
    return (n1 + n2) * 0.65 + np.sin(2 * math.pi * 1680.0 * tt) * np.exp(-tt * 75.0) * 0.35

def make_pop(freq=660.0, dur=0.11):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    ph = np.cumsum(2 * math.pi * (freq * np.exp(-tt * 15.0) + 140.0) / SR)
    return np.sin(ph) * np.exp(-tt * 24.0) * 0.72

def make_powerup_sweep(rng, dur=1.55):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    u = tt / dur
    ph = np.cumsum(2 * math.pi * (220.0 * (4.0 ** u)) / SR)
    return (np.sin(ph) * 0.32 + np.sin(ph * 1.5) * 0.18 + rng.normal(0, 0.12, len(tt)).astype(np.float32)) * (np.sin(math.pi * u) ** 0.85) * 0.52

def make_chime_chord(freqs=(523.25, 659.25, 783.99, 1046.5), dur=0.65):
    tt = np.arange(int(SR * dur), dtype=np.float32) / SR
    out = np.zeros(len(tt), dtype=np.float32)
    for idx, f in enumerate(freqs):
        td = np.clip(tt - idx * 0.025, 0, dur)
        out += np.sin(2 * math.pi * f * td) * np.exp(-td * 5.8) * (tt >= idx * 0.025) * (0.34 / (1.0 + 0.18 * idx))
    return out

def build_mix(voice_wav, out_wav, dur=16.0, bpm=120.0, seed=2026):
    rng = np.random.default_rng(seed)
    n = int(SR * dur)
    t = np.arange(n, dtype=np.float32) / SR
    with wave.open(voice_wav, "rb") as wf:
        raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        if wf.getnchannels() == 2:
            raw = raw.reshape(-1, 2).mean(axis=1)
    voice = np.zeros(n, dtype=np.float32)
    voice[:min(n, len(raw))] = raw[:min(n, len(raw))]

    env = np.convolve(np.abs(voice), np.ones(int(SR * 0.09)) / (SR * 0.09), mode="same")
    duck_music = np.clip(1.0 - env * 5.0, 0.24, 1.0)
    duck_sfx = np.clip(1.0 - env * 1.4, 0.68, 1.0)

    l_mus, r_mus = np.zeros(n, dtype=np.float32), np.zeros(n, dtype=np.float32)
    l_sfx, r_sfx = np.zeros(n, dtype=np.float32), np.zeros(n, dtype=np.float32)

    beat_sec = 60.0 / bpm
    notes = [55.0, 55.0, 43.65, 49.0]
    freq_bass = np.array([notes[i % len(notes)] for i in np.floor(t / (beat_sec * 4)).astype(int)], dtype=np.float32)
    pump = np.power(np.clip((t % beat_sec) / beat_sec, 0.0, 1.0), 0.45)
    ph = np.cumsum(2 * math.pi * freq_bass / SR)
    bass = np.convolve((np.sin(ph) * 0.65 + np.sin(ph * 2) * 0.22) * pump, np.ones(28) / 28.0, mode="same")
    l_mus += bass * 0.20 * duck_music
    r_mus += bass * 0.20 * duck_music

    # Example opening hook hit & closing boom (extend with your scene cuts)
    add_stereo(l_sfx, r_sfx, 0.0, make_sub_impact(rng), 0.9, 0.0)
    add_stereo(l_sfx, r_sfx, 0.0, make_camera_click(rng), 0.55, 0.0)
    add_stereo(l_sfx, r_sfx, max(0.0, dur - 0.95), make_sub_impact(rng, 0.78, 132, 28), 0.9, 0.0)
    add_stereo(l_sfx, r_sfx, max(0.0, dur - 0.92), make_chime_chord(), 0.65, 0.0)

    mix_l = np.clip(voice * 1.02 + l_mus * 0.62 + l_sfx * duck_sfx * 0.72, -0.99, 0.99)
    mix_r = np.clip(voice * 1.02 + r_mus * 0.62 + r_sfx * duck_sfx * 0.72, -0.99, 0.99)

    with tempfile.NamedTemporaryFile(suffix=".wav", delete=True) as tmp:
        with wave.open(tmp.name, "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            wf.writeframes((np.stack([mix_l, mix_r], axis=1) * 32767.0).astype(np.int16).tobytes())
        subprocess.check_call([
            "ffmpeg", "-y", "-v", "error", "-i", tmp.name,
            "-af", "highpass=f=65,acompressor=threshold=-16dB:ratio=2.8:attack=8:release=110,loudnorm=I=-14:TP=-1.5:LRA=8",
            "-ar", "48000", "-ac", "2", out_wav,
        ])

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("voice_wav")
    ap.add_argument("out_wav")
    ap.add_argument("--dur", type=float, default=16.0)
    ap.add_argument("--bpm", type=float, default=120.0)
    args = ap.parse_args()
    build_mix(args.voice_wav, args.out_wav, args.dur, args.bpm)
    print("Mastered stereo mix ->", args.out_wav)
