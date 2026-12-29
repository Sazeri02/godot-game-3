from audiofx import *

for (
    name
) in "uplands garage pines stream harbour canyon ridge dusk market rain hangar".split():
    stereo = cut(name, 0.17, wide=True)
    if name == "uplands":
        stereo = stereo[2 * sr :]
    if name == "dusk":
        stereo = stereo[sr * 2 :]
    if name == "rain":
        stereo = stereo[:-sr]
    y = fit(stereo, -24, 52 if name not in ["garage", "rain", "market"] else 97, 14400)
    x = wet(y, 1.921, False)
    export("ambience", name, x, True, 4.15)
