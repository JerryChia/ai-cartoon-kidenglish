#!/usr/bin/env python3
"""合成轻快的木琴风格背景音乐（纯 numpy，无外部依赖）。

C 大调，100 BPM，I–V–vi–IV 循环，木琴音色 + 柔和低音铺底。

用法:
    python3 make_music.py --seconds 57 --out <T>/music/bgm.wav        # <T> = tmp/pageNNN
"""
from __future__ import annotations

import argparse
import wave
from pathlib import Path

import numpy as np

SR = 44100
BPM = 100.0
BEAT = 60.0 / BPM

STEPS = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6,
         "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}


def note(name: str) -> float:
    pitch, octave = name[:-1], int(name[-1])
    midi = 12 * (octave + 1) + STEPS[pitch]
    return 440.0 * 2 ** ((midi - 69) / 12)


def marimba(freq: float, dur: float) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    env = np.exp(-t * 9.0) * (1.0 - np.exp(-t * 400.0))
    wave_ = (1.00 * np.sin(2 * np.pi * freq * t)
             + 0.35 * np.sin(2 * np.pi * freq * 4.0 * t) * np.exp(-t * 16.0)
             + 0.18 * np.sin(2 * np.pi * freq * 9.0 * t) * np.exp(-t * 26.0))
    return wave_ * env


def soft_bass(freq: float, dur: float) -> np.ndarray:
    n = int(SR * dur)
    t = np.arange(n) / SR
    env = np.minimum(1.0, t * 8.0) * np.exp(-t * 1.6)
    return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * freq * 2 * t)) * env


def add(track: np.ndarray, sound: np.ndarray, at: float, gain: float = 1.0) -> None:
    start = int(at * SR)
    if start >= len(track):
        return
    end = min(len(track), start + len(sound))
    track[start:end] += sound[: end - start] * gain


PROGRESSION = [
    ("C4", ["C4", "E4", "G4", "C5"]),
    ("G3", ["G3", "B3", "D4", "G4"]),
    ("A3", ["A3", "C4", "E4", "A4"]),
    ("F3", ["F3", "A3", "C4", "F4"]),
]

MELODY = [
    ["E5", None, "G5", None, "C5", None, "E5", None],
    ["D5", None, "G5", None, "B4", None, "D5", None],
    ["C5", None, "E5", None, "A4", None, "C5", None],
    ["A4", None, "C5", None, "F4", None, "A4", None],
]


def build(seconds: float) -> np.ndarray:
    total = int(SR * seconds)
    track = np.zeros(total + SR, dtype=np.float64)
    bar = 4 * BEAT
    t = 0.0
    while t < seconds:
        for idx, (bass_note, _chord) in enumerate(PROGRESSION):
            if t >= seconds:
                break
            for b in range(2):
                add(track, soft_bass(note(bass_note), BEAT * 2.2), t + b * 2 * BEAT, 0.30)
            for i, name in enumerate(MELODY[idx]):
                if name:
                    add(track, marimba(note(name), 1.4), t + i * BEAT / 2, 0.22)
            t += bar
    track = track[:total]
    fade = int(SR * 1.2)
    track[:fade] *= np.linspace(0, 1, fade)
    track[-fade:] *= np.linspace(1, 0, fade)
    peak = np.max(np.abs(track)) or 1.0
    return (track / peak) * 0.6


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    pcm = (build(args.seconds) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as fh:
        fh.setnchannels(1)
        fh.setsampwidth(2)
        fh.setframerate(SR)
        fh.writeframes(pcm.tobytes())
    print(f"已生成 {out}（{args.seconds:.1f}s）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())