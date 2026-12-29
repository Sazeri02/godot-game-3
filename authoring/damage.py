"""Build and check the cross-reference for the 90 breakage scenes."""

import json
from plan import ROOT, book


def title(record):
    return (
        f"[{record['id']:04} {record['name'].replace('_', ' ')}](../{record['file']})"
    )


def run():
    index = {}
    for path in sorted((ROOT / "game/catalog").glob("*.json")):
        records = json.loads(path.read_text())
        for r in records:
            assert r["id"] not in index
            index[r["id"]] = r
    _, start, count, _ = book("wreckage")
    seen = set()
    lines = [
        "# Breakage and spills",
        "",
        "The damaged scenes are separate models. Each one points to exactly one intact object. Read the integer `replaces` in [the catalog](../game/catalog/15_wreckage.json) to build a reverse lookup. The `damage` field describes the change.",
        "",
        "Place the replacement root on the surface where the load landed. Its positive Z points forward in Godot. Match the yaw of the incoming object, then check the debris footprint. Offset the root to stay clear of walls or the truck. The table uses total width × depth in metres. Use `minimum` and `maximum` for the actual off-centre extent.",
        "",
        "The scene represents a settled pose. For a dynamic break, drive the named pieces from the pivot transforms, or switch to the settled pose when your rigid bodies stop. Tiny chips share the surrounding mesh. The aquarium preserves all three `Goldfish_*` labels and the bowling set preserves all fourteen `Ball_*` labels. Parts with matching names can carry the same game ID across the swap.",
    ]
    current = ""
    for i in range(start, start + count):
        r = index[i]
        a = index[r["replaces"]]
        assert a["name"] == r["intact"] and a["id"] not in seen and a["id"] < start
        assert a["book"] in ("parts", "cargo", "street") and r["damage"].strip()
        seen.add(a["id"])
        for record in (r, a):
            assert (ROOT / record["file"]).is_file(), record
        assert abs(r["minimum"][1]) < 0.0001, (i, r["minimum"])
        for key, prefix, num in ((303, "Goldfish_", 3), (374, "Ball_", 14)):
            if key == a["id"]:
                groups = [
                    {p for p in m["pivots"] if p.startswith(prefix)} for m in (a, r)
                ]
                assert groups[0] == groups[1] and len(groups[0]) == num, groups
        if current != r["family"]:
            current = r["family"]
            lines += [
                "",
                f"## {current.replace('_',' ').title()}",
                "",
                "| Intact | After impact | Change | Footprint (m) |",
                "|---|---|---|---:|",
            ]
        w, h, d = r["size"]
        lines.append(f"| {title(a)} | {title(r)} | {r['damage']} | {w:.2f} × {d:.2f} |")
    (ROOT / "docs/DAMAGE.md").write_text("\n".join(lines) + "\n")
    print(
        f"{len(seen)} unique intact/damaged pairs. Verified floors, linked GLBs, 14 balls and 3 fish."
    )


if __name__ == "__main__":
    run()
