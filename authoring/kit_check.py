"""Fit the modular roofs and fronts to a receiving surface in asset space."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from passage_check import *


def wall_boxes(kit):
    # Slab -87 to +87 mm across the facade datum. Match architecture.gd.
    w, h = kit.get("opening", [0, 0])
    b = float(kit.get("sill", 0))
    left = (8 - w) / 2
    top = 6.48 - b - h
    if w <= 0:
        yield [0, 0, 0], [8, 10, 0.174]
        return
    for s in (-1, 1):
        yield [s * (w + left) * 0.5, 3.24 - b, 0], [left, 6.48, 0.174]
    if b:
        yield [0, -b * 0.5, 0], [w, b, 0.174]
    if top > 0:
        yield [0, h + 0.5 * top, 0], [w, top, 0.174]


def sweeps(a):
    r = a.entry
    groups = {s["driver"]: s["panels"] for s in r.get("shutters", [])}
    for name in r.get("motion", {}):
        members = groups.get(name, [name])
        geom = {k: a.geom(k) for k in members}
        for val in a.values(name, 25):
            xf = a.transforms({name: val})
            tri = np.concatenate(
                [
                    geom[k] @ np.array(xf[k].to_3x3()).T + np.array(xf[k].translation)
                    for k in members
                ]
            )
            yield name, round(float(val), 3), tri


def check(items, selected):
    count = 0
    checks = Clearances()
    mount_count = 0
    missed = set()
    for i in selected:
        r = items[i]
        if "kit" not in r:
            continue
        kit = r["kit"]
        a = Assembly(r)
        if kit["kind"] in ("trim", "wall"):
            for name, q, tri in sweeps(a):
                count += 1
                for center, dim in wall_boxes(kit):
                    hit = solid_hits(tri - a.anchors["Base"], np.asarray(center), dim)
                    if len(hit):
                        if (i, name) not in missed:
                            print(
                                "Masonry",
                                i,
                                name,
                                q,
                                center,
                                tri[hit[0]].round(3),
                                flush=True,
                            )
                        missed.add((i, name))
        for door in kit.get("doors", []):
            insert = Assembly(items[door])
            delta = a.anchors[kit.get("threshold", "Base")] - insert.anchors["Base"]
            envelope = tree(a.geom())
            for name, q, tri in sweeps(insert):
                checks.pair(
                    (i, door, name), q, envelope, tree(tri + delta), tri + delta
                )
            mount_count += 1
        for k, target in kit.get("hosts", {}).items():
            roof = Assembly(items[int(k)])
            surf = tree(roof.geom())
            seat = roof.anchors[target]
            delta = seat - a.anchors["Base"]
            hit = surf.ray_cast(seat + [0, 1.11, 0], (0, -1, 0), 2.784)
            assert hit[0] is not None and abs(hit[3] - 1.11) < 0.551, (
                i,
                k,
                target,
                hit,
            )
            for name, q, tri in sweeps(a):
                checks.pair((i, k, name), q, surf, tree(tri + delta), tri + delta)
            mount_count += 1
    print(count, "open and closed poses against the reveal", len(missed), "problems")
    checks.finish(str(mount_count) + " roof and landing assemblies")
    assert not missed and count + mount_count > 0


if __name__ == "__main__":
    keys = (
        [int(v) for v in sys.argv[sys.argv.index("--ids") + 1].split(",")]
        if "--ids" in sys.argv
        else range(595, 625)
    )
    check(models(), keys)
