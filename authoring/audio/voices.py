from pathlib import Path
import json

script = Path("game/audio/bank.gd")
d = {}
for a in sorted(Path("game/audio").glob("*/*.ogg")):
    assert a.stem not in d, a
    d[a.stem] = a.parent.name
out = [
    "## A flat sound index works from an exported PCK, including on case-sensitive systems.",
    "extends RefCounted",
    "",
    "const FOLDER := {",
]
for name, folder in d.items():
    out.append(f'    &"{name}": &"{folder}",')
out.extend(["}", "", "const SONGS := {"])
for name, (bpm, m, title, scope) in json.load(
    open("authoring/audio/music.json")
).items():
    out.append(f'    &"{name}": "{title}",')
out.extend(
    [
        "}",
        "",
        'const LOOP := [&"music", &"motor", &"road", &"ambience", &"sustain"]',
        "",
        """static func path(key: StringName) -> String:
    if key not in FOLDER:
        return ""
    return "res://audio/%s/%s.ogg" % [FOLDER[key], key]


static func bus(key: StringName) -> StringName:
    match FOLDER.get(key, &""):
        &"music":
            return &"Music"
        &"ambience":
            return &"Environment"
        &"motor", &"road", &"wheel":
            return &"Vehicle"
        &"ui", &"jingles":
            return &"Interface"
    return &"Effects"
""",
    ]
)
script.write_text("\n".join(out))
print(len(d))
