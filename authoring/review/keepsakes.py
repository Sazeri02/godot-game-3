"""Rewards from every district. Draw at the bench in millimetres."""

from screenprint import *
import awards14, souvenirs14, decals14, mantel14, dash14, lounge14

THEMES = (
    "Wedding cake",
    "Sleeping bear",
    "Aquarium",
    "Rally",
    "Recovery",
    "Balanced load",
    "Express",
    "Loading",
    "Post",
    "Snow",
)
DISTRICTS = (
    "Buttercup Valley",
    "Pinewood Heights",
    "Port Clementine",
    "Frostpeak",
    "Dustbowl Canyon",
    "Riverton City",
    "Rocket Ridge",
)
BOOK = {
    "awards": awards14,
    "souvenirs": souvenirs14,
    "wall": decals14,
    "shelf": mantel14,
    "dashboard": dash14,
    "lounge": lounge14,
}


def build(ident, family, index, name, fn):
    if family == "awards":
        note(theme=THEMES[index])
    if family == "souvenirs":
        note(region=DISTRICTS[index // 2])
    display = "shelf"
    if family == "wall" or ident == 1341:
        display = "wall"
    if family == "lounge" and ident != 1388:
        display = "floor"
    if family == "dashboard":
        display = (
            "vent"
            if ident == 1373
            else "mirror" if ident in [1374, 1375, 1376] else "dashboard"
        )
    note(display=display)
    with at(scale=0.001):
        getattr(BOOK[family], name)()


def finish(ident, family, index, name):
    asset = source.model
    info = asset.info
    low = min(v.z for p in asset.parts.values() for v in p.v)
    if info["display"] in ("floor", "shelf"):
        socket("Base", (0, 0, low))
    if info["display"] == "wall":
        # The back of the metal hanger is flush against the mounting surface.
        depth = max(v.y for p in asset.parts.values() for v in p.v)
        hook = asset.parts["Mount_Hook"]
        hook.pos.y = depth
    if info["display"] == "dashboard":
        socket("Pad", (0, 0, low))
    anchor = {
        "floor": "Base",
        "shelf": "Base",
        "wall": "Hook",
        "dashboard": "Pad",
        "vent": "Clip",
        "mirror": "Cord",
    }[info["display"]]
    assert "Mount_" + anchor in asset.parts
    note(display_socket=anchor)
    for key in info.get("motion", {}):
        assert asset.parts[key].v
    assert len(asset.edits) > 0, name
