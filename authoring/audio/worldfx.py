from audiofx import *

for k, a, b, d, rate in [
    ("rail", 0.31, 9.75, 0.436, 0.963),
    ("bridge", 0.598, 5.847, 0.522, 1.18),
    ("fan", 1.81, 6.753, 0.47, 1.186),
]:
    y = fit(cut(k, a, b, rate=rate), -22, 48, 10900)
    export("sustain", k, wet(y, d), True)
for name, src, a, b, rate in [
    ("sheep", "sheep", 0.344, 1.877, 1.04),
    ("lamb", "sheep", 3.025, 4.576, 1.238),
    ("cow", "cow", 0.499, 2.705, 0.92),
    ("dog", "dog", 0.541, 1.778, 1.032),
    ("bark", "dog", 2.27, 2.985, 0.931),
    ("surf_air", "gull", 0, 4.6, 1.014),
    ("eagle", "eagle", 0, 2.464, 0.984),
    ("whistle", "whistle", 0.744, 3.779, 0.938),
    ("tumble", "boulder", 0.142, 2.75, 0.869),
    ("gust", "gust", 0.217, 2.649, 1.089),
    ("gate", "woodgate", 1.048, 2.985, 0.829),
    ("chapel", "chimes", 0.126, 5.684, 1.013),
    ("confetti", "confetti", 0.045, 1.876, 1.024),
    ("cheer", "cheer", 0.0, 4.5, 0.996),
    ("bird", "birdsong", 0.245, 2.18, 0.986),
]:
    hit(
        "world",
        name,
        src,
        a,
        b,
        rate,
        d=-22.25,
        hi=71,
        fo=0.174 if name not in ["surf_air", "cheer"] else 0.58,
    )


def bell():
    # Brass warning hammer, then two strikes against the same bronze casting.
    a = fit(ends(cut("chimes", 0.189, 2.26, rate=2.58), 0.003, 0.12), hi=427)
    b = fit(ends(cut("pans", 2.099, 2.423, rate=0.826)), hi=355)
    event = layer((0.0, a, 0), (0.016, b, -6))
    s = 0.733
    x = layer(*[(s * i, event, (0 if i % 2 else -0.75)) for i in range(7)])
    export(
        "sustain", "crossing", fit(x[round(s * sr * 2) : round(s * sr * 6)], -23), True
    )


bell()

# Fire the five bells together at the end of the visible countdown.
launch = cut("lift_off", 0.125, 10.05, wide=True)
export("world", "lift_off", fit(ends(launch, 0.006, 0.81), -20.0, 32, 15500))
