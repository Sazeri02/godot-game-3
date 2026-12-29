"""Inspect exported landmarks, their loaded stops, mechanisms and through lanes.

Blender 4.3+
    blender -b -t 1 -P authoring/landmark_check.py -- --ids 1271,1280
Tests use Godot metres, actual indexed triangles and markers from the GLBs.
Stops are checked for the selected handoff only. This is a sampled contact
test, separate from a vehicle dynamics simulation.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import Assembly, Clearances, models, rot, np, tree, math
from driveways import loaded
from clearance import overlap
from freight_check import sample_translations


def cycle_pose(record, t):
    pose = {}
    for name, cycle in record.get("site_cycle", {}).items():
        value = cycle.get("start", 0)
        if "wave" in cycle:
            v = math.sin(math.tau * (t * cycle["speed"] + cycle.get("phase", 0)))
            if "snap" in cycle:
                v = max(-1, min(1, v * cycle["snap"]))
                v = v * (1.5 - 0.5 * v * v)
            value += cycle["wave"] * v
        else:
            value += t * cycle["speed"]
        pose[name] = value
    return pose


def transform(mesh, matrix):
    return mesh @ np.asarray(matrix.to_3x3()).T + np.asarray(matrix.translation)


def mount_shape(data, a, pose=None):
    fit = a.entry["receive"]
    car = Assembly(data[fit["default"]])
    mesh = car.geom()
    center = (mesh.max((0, 1)) + mesh.min((0, 1))) * 0.5
    center[1] = mesh[:, :, 1].min()
    if "rail_stop" in a.entry or fit.get("origin"):
        center *= 0
    if "attach" in fit:
        center = car.anchors[fit["attach"]]
    rise = 0 if "attach" in fit else 0.0009
    if pose:
        mesh = car.posed(pose)
    return (mesh - center) @ rot(fit["yaw"]).T + a.anchors[fit["slot"]] + [0, rise, 0]


def supporting_surface(a):
    e = a.entry
    p = a.anchors[e["receive"]["slot"]]
    floor = tree(a.geom())
    if "attach" in e["receive"]:
        q, n, _, d = floor.ray_cast((p + [0, 0.117, 0]).tolist(), (0, -1, 0), 0.127)
        assert q and 0.068 < d < 0.089, (e["id"], "wire", p, q)
        return
    offsets = [
        (0, 0),
        (-0.072, -0.037),
        (0.072, 0.037),
        (0.059, -0.061),
        (-0.059, 0.061),
    ]
    if e.get("rail_stop"):
        offsets = (
            [(0, -0.7235), (0, 0.7235)]
            if abs(e["receive"]["yaw"]) == 90
            else [(-0.7235, 0), (0.7235, 0)]
        )
    good = 0
    for x, z in offsets:
        loc, n, _, dist = floor.ray_cast(
            (p + [x, 0.041, z]).tolist(), (0, -1, 0), 0.061
        )
        if loc and n.y > 0.78 and abs(dist - 0.041) < 0.002:
            good += 1
    assert good >= 2, (e["id"], p, "unsupported stop", good)


def railway(data, a, free):
    """Move both the tram and local train over the platform axis."""
    e = a.entry
    assert abs(e["rail_spacing"] - 1.447) < 0.000001
    course = e["courses"]["Main"]
    for key in [course["start"], course["end"]]:
        assert e["links"][key]["mode"] == "rail"
    origin = a.anchors[e["rail_stop"]]
    rail_axis = np.array(e["links"][course["start"]]["normal"])
    track = a.geom()
    for k in [336, 1204]:
        car = Assembly(data[k]).geom()
        train = car @ rot(e["receive"]["yaw"]).T + origin + [0, 0.0009, 0]
        half = np.linalg.norm(origin - a.anchors[course["start"]]) + 0.81
        sample_translations(
            free,
            (e["id"], "rail", k),
            train,
            track,
            rail_axis,
            np.linspace(-half, half, 27),
        )
        floor = tree(track)
        for offset in np.linspace(-half + 1, half - 1, 15):
            p = origin + rail_axis * offset
            for s in (-1, 1):
                start = p + [0, 0.05, 0] + s * 0.7235 * np.cross(rail_axis, [0, 1, 0])
                q, n, _, d = floor.ray_cast(start.tolist(), (0, -1, 0), 0.077)
                assert q and n.y > 0.97 and abs(d - 0.05) < 0.0012, (
                    e["id"],
                    "gauge",
                    offset,
                    s,
                )


def fit_lane(a, truck, free):
    e = a.entry
    slot = e["landmark_lane"]
    spec = e["passages"][slot]
    p = a.anchors[slot]
    q = a.anchors["Exit"]
    assert np.allclose((q - p)[:2], 0) and q[2] < p[2]
    pose = {spec["driver"]: spec["open"]} if "driver" in spec else {}
    gate = a.posed(pose)
    # Extruded rectangle tests the entire tagged aperture, including the
    # space between the finite car samples below.
    width = spec["width"]
    height = spec["height"]
    loss = overlap(gate - [p[0], p[1], 0], width, 0.027, height)
    if len(loss):
        free.issues[(e["id"], "opening")] += 1
        print("Opening obstruction", e["id"], len(loss), loss[:1].round(4), flush=True)
    for sign in (-1, 1):
        body = truck * [sign, 1, sign] + [p[0], p[1] + 0.0021, 0]
        sample_translations(
            free,
            (e["id"], "cake lane", sign),
            body,
            gate,
            np.array([0, 0, 1]),
            np.linspace(q[2] - 3.3, p[2] + 3.3, 53),
        )
    # Check the oriented box proxies as well, using a minimum vehicle profile.
    top = truck[:, :, 1].max() + 0.081
    half = truck[:, :, 0].max() + 0.041
    for wall in e["site_boxes"]:
        c = np.array(wall["p"])
        d = np.array(wall["size"]) * 0.5
        theta = math.radians(wall.get("yaw", 0))
        edge = abs(math.cos(theta)) * d[0] + abs(math.sin(theta)) * d[2]
        if wall["part"] == spec.get("driver"):
            motion = e["motion"][wall["part"]]
            assert motion["axis"] == "y" and motion["action"] == "slide"
            c[1] += spec["open"]
        assert (
            c[1] - d[1] > p[1] + top
            or c[1] + d[1] < p[1] + 0.02
            or abs(c[0] - p[0]) > edge + half
        ), (e["id"], "proxy", wall)


def fit_one(data, ident, truck, free):
    a = Assembly(data[ident])
    e = a.entry
    assert all(k in a.anchors for k in ("Arrival", "Entry"))
    assert len(e["site_boxes"]) > 0 and e["district"] == e["family"]
    for item in e["site_boxes"]:
        assert min(item["size"]) > 0.001 and (
            item["part"] == "Hull" or item["part"] in e["pivots"]
        )
    pose0 = (
        truck @ rot(e.get("arrival_yaw", 0)).T + a.anchors["Arrival"] + [0, 0.0021, 0]
    )
    free.pair((ident, "pickup"), "rest", tree(a.geom()), tree(pose0), pose0)
    if "landmark_lane" in e:
        fit_lane(a, truck, free)
    if "rail_stop" in e:
        railway(data, a, free)
    if e.get("jump_course"):
        from road_check import RoadCheck

        ramp = RoadCheck(data)
        ramp.run(e)
        print("Ski jump checks", dict(ramp.stats), flush=True)
        assert not ramp.failures, ramp.failures
        launch = (
            truck @ rot(e["launch"]["yaw"]).T
            + a.anchors[e["launch"]["slot"]]
            + [0, 0.0021, 0]
        )
        free.pair((ident, "jump"), "launch", tree(a.geom()), tree(launch), launch)
    target = None
    if "receive" in e:
        target = mount_shape(data, a)
        supporting_surface(a)
        free.pair(
            (ident, "handoff", e["receive"]["default"]),
            "rest",
            tree(a.geom()),
            tree(target),
            target,
        )
    if ident in [1277, 1295, 1300]:
        berth = tree(a.geom())
        car = Assembly(data[e["receive"]["default"]])
        for u in np.linspace(0, 1, 11):
            if ident == 1295:
                pose = {
                    key: (-0.589 if key.startswith("Valley") else 0.589) * u
                    for key in ("Valley_L", "Valley_R", "Uphill_L", "Uphill_R")
                }
                pose.update(Carrier_L=360 * u, Carrier_R=360 * u)
            elif ident == 1300:
                pose = {"Rotor": 360 * u, "TailRotor": 340 * u}
            else:
                pose = {
                    key: min(car.values(key))
                    + (max(car.values(key)) - min(car.values(key))) * u
                    for key in car.entry.get("motion", {})
                }
            assert pose, (ident, "V4 vehicle required")
            mesh = mount_shape(data, a, pose)
            free.pair((ident, "boarding"), round(u, 2), berth, tree(mesh), mesh)
    moving = set(e.get("motion", {})) | {r["cable"] for r in e.get("falls", [])}
    if not moving:
        return
    fixed = tree(a.geom(skip=moving))
    samples = [cycle_pose(e, t) for t in np.linspace(0, 53.09, 17)]
    if ident == 1274:
        samples.extend({"Wheel": v} for v in np.linspace(0, 355, 72))
    if "landmark_lane" in e:
        spec = e["passages"][e["landmark_lane"]]
        if "driver" in spec:
            key = spec["driver"]
            samples.extend({key: v} for v in a.values(key, 21))
    if e.get("launch_stack"):
        samples.extend({e["launch_stack"]: v} for v in a.values(e["launch_stack"], 32))
    if ident == 1280:
        samples.extend({"Lift": v} for v in a.values("Lift", 24))
    if (
        not e.get("site_cycle")
        and not e.get("landmark_lane")
        and not e.get("launch_stack")
    ):
        samples = [{}]
    for pose in samples:
        transforms = a.transforms(pose)
        bodies = {}
        for k in sorted(moving):
            shape = a.geom(k)
            if len(shape):
                bodies[k] = transform(shape, transforms[k])
        level = (ident, {k: round(v, 3) for k, v in pose.items()})
        if ident == 1274:
            for k in range(12):
                assert np.allclose(
                    np.asarray(transforms[f"Seat{k}"].to_3x3()), np.eye(3), atol=0.00001
                )
        if target is not None:
            slot = e["receive"]["slot"]
            bodies["Delivery"] = transform(target, transforms["Mount_" + slot])
        # Keep the model number in every reported contact.
        free.check(level, {(ident, k): v for k, v in bodies.items()}, fixed)


if __name__ == "__main__":
    data = models()
    selection = range(1270, 1325)
    if "--ids" in sys.argv:
        selection = list(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
    free = Clearances()
    truck = loaded(data)
    for i in selection:
        fit_one(data, i, truck, free)
        print(i, data[i]["name"], free.count, "checks so far", flush=True)
    free.finish(f"{len(selection)} landmarks")
