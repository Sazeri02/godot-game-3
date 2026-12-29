from audiofx import *

for n, k, a, b, r in [
    ("page", "paper", 0.016, 0.591, 1.13),
    ("card", "paper", 1.169, 1.762, 1.166),
    ("write", "paper", 3.063, 4.112, 1.136),
    ("stamp", "stamp", 1.257, 1.799, 0.913),
    ("press", "stamp", 0.37, 0.654, 1.17),
    ("coin", "coins", 0.386, 0.994, 1.15),
    ("tick", "wood", 2.326, 2.488, 1.142),
    ("confirm", "wood", 0.784, 0.95, 1.14),
    ("back", "wood", 0.781, 0.988, 0.781),
    ("swipe", "zip", 0.231, 0.612, 0.986),
    ("drawer", "drawer", 0.456, 1.421, 1.184),
    ("socket", "socket", 0.26, 1.589, 1.067),
    ("tools", "socket", 2.198, 3.389, 1.253),
    ("lift", "pump", 0.229, 4.062, 1.188),
    ("ding", "service", 0.176, 2.194, 0.883),
    ("latch", "lock", 0.076, 0.616, 1.091),
    ("snap", "clicks", 0.302, 1.131, 1.124),
    ("warn", "chirp", 0.464, 0.817, 0.776),
]:
    hit("ui", n, k, a, b, r, hi=62, d=-23 if n not in ["stamp", "lift"] else -21)
for n in ["winner", "flop", "unlock"]:
    y = cut(n, 0.0, 3.12 if n != "flop" else 2.507, wide=True)
    export("jingles", n, fit(ends(y, 0.003, 0.29), -18.8), quality=5.6)


def finish(n, *voices):
    mix = layer(
        *[
            (t, fit(ends(cut(k, lo, hi, rate=r)), d=-23), db)
            for k, t, lo, hi, r, db in voices
        ]
    )
    export("ui", n, fit(mix, -21.8))


finish(
    "award",
    ("coins", 0, 0.395, 0.615, 0.714, -4),
    ("coins", 0.082, 0.401, 0.731, 0.945, -3),
    ("service", 0.166, 0.191, 2.241, 1.075, -4),
)
finish(
    "buy", ("lock", 0, 0.099, 0.456, 1.132, -3), ("coins", 0.175, 0.401, 0.974, 1.03, 0)
)
finish(
    "ready",
    ("stamp", 0, 0.359, 0.659, 0.963, -4),
    ("service", 0.015, 0.191, 0.847, 0.492, -3),
)
finish(
    "go",
    ("confetti", 0, 0.049, 1.138, 1.156, -3),
    ("service", 0.015, 0.192, 2.04, 0.734, -3),
)
finish(
    "denied",
    ("wood", 0, 0.776, 0.972, 0.732, -1),
    ("wood", 0.065, 0.772, 0.996, 0.466, -3),
)
