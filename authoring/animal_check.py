"""Independent mesh tests for the wildlife deliveries and the articulated herd."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def cradle(items):
    # Test all corners of the independent pose ranges as well as the breathe cycle.
    a = Assembly(items[1021])
    truck = Assembly(items[1])
    clearance = Clearances()
    target = tree(truck.geom())
    seat = truck.anchors["Deck"] + [0, 0.0006, 0]
    parts = tuple(a.entry["motion"])
    poses = [
        dict(zip(parts, values))
        for values in itertools.product(*(a.values(k, 2) for k in parts))
    ]
    poses.extend(
        {
            "Breathing": 0.012 * (1 - math.cos(u)),
            "Head": math.sin(u) * 2,
            "Paw_L": -0.45 * math.sin(u),
            "Paw_R": 0.65 * math.sin(u),
            "Tail": 15 * math.sin(u),
        }
        for u in np.linspace(0, math.tau, 49)
    )
    for pose in [{}] + poses:
        part = a.posed_parts(pose)
        mesh = np.concatenate(list(part.values())) * [-1, 1, -1] + seat
        clearance.pair("Cushion on pickup", pose, target, tree(mesh), mesh)
        if not pose:
            for name in ("Breathing", "Paw_L", "Paw_R"):
                print(
                    name,
                    len(tree(part["Hull"]).overlap(tree(part[name]))),
                    "pad contacts",
                )
            print("Resting height", min(part["Hull"][:, :, 1].flatten()))
    clearance.finish("Sleeping bear")
    for key in (20, 98):
        machine = Assembly(items[key])
        prongs = tree(machine.geom("Lift") if key == 20 else machine.geom())
        # Offset from the blade tops by 0.1 mm to exclude the support plane.
        for dz in np.linspace(1.557, 0, 34):
            fixture = a.geom() + machine.anchors["PalletRoot"] + [0, 0.0001, dz]
            clearance.pair(key, dz, prongs, tree(fixture), fixture)
    clearance.finish("Bear pickup and fork approaches")
    return a


def trailering(items):
    trailer = Assembly(items[86])
    bay = tree(trailer.geom())
    checks = Clearances()
    fits = []
    for k, r in sorted(items.items()):
        if "86" not in r.get("transport", {}) or r["book"] != "animals":
            continue
        a = Assembly(r)
        p = trailer.anchors["Deck"] - a.anchors["Stall"] + [0, 0.0002, 0]
        for pose in [
            dict(Head=h, Tail=t)
            for h, t in itertools.product(a.values("Head", 9), a.values("Tail", 4))
        ]:
            cloud = a.posed(pose) + p
            checks.pair(r["name"], pose, bay, tree(cloud), cloud)
        rest = tree(a.geom() + p)
        for theta in trailer.values("Ramp", 23):
            ramp = trailer.transformed("Ramp", theta)
            checks.pair((k, "Ramp"), theta, rest, tree(ramp), ramp)
        fits.append(k)
    print("Stalls", fits)
    checks.finish("Horse trailer and ramp")


def freight(items):
    checks = Clearances()
    for k in range(1020, 1065):
        r = items.get(k, {})
        if r.get("removable"):
            a = Assembly(r)
            keys = r["removable"]
            fixed = tree(a.geom(skip=keys))
            for u in np.linspace(0, 1, 65):
                moving = {
                    key: a.transformed(key, r["motion"][key]["range"][1] * u)
                    for key in keys
                }
                checks.check((k, u), moving, fixed)
    checks.finish("Removable loads")


def trunk(items):
    a = Assembly(items[1040])
    checks = Clearances()
    legs = tree(a.geom("Hull", *(name for name in a.points if "Front_" in name)))
    floor = 8
    for head in a.values("Head", 5):
        fixed = a.posed_parts({"Head": head})
        tusks = tree(np.concatenate([fixed["Tusk_L"], fixed["Tusk_R"]]))
        for p, t in itertools.product(a.values("Trunk", 9), a.values("Curl", 7)):
            pose = {"Head": head, "Trunk": p, "Curl": t}
            parts = a.posed_parts(pose)
            whole = np.concatenate([parts["Trunk"], parts["Curl"]])
            moving = tree(whole)
            checks.pair("Tusks", pose, tusks, moving, whole)
            checks.pair("Front", pose, legs, moving, whole)
            floor = min(floor, whole[:, :, 1].min())
    print("Lowest trunk point", round(float(floor), 4))
    assert floor > 0.005
    checks.finish("Elephant")


def browse(items):
    a = Assembly(items[1041])
    checks = Clearances()
    fixed = tree(a.geom("Hull", "Front_L", "Front_R"))
    for neck, head in itertools.product(a.values("Neck", 23), a.values("Head", 13)):
        pose = dict(Neck=neck, Head=head)
        bits = a.posed_parts(pose)
        crown = np.concatenate([bits[k] for k in ("Head", "Ear_L", "Ear_R", "Eyes")])
        checks.pair("Head", pose, fixed, tree(crown), crown)
        if not tree(bits["Head"]).overlap(tree(bits["Neck"])):
            raise ValueError(("Detached head", pose))
        if not fixed.overlap(tree(bits["Neck"])):
            raise ValueError(("Detached shoulder", pose))
    checks.finish("Giraffe")


def leaps(items):
    a = Assembly(items[1044])
    cfg = a.entry["hop"]
    for t in np.linspace(0, 1, 97):
        lift = 4 * t * (1 - t)
        pitch = cfg["pitch"] * lift * lift
        pose = {
            "Haunch_L": pitch,
            "Haunch_R": pitch,
            "Heel_L": -0.63 * pitch,
            "Heel_R": -0.63 * pitch,
            "Tail": 0.62 * pitch,
        }
        h = a.posed(pose)[:, :, 1].min() + cfg["height"] * lift
        if h < -0.00002 or lift == 0 and abs(h) > 0.00002:
            raise ValueError(("Roo", h, t))
    print("Kangaroo 97 launch, flight and landing poses")


def jaws(items):
    a = Assembly(items[1045])
    checks = Clearances()
    top = tree(a.geom("Maxilla"))
    floor = 10.0
    for v in a.values("Jaw", 73):
        jaw = a.transformed("Jaw", v)
        floor = min(floor, jaw[:, :, 1].min())
        checks.pair("Crocodile", v, top, tree(jaw), jaw)
    print("Lowest jaw height", round(float(floor), 5))
    assert floor > 0.002
    checks.finish("Jaw sweep")


def aquarium(items):
    """Fit any subset of comet fish at the original three pivots."""
    fish = Assembly(items[1050])
    cfg = fish.entry["tank"]
    case = Assembly(items[cfg["id"]])
    water = case.entry["liquid"]
    walls = tree(case.geom("Hull", "Harness"))
    checks = Clearances()
    school = [tree(case.geom(f"Goldfish_{j+1}", f"Tail_{j+1}")) for j in range(3)]
    slope = water["max_rise"] * 2 / np.array(water["dimensions"])
    min_gap = [1000] * 3
    # Each configuration sweeps the whole body through the aquarium's
    # yaw range plus two fin beats. Test the maximum legal tilt in both axes.
    for t in np.linspace(0, 1, 57):
        pose = {
            name: bias + amp * math.sin(math.tau * (freq * t * 2 + offset))
            for name, (amp, freq, offset, bias) in fish.entry["rhythm"].items()
        }
        geo = fish.posed(pose)
        test = {}
        for j, (angle, scale) in enumerate(zip(cfg["angles"], cfg["scales"])):
            label = f"Goldfish_{j+1}"
            yaw = 1.5 + 14.5 * math.sin(t * math.tau)
            tris = geo @ rot(angle + yaw, "y").T * scale + case.points[label]
            surface = water["surface_y"] - np.max(
                np.abs(tris[:, :, [0, 2]]) * slope, axis=2
            )
            min_gap[j] = min(min_gap[j], np.min(surface - tris[:, :, 1]))
            b = tree(tris)
            checks.pair((label, "glass or decor"), t, walls, b, tris)
            for i, base in enumerate(school):
                if i != j:
                    checks.pair((label, i), t, base, b, tris)
            test[label] = tris
        checks.check(t, test)
    print("Minimum water cover", np.round(min_gap, 4), flush=True)
    if min(min_gap) < 0.001:
        raise ValueError("Fin above tank")
    checks.finish("Goldfish exchanges")


def pinchers(items):
    checks = Clearances()
    for k in (1054, 1055):
        if "Thumb_L" not in items[k]["pivots"]:
            continue
        a = Assembly(items[k])
        for s in ("_L", "_R"):
            key = "Pincer" + s
            fixed = tree(a.geom("Thumb" + s))
            for t in a.values(key, 61):
                jaw = a.transformed(key, t)
                checks.pair((k, key), t, fixed, tree(jaw), jaw)
    checks.finish("Pincer sweeps")


def gestures(items):
    checks = Clearances()
    tests = 0
    issues = []
    for k in range(1020, 1065):
        if "--bat" in sys.argv and k != 1064:
            continue
        r = items[k]
        if not r.get("rhythm"):
            continue
        a = Assembly(r)
        for u in np.linspace(0, 1, 65):
            pose = {
                name: bias + amp * math.sin(math.tau * (rep * u + phase))
                for name, (amp, rep, phase, bias) in r["rhythm"].items()
            }
            bits = a.posed_parts(pose)
            if not r.get("swimmer") and not r.get("airborne"):
                h, key = min((v[:, :, 1].min(), key) for key, v in bits.items())
                if h < -0.00002:
                    issues.append((h, k, key, u))
            if k == 1064:
                # Along the root, the membrane stays seated in the torso
                # throughout the stroke. No wing may strike a swivelling ear.
                for side in ("_L", "_R"):
                    span = tree(bits["Wing" + side])
                    if not span.overlap(tree(bits["Hull"])):
                        raise ValueError("Unseated membrane")
                    for key in ("Ear" + side, "Eyes"):
                        checks.pair(
                            (k, key, side),
                            u,
                            tree(bits[key]),
                            span,
                            bits["Wing" + side],
                        )
            if k == 1052:
                arms = {}
                for i in range(8):
                    key = f"Arm_{i+1}"
                    geo = bits[key]
                    # Adjacent arm bases interlock in the mantle. Test the
                    # independent spans outside the radial webbing.
                    radius = np.linalg.norm(geo[:, :, [0, 2]], axis=2)
                    arms[key] = geo[np.max(radius, axis=1) > 0.391]
                checks.check(u, arms)
            if k == 1043:
                head = tree(np.concatenate([bits["Head"], bits["Eyes"]]))
                for side in ("Arm_L", "Arm_R"):
                    checks.pair((k, side), u, head, tree(bits[side]), bits[side])
            tests += 1
    print(
        tests,
        "gesture poses",
        len(issues),
        "below ground",
        sorted(issues)[:2],
        flush=True,
    )
    checks.finish("Panda, tentacle spans and bat wings")
    if issues:
        raise ValueError("Gesture reaches under floor")


def bat(items):
    a = Assembly(items[1064])
    checks = Clearances()
    for side in ("_L", "_R"):
        key = "Wing" + side
        k = "Ear" + side
        # The shoulder and neck do not share a parent pivot. Factor the
        # two transforms to check independently authored poses.
        w = [(q, tree(a.transformed(key, q))) for q in a.values(key, 17)]
        ear = a.geom(k)
        for head, angle in itertools.product(a.values("Head", 11), a.values(k, 9)):
            bit = a.transformed("Head", head, a.transformed(k, angle, ear))
            b = tree(bit)
            for q, span in w:
                checks.pair(k, (head, angle, q), span, b, bit)
    checks.finish("Independent ear and wing sweep")


def wings(items):
    def eased(a, b, t):
        u = max(0, min(1, (t - a) / (b - a)))
        return u * u * (3 - 2 * u)

    checks = Clearances()
    poses = 0
    for k in range(1060, 1064):
        r = items[k]
        spec = r.get("flight", {})
        if not spec:
            continue
        a = Assembly(r)
        tips = []
        for t in np.linspace(0, 1, 145):
            u = min(1, 4 * t, 4 - 4 * t)
            p = {"Head": math.sin(math.tau * t) * 16}
            reach = eased(0.045, 1, u)
            for s, label in [(-1, "_L"), (1, "_R")]:
                p["Wing" + label] = (
                    s * (8 + spec["beat"] * math.sin(math.tau * t * 4)) * reach
                )
                p["Sweep" + label] = -s * spec["sweep"] * reach
                p["Roll" + label] = s * 90 * eased(0, 0.87, u)
                p["Wrist" + label] = (13 + 5.7 * math.cos(math.tau * t * 4)) * reach
                p["Leg" + label] = u * spec["tuck"]
                p["Hock" + label] = -0.273 * p["Leg" + label]
                p["Ankle" + label] = -0.517 * p["Leg" + label]
            bits = a.posed_parts(p)
            left, right = (
                np.concatenate([bits["Roll" + label], bits["Wrist" + label]])
                for label in ("_L", "_R")
            )
            eyes = tree(bits["Eyes"])
            checks.pair((k, "wings"), t, tree(left), tree(right), right)
            checks.pair((k, "left eye"), t, eyes, tree(left), left)
            checks.pair((k, "right eye"), t, eyes, tree(right), right)
            # The root can overlap the body. The primary tips can't.
            core = tree(np.concatenate([bits["Hull"], bits["Head"]]))
            for geo, label in [(left, "_L"), (right, "_R")]:
                length = abs(
                    a.anchors["Wingtip" + label][2] - a.points["Roll" + label][2]
                )
                end = geo[
                    np.min(
                        np.linalg.norm(geo - a.points["Wing" + label], axis=2), axis=1
                    )
                    > 0.627 * length
                ]
                checks.pair((k, "quills", label), t, core, tree(end), end)
                if u == 0 and geo[:, :, 1].min() < 0:
                    raise ValueError((k, "wing below perch"))
            tips.append((right[:, :, 0].max() - left[:, :, 0].min()))
            poses += 1
        print("Wingspan", k, round(tips[0], 3), "folded", round(max(tips), 3), "open")
    checks.finish(f"Folding and flight ({poses} poses)")


if __name__ == "__main__":
    items = models()
    bat(items)
    if "--ears" in sys.argv:
        raise SystemExit(0)
    if "--gestures" in sys.argv:
        gestures(items)
        raise SystemExit(0)
    wings(items)
    if "--wings" in sys.argv:
        raise SystemExit(0)
    pinchers(items)
    if "--claws" in sys.argv:
        raise SystemExit(0)
    if "tank" in items[1050]:
        aquarium(items)
    if "--tank" in sys.argv:
        raise SystemExit(0)
    if "TailTip" in items[1045].get("motion", {}):
        jaws(items)
    if "hop" in items[1044]:
        leaps(items)
    gestures(items)
    if "--rhythm" in sys.argv:
        raise SystemExit(0)
    if "Breathing" in items[1021].get("motion", {}) and "--skip-bear" not in sys.argv:
        cradle(items)
    if "--wild" not in sys.argv:
        trailering(items)
        freight(items)
    if "Curl" in items[1040].get("motion", {}):
        trunk(items)
    if "Neck" in items[1041].get("motion", {}):
        browse(items)
