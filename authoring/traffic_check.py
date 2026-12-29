"""Inspect exported rolling stock with steering, suspension and equipment moving.

Run in Blender after the traffic build. --draft .scratch/fitting opts into an
in-progress book. Restrict a review with --ids 1150,1151.
"""

import sys
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def drive(a, t):
    car = a.entry
    pose = {}
    for key, rad in car.get("roll", {}).items():
        pose[key] = math.degrees(t * 7.61 / rad) % 360
    for key in car.get("traffic", {}).get("steer", []):
        lo, hi = car["motion"][key]["range"]
        pose[key] = lo + t * (hi - lo)
    # Cycle hinged and sliding equipment from parked to deployed.
    followers = set().union(*(f.keys() for f in car.get("drive_ratios", {}).values()))
    for key, joint in car["motion"].items():
        if key in pose or key in followers:
            continue
        limits = joint["range"]
        if limits is None:
            pose[key] = 360 * t
        elif 0 in limits:
            pose[key] = sum(limits) * t
        else:
            pose[key] = limits[0] * (1 - t) + limits[1] * t
    return pose


def endpoints(record):
    """Compare cross-controlled extremes as well as the coordinated action.

    A lifted bucket and a fully curled bucket can meet the cab at different
    heights. A hovering claw needs clearance at both ends of its cable.
    """
    axes = {
        1170: [("Turntable", "Ladder", "Extension")],
        1175: [("Crane_Slew", "Crane_Boom", "Crane_Hook")],
        1177: [("Turntable", "Boom")],
        1182: [("Slew", "DiggerBoom", "DiggerStick", "DiggerBucket")],
        1185: [("Arms", "Bucket")],
        1188: [("Arms", "Bucket"), ("DiggerBoom", "DiggerStick", "DiggerBucket")],
        1189: [("Grapple_Slew", "Grapple_Boom", "Grapple_Hook", "Claw_L")],
        1200: [("SearchPan", "Searchlight")],
    }
    for keys in axes.get(record["id"], []):
        for values in product(*(record["motion"][k]["range"] for k in keys)):
            capture = dict(zip(keys, values))
            if "Claw_L" in capture:
                capture["Claw_R"] = -capture["Claw_L"]
            yield capture


def placement(record, tri):
    """Verify game-space collision dimensions, sockets and reference levels."""
    name = record["id"]
    low = np.array(record["minimum"])
    high = np.array(record["maximum"])
    for body in record["bodies"]:
        p = np.array(body["p"])
        size = np.array(body["size"])
        assert body["part"] == "Hull" or body["part"] in record["pivots"]
        assert np.all(size > 0.005) and np.isfinite(size).all()
        assert np.all(low - 0.021 < p) and np.all(p < high + 0.021), body
        if "basis_columns" in body:
            basis = np.array(body["basis_columns"]).T
            assert np.allclose(np.eye(3), basis.T @ basis, atol=0.000001)
            assert np.linalg.det(basis) > 0.999999
    assert set(record["clearance"]) == set(record["motion"])
    for users in record.get("traffic", {}).values():
        assert set(users) <= set(record["motion"])
    if 1195 <= name <= 1199:
        assert record["waterline"] == 0 and low[1] <= -record["keel"] + 0.0001
        assert abs(record["anchors"]["Wake"][1] - 0.011) < 0.00001
    else:
        assert -0.0001 <= low[1] <= 0.007, (name, low)
    if name == 1203:
        assert np.allclose(record["anchors"]["Wire"], [0, 4.9195, 0])
        for key, r in record["carriers"].items():
            assert np.isclose(record["pivots"][key][1] - r, 4.9645)
    if name == 1204:
        assert np.allclose(record["anchors"]["Wire"], [0, 5.38, -3.51])
        for axle in record["roll"]:
            vertices = tri[axle].reshape((-1, 3))
            foot = vertices[vertices[:, 1] < 0.0001]
            for s in (-1, 1):
                x = s * record["rail_spacing"] * 0.5
                patch = foot[abs(foot[:, 0] - x) < 0.08, 0]
                assert len(patch) and patch.min() < x < patch.max(), (axle, x)


def test(model):
    a = Assembly(model)
    print(model["id"], model["name"], flush=True)
    assert model.get("bodies"), "Collision envelope not supplied"
    assert model.get("revision") == 4
    c = Clearances()
    tri = a.posed_parts({})
    placement(model, tri)
    hull = tree(tri["Hull"])
    for k in tri:
        if k in model.get("roll", {}):
            p = a.points[k]
            ratio = model["roll"][k]
            # Distances across the tyre are measured in Godot Y/Z.
            low = tri[k][:, :, 1].min()
            radius = np.linalg.norm((tri[k] - p)[:, :, 1:], axis=-1).max()
            assert abs(low) < 0.008 and abs(radius - ratio) < 0.011, (
                k,
                low,
                radius,
                ratio,
            )
    for t in np.linspace(0.0, 1.0, 19):
        pose = drive(a, t)
        if pose:
            parts = a.posed_parts(pose)
            moving = {k: v for k, v in parts.items() if k != "Hull"}
            c.check(t, moving, hull)
    for pose in endpoints(model):
        parts = a.posed_parts(pose)
        c.check(pose, {k: v for k, v in parts.items() if k != "Hull"}, hull)
    c.finish("Travel, steering and equipment")
    return c.count


def main():
    records = models()
    ids = range(1150, 1205)
    if "--ids" in sys.argv:
        ids = [int(i) for i in sys.argv[sys.argv.index("--ids") + 1].split(",")]
    total = 0
    failed = []
    for i in ids:
        try:
            total += test(records[i])
        except (AssertionError, ValueError) as exc:
            failed.append(i)
            print(i, str(exc), flush=True)
    if failed:
        raise ValueError(f"Vehicles to inspect: {failed}")
    print("OK", len(ids), "vehicles", total, "comparisons")


if __name__ == "__main__":
    main()
