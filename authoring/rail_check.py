"""Roll the tram down a straight length of track and test each tread against each rail."""

from pathlib import Path
import sys, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import transform
from rigcheck import models, triangles, tree, np, ROOT, Assembly, Clearances
from road_check import Course, unit


def run(items, ident=336):
    track = items[690]
    car = items[ident]
    r = car["wheel_radius"]
    shape = ROOT / car["file"]
    clearance = tree(triangles(ROOT / track["file"]))
    group = ["Axle_1", "Axle_2"]
    fixed = triangles(shape, skip=group)
    wheels = {n: triangles(shape, include={n}) for n in group}
    assert abs(car["rail_spacing"] - 1.447) < 1e-5
    checks = 0
    for offset in np.linspace(-3.08, 3.08, 25):
        pos = np.array([0, 0.0004, offset])
        assert not tree(fixed + pos).overlap(clearance)
        for k in group:
            wheel = transform(car, k, wheels[k], np.rad2deg(offset / r)) + pos
            assert not tree(wheel).overlap(clearance)
            for s in [-1, 1]:
                tread = wheel[wheel[:, :, 0].mean(1) * s > 0.622]
                hits = tree(tread - [0, 0.0023, 0]).overlap(clearance)
                assert hits, (ident, k, offset, s, "tread misses rail")
                checks += 1
    print(
        ident,
        "on",
        track["id"],
        checks,
        "wheel positions within 2.3 mm, no penetration.",
    )


def railway(data):
    """Compare bogie chords with above-rail obstacles, and check rail head geometry.
    Wheels use their own centreline. This is not an articulated train simulation.
    """
    fleet = {k: Assembly(data[k]) for k in (336, 991, *range(1205, 1215))}
    free = Clearances()
    tests = 0
    for k, unit_car in fleet.items():
        assert abs(data[k]["rail_spacing"] - 1.447) < 0.00001
        unit_car.solids = tree(unit_car.geom())
        unit_car.half = max(
            [abs(v[2]) for n, v in unit_car.points.items() if "Bogie" in n]
            or [max([abs(v[2]) for n, v in unit_car.points.items() if "Axle" in n])]
        )
        unit_car.front = unit_car.geom()[:, :, 2].min()
    for number in range(690, 700):
        base = Assembly(data[number])
        pose = {"Boom_E": 83} if number == 694 else {}
        mesh = base.posed(pose)
        rail = tree(mesh)
        obstacles = mesh[mesh[:, :, 1].max(1) > 0.061]
        for key, spec in base.entry["courses"].items():
            if spec["mode"] != "rail":
                continue
            path = Course(base.entry, key)
            limit = spec.get("limit", path.total)
            for s in np.linspace(0.023, limit - 0.023, 1 + round(limit / 0.059)):
                for x in (-0.7235, 0.7235):
                    p = path.point(s, x)
                    loc, n, _, d = rail.ray_cast(
                        (p + [0, 0.051, 0]).tolist(), (0, -1, 0), 0.124
                    )
                    assert (
                        loc
                        and n.y > 0.91
                        and -0.001 < d - 0.051 < (0.053 if number == 693 else 0.001)
                    ), (number, key, x, s, n, d, p)
                    tests += 1
            if len(obstacles):
                for k, car in fleet.items():
                    end = limit + car.front if spec.get("stopped") else limit + 1.5
                    for s in np.linspace(-1.5, end, 41):
                        a, b = [path.point(s + e * car.half, 0) for e in (-1, 1)]
                        front = unit(b - a)
                        up = np.array([0, 1, 0])
                        basis = np.column_stack((np.cross(front, up), up, -front))
                        block = (obstacles - (a + b) * 0.5) @ basis
                        free.pair(
                            (number, key, k),
                            round(s, 3),
                            car.solids,
                            tree(block),
                            block,
                        )
    print("Track crown samples", tests)
    free.finish("Vehicle bodies on rail courses")
    for track in (690, 694, 697, 698, 699):
        base = Assembly(data[track])
        road = tree(base.geom())
        for k, car in fleet.items():
            for name, p in car.points.items():
                if "Axle" not in name:
                    continue
                wheels = car.geom(name)
                for z in np.linspace(-5.751, 5.751, 17):
                    result = wheels + [0, 0.0004, z - p[2]]
                    free.pair((track, k, name), z, tree(result), road, base.geom())
                    for sig in (-1, 1):
                        tread = result[result[:, :, 0].mean(1) * sig > 0.62]
                        hit = tree(tread - [0, 0.0068, 0]).overlap(road)
                        assert hit, (track, k, name, z, sig, "tread falls short")
    free.finish("Body and axle sweeps")


if __name__ == "__main__":
    data = models()
    run(data)
    railway(data)
