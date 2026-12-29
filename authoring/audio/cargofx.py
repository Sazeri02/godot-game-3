from audiofx import *

for k, a, b, d, rate in [
    ("snore", 0, 7.972, 0.337, 1.07),
    ("bubbles", 0.06, 4.87, 0.544, 0.92),
    ("magnet", 0.178, 5.746, 0.374, 1.281),
]:
    y = fit(cut(k, a, b, rate=rate), -22, 38, 8000)
    export("sustain", k, wet(y, d), True)
for name, src, a, b, rate in [
    ("strap", "strap", 0.23, 2.27, 1.26),
    ("buckle", "strap", 1.794, 2.19, 1.12),
    ("tighten", "strap_strain", 1.817, 3.224, 1.21),
    ("creak", "strap_strain", 0.638, 1.85, 0.864),
    ("splat", "icing", 0, 1.44, 1.0),
    ("wobble", "wobble", 0.01, 1.49, 1.24),
    ("growl", "bear", 0, 1.881, 1.17),
    ("sniff", "bear", 1.826, 3.473, 0.91),
    ("slosh1", "water", 0.12, 1.226, 0.783),
    ("slosh2", "water", 1.408, 2.43, 0.91),
    ("slosh3", "water", 2.796, 4.131, 0.84),
    ("slosh4", "water", 4.727, 6.336, 0.81),
    ("spill", "spill", 0.267, 1.851, 1.04),
    ("pull", "pull", 0.083, 0.746, 0.824),
    ("ping1", "pans", 2.063, 2.456, 1.082),
    ("ping2", "pans", 2.45, 2.806, 0.76),
    ("ping3", "pans", 2.803, 3.15, 0.594),
    ("ping4", "pans", 3.782, 4.746, 0.521),
    ("shards", "smash", 0.169, 2.323, 0.894),
    ("splinter", "woodfall", 0.291, 1.523, 0.925),
    ("crumple", "crash", 0.233, 1.331, 1.061),
    ("thump", "drop", 0.222, 0.938, 0.926),
    ("twang", "coil", 0.193, 1.667, 0.653),
]:
    hit("cargo", name, src, a, b, rate, d=-20.6, hi=39)


def event(n, *sounds):
    export(
        "cargo",
        n,
        fit(
            layer(
                *[
                    (a, fit(ends(cut(k, lo, hi, rate=r)), hi=31), db)
                    for a, k, lo, hi, r, db in sounds
                ]
            ),
            -19,
            hi=42,
        ),
    )


event(
    "cake",
    (0, "drop", 0.247, 0.975, 0.864, -1),
    (0.021, "icing", 0.03, 0.643, 0.592, -1),
    (0.201, "icing", 0.012, 1.873, 1.356, -6),
    (0.462, "spill", 0.342, 1.86, 1.321, -4),
    (0.788, "icing", 0.686, 1.585, 0.748, -4),
)
event(
    "smash",
    (0, "drop", 0.23, 0.89, 0.657, -3),
    (0.112, "smash", 0.177, 2.662, 0.761, -2),
    (0.176, "spill", 0.285, 1.96, 0.677, -2),
    (0.374, "water", 4.771, 6.18, 0.85, -6),
)
event(
    "scrap",
    (0, "crash", 0.279, 1.678, 0.694, 0),
    (0.11, "pans", 2.07, 2.81, 0.742, -2),
    (0.373, "coil", 0.19, 1.97, 0.746, -4),
)
event(
    "bust",
    (0, "crash", 0.267, 1.573, 0.95, -1),
    (0.11, "woodfall", 0.281, 1.539, 0.843, -0.81),
    (0.618, "rattle", 0.33, 1.367, 1.219, -4),
)
