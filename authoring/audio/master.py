import json, numpy as np, scipy.signal as dsp, soundfile as sf, sys, pyloudnorm as pyln
from pathlib import Path
from subprocess import run

src = Path("authoring/audio/takes")
dst = Path(".scratch/audio-mix")
dst.mkdir(parents=True, exist_ok=True)
sr = 48000


def norm(y, target=-18.5):
    loudness = pyln.Meter(sr).integrated_loudness(y)
    gain = min(10 ** ((target - loudness) / 20), 0.918 / np.max(abs(y)))
    return (y * gain).astype("float32")


def load(name):
    y, rate = sf.read(src / (name + ".flac"), dtype="float32", always_2d=True)
    if rate != sr:
        y = dsp.resample_poly(y, sr, rate, axis=0)
    return y


def master(y, end, begin=0.0, xf=0.08):
    a = round(sr * begin)
    length = round(sr * end)
    w = round(sr * xf)
    if a + length + w > len(y):
        if begin != 0 or a + length + w > len(y) + sr * 0.02:
            raise ValueError([len(y), a, length, w])
        length = len(y) - w
    mix = y[a : a + length].copy()
    t = np.linspace(0, np.pi / 2, w)[:, None]
    mix[:w] = np.sin(t) * mix[:w] + np.cos(t) * y[a + length : a + length + w]
    return mix


def seam(audio, filename, t=4.5):
    q = round(sr * t)
    sf.write(str(filename), np.concatenate((audio[-q:], audio[:q])), sr)


def music():
    info = json.load(open("authoring/audio/music.json"))
    recipes = json.load(open("authoring/audio/loops.json"))
    for name, (start, count, xf) in recipes.items():
        if len(sys.argv) > 1 and name not in sys.argv[1:]:
            continue
        bpm, m, title, role = info[name]
        v = load(name)
        v = master(v, count * 60 * m / bpm, start, xf)
        v = norm(v)
        sf.write(dst / (name + ".wav"), v, sr, subtype="PCM_24")
        seam(v, dst / (name + "-turn.wav"))
        print(
            name,
            len(v) / sr,
            "LUFS",
            round(pyln.Meter(sr).integrated_loudness(v), 3),
            "dBFS",
            round(20 * np.log10(abs(v).max()), 2),
            flush=True,
        )


if __name__ == "__main__":
    music()
