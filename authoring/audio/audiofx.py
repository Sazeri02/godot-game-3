from master import *
from scipy.signal import butter, sosfilt

fx = Path("game/audio")


def cut(name, a=0, b=999, wide=False, rate=1.0, back=False):
    x = load(name)[round(a * sr) : round(b * sr)]
    if not len(x):
        raise ValueError([name, a, b])
    if not wide:
        x = x.mean(1, keepdims=True)
    if back:
        x = x[::-1].copy()
    if rate != 1:
        x = dsp.resample_poly(x, 100, round(rate * 100), axis=0)
    return x.copy()


def fit(x, d=-22.0, hi=35, lo=17000):
    if hi > 0:
        x = sosfilt(
            butter(2, [hi, lo], fs=sr, btype="bandpass", output="sos"), x, axis=0
        )
    x = x / (abs(x).max() + 1e-9) * 0.824
    l = pyln.Meter(sr).integrated_loudness(
        np.pad(x, ((0, max(round(sr * 0.45) - len(x), 0)), (0, 0)))
    )
    return np.array(x * min(1.0, 10 ** ((d - l) / 20)), dtype="float32")


def ends(x, fi=0.002, fo=0.045):
    a, b = [min(round(k * sr), len(x) // 2) for k in (fi, fo)]
    if a:
        x[:a] *= np.linspace(0.0, 1.0, a)[:, None] ** 1.18
    if b:
        x[-b:] *= np.linspace(1.0, 0.0, b)[:, None] ** 1.18
    return x


def layer(*events):
    k = [(round(s * sr), x * 10 ** (level / 20.0)) for s, x, level in events]
    z = np.zeros(
        (max(t + len(x) for t, x in k), max(x.shape[1] for t, x in k)), dtype="float32"
    )
    for t, x in k:
        z[t : t + len(x)] += x
    return z


def wet(x, xf=0.33, periodic=True):
    # Crossfade at a matching position in periodic recordings.
    if periodic:
        w = round(xf * sr)
        t = len(x) - w
        j = min(round(0.034 * sr), t - w)
        if j > 3:
            a = x[:w, 0]
            scores = dsp.correlate(x[t - j : t + w, 0], a, mode="valid")
            t = t - j + np.argmax(scores)
        return master(x, t / sr, 0, xf)
    return master(x, len(x) / sr - xf, 0, xf)


def export(folder, name, x, loop=False, quality=4.6):
    out = fx / folder
    out.mkdir(parents=True, exist_ok=True)
    filename = out / (name + ".ogg")
    master_path = dst / folder
    master_path.mkdir(parents=True, exist_ok=True)
    sf.write(master_path / (name + ".wav"), x, sr, subtype="PCM_24")
    if len(x) < 960 or np.abs(x).max() < 0.00001 or not np.all(np.isfinite(x)):
        raise ValueError(name)
    run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "f32le",
            "-ar",
            str(sr),
            "-ac",
            str(x.shape[1]),
            "-i",
            "pipe:0",
            "-metadata",
            "title=" + name.replace("_", " ").title(),
            "-c:a",
            "libvorbis",
            "-q:a",
            str(quality),
            str(filename),
        ],
        input=x.astype("<f4").tobytes(),
        check=True,
    )
    print(
        folder,
        name,
        len(x) / sr,
        "loop" if loop else "shot",
        round(
            float(
                20
                * np.log10(max(1e-8, abs(sf.read(filename, dtype="float32")[0]).max()))
            ),
            2,
        ),
        flush=True,
    )


def hit(
    folder,
    name,
    src="",
    a=0,
    b=999,
    pitch=1.0,
    d=-21,
    fi=0.003,
    fo=0.045,
    hi=50,
    lo=16700,
    back=False,
):
    x = cut(src or name, a, b, rate=pitch, back=back)
    export(folder, name, fit(ends(x, fi, fo), d, hi, lo))


def engine():
    for n, a, b, x, h, l in [
        ("petrol_idle", 1.94, 8.76, 0.27, 28, 4700),
        ("petrol_mid", 3.18, 8.79, 0.255, 39, 5600),
        ("petrol_top", 0.43, 6.67, 0.288, 43, 5900),
        ("diesel", 0.3, 7.64, 0.37, 28, 4900),
        ("motorbike", 0.58, 6.33, 0.425, 49, 6500),
        ("electric", 0.193, 8.09, 0.588, 65, 8100),
    ]:
        export("motor", n, wet(fit(cut(n, a, b), -22, h, l), x), True)
    twist = fit(ends(cut("petrol_start", 0, 0.776), 0.002, 0.102), -22)
    fire = fit(ends(cut("petrol_idle", 0.369, 2.45), 0.012, 0.847), -21)
    whir = fit(ends(cut("petrol_mid", 0.373, 2.628), 0.01, 0.72), -22)
    export(
        "wheel",
        "start",
        fit(layer((0, twist, 0), (0.44, fire, 0), (0.33, whir, -4.5)), -21),
    )
    hit("wheel", "horn", "klaxon", 0, 1.296, d=-20)
    hit("wheel", "beep", "klaxon", 0, 0.466)
    hit("wheel", "airhorn", "airhorn", 0.213, 1.913, d=-21)
    hit("wheel", "ignition", "petrol_start", 0, 0.638)
    hit("wheel", "brake", "brake", 0.078, 0.741, pitch=0.86)
    hit("wheel", "rattle", "rattle", 0.377, 1.644, d=-20)
    hit("wheel", "shift", "shift", 0.158, 0.998, pitch=1.31)
    hit("wheel", "knock", "shift", 2.03, 2.63, pitch=0.84)
    hit("wheel", "close", "door", 2.06, 2.91, d=-20, hi=32)
    hit("wheel", "open", "door", 0.615, 1.57)


def roads():
    def road(n, s, xf=0.29):
        export("road", n, wet(fit(s, -22, 57, 11900), xf), True)

    road("blacktop", cut("blacktop", 1.231, 8.62))
    road("cobbles", cut("cobbles", 0.36, 6.42))
    road("planks", cut("planks", 3.201, 8.886), 0.192)
    road("slipstream", cut("slipstream", 0.22, 11.817), 0.677)
    gravel = fit(cut("gravel", 0.649, 5.563, rate=1.3))
    dirt = layer(
        (0, gravel, 0),
        (0.25, np.roll(gravel, 84143, 0)[::-1], -4),
        (0, fit(cut("cobbles", 1, 5.55)), -6),
    )
    road("gravel", dirt[: len(gravel)], 0.47)
    flurry = fit(cut("ice", 2.031, 9.207, rate=1.1))
    for i in range(0, len(flurry), 1800):
        k = flurry[max(0, i - 9500) : i + 8900]
        flurry[i : i + 1800] *= min(2.0, 0.065 / (np.mean(k * k) ** 0.5 + 0.012))
    road(
        "ice",
        layer(
            (0, flurry, -1),
            (0, np.roll(flurry[::-1], 188801, 0), -2),
            (0, fit(cut("slipstream", 0.4, 7.1)), -4),
        )[: len(flurry)],
        0.63,
    )
    hit("wheel", "squeal", "rubber", 0.163, 1.314, pitch=0.818, d=-21)
    hit("wheel", "scrape", "slide", 0.064, 1.997, pitch=1.138, d=-20)
    hit("wheel", "splash", "puddle", 0.169, 1.991)
    hit("wheel", "pebbles", "gravel", 5.609, 7.761, pitch=1.5, d=-22)
    hit("wheel", "clack", "planks", 3.228, 3.86, pitch=0.84)


if __name__ == "__main__":
    engine()
    roads()
