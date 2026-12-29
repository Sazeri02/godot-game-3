"""Pass a solid rectangular gauge through each tagged threshold in its open pose.
Verify both sides of the facade and make sure a shut door really blocks the path.
Run with Blender using -- --draft .scratch/fitting --ids 485,486 or no flags.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def solid_hits(tris, center, dim):
    # Triangle/AABB separating axes. A broad phase first leaves only faces near a passage.
    span = np.asarray(dim) * 0.5
    p = tris - center
    idx = np.flatnonzero(
        ((np.min(p, axis=1) < span) & (np.max(p, axis=1) > -span)).all(axis=1)
    )
    if not len(idx):
        return idx
    t = p[idx]
    edges = t - np.roll(t, 1, axis=1)
    flags = np.ones(len(t), dtype=bool)

    def check(axes):
        dist = np.abs(axes) @ span
        dot = np.einsum("ijk,ik->ij", t, axes)
        flags[:] &= (np.min(dot, axis=1) <= dist + 1e-10) & (
            np.max(dot, axis=1) >= -dist - 1e-10
        )

    check(np.cross(edges[:, 0], edges[:, 1]))
    for k in range(3):
        for v in np.eye(3):
            check(np.cross(edges[:, k], v))
    return idx[flags]


def test_path(a, key, spec):
    base = np.array(spec["point"])
    normal = np.array(spec["normal"])
    up = np.array([0, 1, 0])
    assert abs(np.linalg.norm(normal) - 1) < 1e-5 and abs(normal[1]) < 1e-6
    basis = np.stack([np.cross(up, normal), up, normal], axis=1)
    size = np.array([spec["width"], spec["height"], spec["length"]])
    center = up * spec["height"] * 0.5

    def hits(tris):
        aligned = (tris - base) @ basis
        return tris[solid_hits(aligned, center, size)]

    ok = True
    pose = {}
    if spec.get("driver"):
        pose[spec["driver"]] = spec["open"]
        # Some gates (e.g. Poppy Keep) ship raised for a clear default route.
        # Exercise the documented closed position as well as the open one.
        shut = {spec["driver"]: spec.get("closed", 0)}
        if not any(len(hits(part)) for part in a.posed_parts(shut).values()):
            print("Missing closed door", a.entry["id"], key)
            ok = False
    for other in spec.get("also_open", []):
        paired = a.entry["passages"][other]
        pose[paired["driver"]] = paired["open"]
    for label, mesh in a.posed_parts(pose).items():
        inside = hits(mesh)
        if len(inside):
            print(
                "Obstruction",
                a.entry["id"],
                key,
                label,
                len(inside),
                inside[0].round(3).tolist(),
            )
            ok = False
    return ok


def stair_path(a, flight):
    """Probe for a supporting tread plus headroom. Sample across landings
    too, so an isolated landing cannot pass by itself."""
    tris = a.geom()
    mesh = tree(tris)
    locations = np.array(flight["points"])
    low, high = tris.min(1), tris.max(1)
    n = 0

    def inspect(p):
        nonlocal n
        n += 1
        hit = mesh.ray_cast(p + [0, 0.07, 0], (0, -1, 0), 0.095)
        if hit[0] is None or abs(hit[3] - 0.07) > 0.005:
            raise AssertionError((a.entry["name"], "unsupported step", p, hit[3]))
        center = p + [0, 1.115, 0]
        dim = np.array([0.64, 1.79, 0.64])
        local = tris[
            ((low <= center + dim * 0.5) & (high >= center - dim * 0.5)).all(1)
        ]
        indices = solid_hits(local, center, dim)
        if len(indices):
            raise AssertionError(
                (a.entry["name"], "headroom", p, local[indices[0]].round(3))
            )

    previous = None
    for k, p in enumerate(locations):
        inspect(p)
        if previous is not None:
            delta = p - previous
            if abs(delta[1]) > 0.0001:
                assert abs(abs(delta[1]) - flight["riser"]) < 0.0001
            else:
                for j in (0.25, 0.5, 0.75):
                    inspect(previous + j * delta)
        previous = p
    print(a.entry["name"], n, "stair support and headroom samples")
    return n


def ramp_path(a, spec):
    bottom = a.anchors[spec["foot"]]
    top = a.anchors[spec["head"]]
    delta = top - bottom
    direction = delta.copy()
    direction[1] = 0
    grade = delta[1] / np.linalg.norm(direction)
    left = np.cross([0, 1, 0], direction / np.linalg.norm(direction))
    tris = a.geom()
    mesh = tree(tris)
    low, high = tris.min(1), tris.max(1)
    up = np.array([0, 1, 0])
    n = 0
    for t in np.linspace(0.002, 0.998, 81):
        p = bottom + t * delta
        for dx in (-0.41, 0, 0.41):
            point = p + left * (spec["width"] * dx)
            hit = mesh.ray_cast(point + 0.053 * up, -up, 0.076)
            assert hit[0] is not None and abs(hit[3] - 0.053) < 0.006, (
                a.entry["name"],
                point,
                hit[3],
            )
            n += 1
        center = p + up * 1.089
        dim = np.array([0.891, 1.874, 0.891])
        local = tris[
            ((low <= center + dim * 0.5) & (high >= center - dim * 0.5)).all(1)
        ]
        assert not len(solid_hits(local, center, dim)), (
            a.entry["name"],
            "blocked ramp",
            p,
        )
    print(a.entry["name"], n, "ramp samples, grade", round(grade * 100, 2), "%")


def check():
    records = models()
    picks = (
        sorted(int(x) for x in sys.argv[sys.argv.index("--ids") + 1].split(","))
        if "--ids" in sys.argv
        else sorted(records)
    )
    checked = Counter()
    failed = []
    for n in picks:
        r = records[n]
        if "passages" not in r:
            continue
        a = Assembly(r)
        for flight in r.get("stairs", []):
            stair_path(a, flight)
        for ramp in r.get("ramps", []):
            ramp_path(a, ramp)
        for key, p in r["passages"].items():
            if not test_path(a, key, p):
                failed.append((n, key))
            checked[p["kind"]] += 1
    print("Clear opening tests", dict(checked), "failures", failed)
    assert checked and not failed


if __name__ == "__main__":
    check()
