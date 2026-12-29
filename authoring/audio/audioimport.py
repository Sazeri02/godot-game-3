from pathlib import Path
import re, json

score = json.load(open("authoring/audio/music.json"))
for f in Path("game/audio").glob("*/*.ogg"):
    p = f.with_suffix(".ogg.import")
    loop = f.parent.name in ["music", "motor", "road", "ambience", "sustain"]
    if f.parent.name == "music":
        bpm, m = score[f.stem][:2]
    else:
        bpm, m = 0, 4
    if not p.exists():
        raise FileNotFoundError("Run the Godot project import before using this tool")
    txt = p.read_text()
    for key, val in [
        ("loop", str(loop).lower()),
        ("bpm", bpm),
        ("bar_beats", m),
        ("beat_count", 0),
    ]:
        txt = re.sub("^" + key + "=.*$", key + "=" + str(val), txt, flags=re.M)
    if p.read_text() != txt:
        p.write_text(txt)
