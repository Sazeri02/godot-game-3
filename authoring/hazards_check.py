"""Verify machinery clearances from exported GLBs, in Godot metres.

blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/hazards_check.py
Optionally append -- --draft .scratch/fitting or -- --ids 1219,1237.

These are swept triangle tests at discrete poses. They don't model local
material compliance, rigid-body contacts or asynchronous controller input.
"""

from pathlib import Path
import sys
import math
from itertools import combinations
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import Assembly, Clearances, moved, rot, tree, models, np
from clearance import overlap

# Deliberately seated flexible elements. Their transforms and attachments
# are exercised in the Godot check. Keep their solid siblings in these tests.
SOFT = {
    1214: ("PumpPlunger",),  # pin and hydraulic ram enter their sockets
    1219: ("Lift", "Return"),
    1221: ("Hoist",),
    1232: ("LiftCable", "Return"),
    1244: ("Vortex", "Gust"),  # translucent wind ribbons
    1246: ("Fountain", "Bead"),  # water spray
    1249: ("FloatLine",),
    1255: ("Popcorn",),  # particles staged in the mouth of the barrel
    1258: ("Return",),
    1260: ("Spring",),
}


def belt(distance, length, radius):
    """Arc length over two straight runs and two half turns."""
    d = distance % (2 * length + math.tau * radius)
    if d < length:
        return np.array((0, radius, length * 0.5 - d)), 0.0
    d -= length
    if d < math.pi * radius:
        a = d / radius
        return (
            np.array((0, radius * math.cos(a), -length * 0.5 - radius * math.sin(a))),
            -a,
        )
    d -= math.pi * radius
    if d < length:
        return np.array((0, -radius, d - length * 0.5)), -math.pi
    a = (d - length) / radius
    return (
        np.array((0, -radius * math.cos(a), length * 0.5 + radius * math.sin(a))),
        -math.pi - a,
    )


def sample(assembly, t):
    """Travel the full stroke. Nested drives and counterturns follow their driver."""
    entry = assembly.entry
    h = entry["hazard"]
    values = {}
    for key, m in h["moves"].items():
        u = t
        if m["style"] == "stopper":
            u = min(t * 4, 1)
        if m["style"] == "chute":
            u = max(0, (t - 0.25) / 0.75)
            q = u * m["on"]
            c = h["logs"][key]
            values[c["vertical"]] = -min(
                q * c["slope"] + max(0, q - c["lip"]) ** 2 * 1.024, c["drop"]
            )
        if m["style"] == "roll":
            u = t * 4.537
        values[key] = m["off"] + (m["on"] - m["off"]) * u
    for key in ("FrontBogie", "RearBogie"):
        if key in assembly.points:
            a, b = entry["motion"][key]["range"]
            values[key] = a + (b - a) * (t if key == "FrontBogie" else 1 - t)
    parts = assembly.posed_parts(values)
    if "belt" in h:
        b = h["belt"]
        length, radius = b["length"], b["radius"]
        base = rot(math.degrees(b["tilt"]), "x")
        travel = math.radians(values[b.get("driver", "FeedRoller0")]) * radius
        for j, key in enumerate(b["names"]):
            d = (j + b["phase"]) * (length * 2 + math.tau * radius) / len(b["names"])
            origin, angle = belt(d, length, radius)
            assert (
                np.linalg.norm(assembly.points[key] - b["center"] - base @ origin)
                < 0.00001
            ), (entry["id"], key)
            pos, q = belt(d - travel, length, radius)
            parts[key] = moved(
                parts[key],
                assembly.points[key],
                rot(math.degrees(q - angle), "x"),
                base @ (pos - origin),
            )
    if entry["id"] == 1239:
        for key in ("Loose0", "Loose1", "Loose2"):
            parts[key][:, :, 2] += math.radians(values[key]) * 0.166
    return parts


def verify_passage(a, truck, cake):
    """Allow the specified load, both mirrors, and 55 mm each side."""
    ident = a.entry["id"]
    lane = 1.1995 if ident == 1223 else 0.0
    width = truck["size"][0] + 0.110
    height = (
        max(truck["maximum"][1], truck["anchors"]["Deck"][1] + cake["size"][1]) + 0.051
    )
    plain = a.entry["hazard"]["moves"]
    if ident in [1215, 1221, 1222, 1223, 1224, 1245, 1250]:
        mesh = a.posed({k: m["on"] for k, m in plain.items()})
        assert len(overlap(a.geom() - [lane, 0, 0], width, 0.089, height)), (
            "closed gate did not obstruct",
            ident,
        )
    elif ident in [1216, 1217, 1218, 1219, 1220, 1254, 1269]:
        mesh = a.geom()
    else:
        return False
    hits = overlap(mesh - [lane, 0, 0], width, 0.089, height)
    assert len(hits) == 0, ("open passage", ident, hits[:1].round(3))
    return True


