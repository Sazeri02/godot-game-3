"""Confirm pickable fruit releases and simple trunk colliders on final geometry."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import *


def orchard(data):
    issues = []
    checks = 0
    for i in range(737, 741):
        spec = data[i].get("harvest")
        if not spec:
            continue
        plant = Assembly(data[i])
        pos = plant.anchors["Harvest"]
        fruit = plant.geom(spec["node"])
        hull = plant.geom("Hull")
        assert np.linalg.norm(plant.points[spec["node"]] - pos) < 0.00001
        bvh = tree(hull)
        last = False
        for s in np.r_[0, np.arange(0.037, pos[1] - 0.21, 0.017)]:
            hit = tree(fruit - [0, s, 0]).overlap(bvh)
            if s == 0:
                assert hit, (i, "detached")
                print(i, "fruit at", pos, "attachment triangles", len(hit))
                continue
            checks += 1
            if hit:
                if not last:
                    print("Contact", i, round(s, 4), hull[hit[0][1]].mean(0).round(4))
                    issues.append((i, s))
            last = bool(hit)
    assert not issues, issues
    print("Clear travel from limb to ground", checks)


def parachute(data):
    spec = data[785].get("seed")
    if not spec:
        return
    flower = Assembly(data[785])
    pos = flower.anchors["Seed"]
    assert np.linalg.norm(pos - flower.points[spec["node"]]) < 0.0001
    head = flower.geom("Hull")
    body = tree(head)
    a = flower.geom(spec["node"])
    assert body.overlap(tree(a))
    for t in np.arange(0.023, 0.263, 0.002):
        hit = tree(a + np.array(spec["direction"]) * t).overlap(body)
        if hit:
            print("seed overlap at", t, head[hit[0][1]].mean(0))
            raise ValueError("Seed does not lift clear")
    print("Dandelion seed checked at 120 lift heights")


def wood(data):
    checked = 0
    for i in range(730, 860):
        row = data[i]
        if not row.get("limbs"):
            continue
        assert row["minimum"][1] <= 0.013 < row["maximum"][1], i
        model = Assembly(row)
        body = tree(model.geom())
        for p, q, r in row["limbs"]:
            p, q = map(np.array, (p, q))
            assert 0.01 < r < 4 and np.linalg.norm(p - q) > 0.001, (i, p, q, r)
            for t in (0.062, 0.333, 0.681, 0.934):
                pos = p + (q - p) * t
                dist = body.find_nearest(pos.tolist())[3]
                assert dist <= r * 1.72 + 0.038, (i, p, q, round(r, 3), round(dist, 3))
                checked += 1
        if i in (741, 754):
            pos = model.anchors["Swing" if i == 741 else "Perch"]
            near = body.find_nearest(pos.tolist())
            assert near[3] < 0.008, (i, pos, near[3])
    print("Solid stem samples", checked)


def solids(data):
    count = vertices = landings = 0
    for i in range(730, 860):
        entry = data[i]
        if not entry.get("solids"):
            continue
        assembly = Assembly(entry)
        body = tree(assembly.geom())
        for pts in entry["solids"]:
            count += 1
            cloud = np.array(pts)
            assert cloud.shape[1] == 3 and len(cloud) >= 4
            assert np.linalg.matrix_rank(cloud - cloud[0], tol=0.0001) == 3
            vertices += len(pts)
            off = max([body.find_nearest(p)[3] for p in pts])
            assert off < 0.002, (i, "hull error", off)
        for key, r in entry.get("steps", []):
            p = assembly.anchors[key]
            for d in np.linspace(0, 2 * math.pi, 24, endpoint=False):
                q = p + [math.cos(d) * r, 0.08, math.sin(d) * r]
                hit, n, idx, dist = body.ray_cast(q.tolist(), [0, -1, 0], 0.2)
                assert hit is not None and abs(dist - 0.08) < 0.0001 and n.y > 0.999, (
                    i,
                    key,
                    d,
                    hit,
                    n,
                    dist,
                )
                landings += 1
    print(
        "Convex terrain pieces", count, "points", vertices, "landing probes", landings
    )


def tunnel(data):
    trunk = data[838]
    if not trunk.get("bore_radius"):
        return
    shell = Assembly(trunk)
    p = shell.anchors["TunnelIn"]
    q = shell.anchors["TunnelOut"]
    assert np.allclose((p + q) / 2, shell.anchors["Tunnel"])
    body = tree(shell.geom())
    d = (q - p) / np.linalg.norm(q - p)
    checks = 0
    for a in np.linspace(0, math.tau, 64, endpoint=False):
        along = np.array([0, math.cos(a), math.sin(a)])
        for r in np.linspace(0, trunk["bore_radius"], 9):
            for start, ray in ((p, d), (q, -d)):
                hit = body.ray_cast(
                    start - ray * 0.3 + r * along, ray, np.linalg.norm(q - p) + 0.6
                )[0]
                assert hit is None, (a, r, hit)
                checks += 1
        for t in (0.02, 0.32, 0.5, 0.79, 0.98):
            hit, _, _, length = body.ray_cast(p + (q - p) * t, along, 1.3)
            assert hit and length > trunk["bore_radius"], (a, t, length)
            checks += 1
    print("Open tunnel and bark lining", checks)


def rolling(data):
    row = data[845]
    if not row.get("tread"):
        return
    bush = Assembly(row)
    p = bush.points["Roll"]
    assert np.allclose(p, bush.anchors["Center"])
    footprint = np.array(row["tread"])
    shifts = []
    for k in range(721):
        degrees = k * 0.5
        t = math.radians(degrees)
        dy = -(footprint @ np.array([math.cos(t), -math.sin(t)])).min() - p[1]
        low = bush.transformed("Roll", degrees)[:, :, 1].min()
        shifts.append(dy)
        assert abs(low + dy) < 0.00006, (degrees, low, dy)
    print(
        "Tumbleweed contacts", len(shifts), "rise", round(max(shifts) - min(shifts), 4)
    )


def relief(data):
    checks = 0
    for asset in (847, 848, 849):
        field = data[asset].get("relief")
        if not field:
            continue
        model = Assembly(data[asset])
        body = tree(model.geom())
        m = field["width"]
        points = np.asarray(field["vertices"])
        if asset == 849:
            shift = model.anchors["RowEnd"] - model.anchors["RowStart"]
            assert np.max(abs(points[::m] + shift - points[m - 1 :: m])) < 1e-6
        for i in range(len(points) // m - 1):
            for j in range(m - 1):
                a = i * m + j
                b = a + 1
                d = a + m
                e = d + 1
                for face in (
                    ((a, b, e), (a, e, d)) if (i + j) % 2 else ((a, b, d), (b, e, d))
                ):
                    ctr = points[list(face)].mean(0)
                    delta = body.find_nearest(ctr)[3]
                    assert delta < 0.00005, (asset, i, j, ctr, delta)
                    checks += 1
    print("Surface triangle centres", checks)


def snow(data):
    entry = data[853]
    if "snowball" not in entry:
        return
    heap = Assembly(entry)
    target = tree(heap.geom("Hull"))
    ball = heap.geom("Snowball")
    assert np.allclose(heap.points["Snowball"], heap.anchors["Snowball"])
    assert tree(ball).overlap(target)
    for y in np.linspace(0.033, 0.859, 101):
        assert not tree(ball + [0, y, 0]).overlap(target), y
    print("Top snowball lifts", 101)


def undergrowth(data):
    from driveways import loaded
    from freight_check import sample_translations
    from clearance import overlap

    free = Clearances()
    truck = loaded(data)
    for i in [771, 822, 823, 825, 829]:
        row = data[i]
        if row.get("revision") != 4:
            continue
        frame = Assembly(row)
        geom = frame.geom()
        abutment = row.get("road_seat")
        if abutment:
            seat = "Shelf" if i == 822 else "Passage"
            road = Assembly(data[abutment[0]])
            R = rot(abutment[1])
            pivot = frame.anchors[seat]
            for key in ("In", "Out"):
                assert np.allclose(
                    frame.anchors[seat + key],
                    road.anchors[key] @ R.T + pivot,
                    atol=0.0001,
                )
            surface = road.geom() @ R.T + pivot
            # The open underside and foundation can be buried in the rock.
            driving = surface[surface[:, :, 1].min(1) > pivot[1] - 0.12]
            free.pair((i, "deck"), 0, tree(driving), tree(geom), geom)
        elif i == 829:
            pivot = frame.anchors["Park"]
            R = rot(0)
        else:
            pivot = frame.anchors["Passage"]
            R = rot(0)
        if row.get("opening"):
            w, h = row["opening"]
            clearance = overlap((geom - pivot) @ R, w, 0.012, h)
            if len(clearance):
                print(i, len(clearance), "opening fouled", clearance[:1])
                free.issues[(i, "opening")] += 1
        extent = np.linspace(-8, 8, 129) if i != 829 else np.linspace(0, 11, 101)
        for sign, angle in [(1, 0), (-1, 180)]:
            v = truck @ rot(angle).T
            sample_translations(free, (i, sign), v @ R.T + pivot, geom, R[:, 2], extent)
    free.finish("Loaded cake pickup and road surface against vegetation and rock")


if __name__ == "__main__":
    data = models()
    orchard(data)
    wood(data)
    parachute(data)
    solids(data)
    tunnel(data)
    rolling(data)
    relief(data)
    snow(data)
    undergrowth(data)
