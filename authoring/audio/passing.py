"""Moving sources for the opening bridges, rail line and overflights."""

from audiofx import cut, ends, export, fit, layer, np, sr

# One channel for sounds panned by an in-world source. The recorded
# orchestration on the fly-bys has its own stereo image and Doppler shift.
for name, begin, end, speed, tail in [
    ("ferry", 0.236, 3.5, 1.018, 0.72),
    ("trolley", 0.126, 2.58, 0.829, 0.43),
    ("tramcar", 0.019, 5.17, 1.12, 0.85),
]:
    shot = ends(cut(name, begin, end, rate=speed), 0.012, tail)
    export("world", name, fit(shot, -21.0, 44, 14600))

# Keep a single pass and put the propeller in focus as the plane crosses.
plane = cut("biplane", 0, 4.584, True)
export("world", "biplane", fit(ends(plane, 0.27, 0.96), -22.3, 59, 13400))
rotors = cut("rotor", 3.31, 8.399, True, rate=1.07)
phase = np.arange(len(rotors)) / sr
tipping = (0.5 + 0.5 * np.sin(phase * 2 * np.pi * 13.5)) ** 2
rotors *= (0.575 + 0.425 * tipping)[:, None]
export("world", "rotor", fit(ends(rotors, 0.53, 1.26), -22.0, 34, 9600))

# Rollers become audible as the rope runs over the sheave wheels.
cable = layer(
    (0, ends(cut("liftcable", 0.38, 4.53, rate=1.14), 0.13, 0.84), 0),
    (1.86, ends(cut("tramcar", 0.128, 1.57, rate=1.39), 0.17, 0.25), -18),
)
export("world", "liftcable", fit(cable, -22.0, 50, 11000))