def wheel_rods(a, t):
    pose = {"FrontAxle0": t * 1170}
    frame = a.transforms(pose)
    for k in ("0", "1"):
        for j in range(3):

            def pin(head):
                name = head + "_" + k + "_" + str(j)
                m = frame["Mount_" + name]
                return np.asarray(m.to_3x3()) @ a.anchors[name] + np.asarray(
                    m.translation
                )

            assert np.linalg.norm(pin("Eye") - pin("Pin")) < 0.000005, (k, j, t)


def verify_stock(records, cases):
    cars = [Assembly(records[i]) for i in range(1205, 1214)]
    for a in cars:
        assert abs(a.anchors["RearCoupler"][1] - 0.774) < 0.00001
        # All ordered pairs on level track, including a double-headed train.
        fixed = tree(a.geom())
        for b in cars:
            off = a.anchors["RearCoupler"] - b.anchors["FrontCoupler"]
            pos = b.geom() + off
            cases.pair(
                ("couple", a.entry["id"], b.entry["id"]), 0, fixed, tree(pos), pos
            )
    # The three driving pairs aren't included in the standard bogie gauge test.
    bed = tree(Assembly(records[690]).geom())
    a = cars[0]
    for key in a.points:
        if not key.startswith("Driver_"):
            continue
        for z in np.linspace(-5.711, 5.711, 15):
            tread = a.geom(key) + [0, 0.0004, z - a.points[key][2]]
            cases.pair(("tread", key), z, tree(tread), bed)
            assert bed.overlap(tree(tread - [0, 0.0068, 0])), (
                "driver off rail",
                key,
                z,
            )


def check_seams(a, cases):
    """Neighboring floes can be loaded independently at either end."""
    angles = range(-13, 14, 2)
    previous = {}
    for i in range(9):
        name = "Floater" + str(i)
        current = {angle: tree(a.transformed(name, angle)) for angle in angles}
        for u, left in previous.items():
            for v, right in current.items():
                cases.pair(("ice joint", i), (u, v), left, right)
        previous = current


def run(records, ids):
    checks = Clearances()
    if 1205 in ids:
        verify_stock(records, checks)
    counts = Counter()
    for ident in ids:
        a = Assembly(records[ident])
        assert a.entry["revision"] == 4
        if ident == 1254:
            check_seams(a, checks)
        if verify_passage(a, records[1], records[210]):
            counts["lane"] += 1
        fixed = tree(a.geom("Hull"))
        # Travel all endpoints and intermediate poses, including opposite
        # bogie yaw, raised booms, moving interlocks and rolling particles.
        n = 49 if ident in (1225, 1237, 1254, 1265) else 25
        for t in np.linspace(0, 1, n if a.entry["hazard"]["moves"] else 1):
            if ident == 1205:
                wheel_rods(a, t)
            parts = sample(a, t)
            boxes = {}
            for key, geo in parts.items():
                assert np.isfinite(geo).all(), (ident, key)
                if key.startswith(SOFT.get(ident, ())):
                    continue
                boxes[key] = geo.reshape((-1, 3)).min(0), geo.reshape((-1, 3)).max(0)
            counts["pose"] += 1
            meshes = {"Hull": fixed}
            for k, j in combinations(boxes, 2):
                if ident == 1225 and (
                    k == "Hull"
                    and j.startswith("Cleat")
                    or j == "Hull"
                    and k.startswith("Cleat")
                ):
                    # The rubber lugs run through the backing belt, as designed.
                    continue
                a0, a1 = boxes[k]
                b0, b1 = boxes[j]
                if (a1 < b0).any() or (a0 > b1).any():
                    counts["separated boxes"] += 1
                    continue
                if k not in meshes:
                    meshes[k] = tree(parts[k])
                if j not in meshes:
                    meshes[j] = tree(parts[j])
                checks.pair((ident, k, j), round(t, 3), meshes[k], meshes[j], parts[j])
    print("Book 12", len(ids), "models", dict(counts))
    checks.finish("Simultaneous rigid sweeps, coupled stock and rail tread")


if __name__ == "__main__":
    ids = range(1205, 1270)
    if "--ids" in sys.argv:
        ids = list(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
    run(models(), ids)
