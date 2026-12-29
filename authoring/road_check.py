"""Measure road surfaces and test a loaded pickup on the exported geometry.
In Blender, run -P authoring/road_check.py -- [--ids 625,643,...]. At each
longitudinal sample, use the wheelbase to estimate the chassis transform.
Free travel outside the ends is extrapolated on a tangent. This is a fit
test, not a simulation of the dynamics, shocks or tires.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from driveways import loaded
from rigcheck import *


def unit(x):
    d = np.linalg.norm(x)
    assert d > 1e-7
    return x / d


class Course:
    def __init__(self, rec, track):
        self.key = rec["id"], track
        self.spec = rec["courses"][track]
        self.edges = np.array(self.spec["strip"])
        self.line = self.edges.mean(1)
        spans = np.diff(self.line, axis=0)
        self.lengths = np.linalg.norm(spans, axis=1)
        self.s = np.r_[0, self.lengths.cumsum()]
        self.total = self.s[-1]
        self.widths = np.linalg.norm(self.edges[:, 0] - self.edges[:, 1], axis=1)
        assert min(self.widths) > 1.1 and min(self.lengths) > 0.002, self.key
        # Every cell should have the same winding, with its two edges moving forward.
        for k, d in enumerate(spans):
            a, b = self.edges[k : k + 2]
            assert min((b - a) @ d) > 0, self.key
            for s in a, b:
                assert np.cross(s[1] - s[0], d)[1] > 1e-5, self.key
        for i, key in ((0, "start"), (-1, "end")):
            port = self.spec[key]
            if not port:
                continue
            assert np.linalg.norm(rec["anchors"][port] - self.line[i]) < 3e-5, (
                self.key,
                port,
            )
            assert abs(rec["links"][port]["width"] - self.widths[i]) < 3e-4, (
                self.key,
                port,
                self.widths[i],
            )

    def line_at(self, s):
        i = min(len(self.lengths) - 1, max(0, np.searchsorted(self.s, s) - 1))
        t = (s - self.s[i]) / self.lengths[i]
        edges = self.edges[i] + t * (self.edges[i + 1] - self.edges[i])
        return edges.mean(0), unit(edges[1] - edges[0])

    def point(self, s, x):
        ctr, right = self.line_at(s)
        return ctr + x * right

    def normal(self, s):
        d = self.point(s + 0.05, 0) - self.point(s - 0.05, 0)
        return unit(np.cross(self.line_at(s)[1], d))

    def chassis(self, s, x, sign):
        rear, lateral = self.line_at(s - sign * 1.256)
        front, lateral2 = self.line_at(s + sign * 1.304)
        rear += lateral * x
        front += lateral2 * x
        forward = unit(front - rear)
        up = unit(np.cross(lateral + lateral2, forward * sign))
        right = unit(np.cross(up, forward))
        basis = np.column_stack((right, up, forward))
        return rear + (front - rear) * (1.256 / 2.56), basis


class RoadCheck:
    def __init__(self, data):
        self.data = data
        self.truck = loaded(data)
        self.assembly = Assembly(data[1])
        self.axles = [k for k in data[1]["motion"] if k.startswith("Wheel")]
        self.stats = Counter()
        self.worst = [0, 0]
        self.failures = {}
        self.peaks = {}
        # Exclude only actual wheel meshes from the underbody fit test.
        body = self.truck[len(self.assembly.geom()) :]
        cab = self.assembly.geom(skip=self.axles)
        self.shell = np.concatenate([cab, body])
        self.tree = tree(self.shell)
        self.lo = self.shell.min((0, 1))
        self.hi = self.shell.max((0, 1))
        self.envelope = np.linalg.norm(np.maximum(-self.lo, self.hi))
        print("Body bounds", self.lo.round(4), self.hi.round(4), flush=True)

    def report(self, key, value):
        self.stats["contacts"] += 1
        if key not in self.failures:
            self.failures[key] = value
            print("CHECK", key, value, flush=True)

    def ride(self, course, bvh):
        w = min(course.widths)
        # Check both seam approaches and the full running length, including the wheel lines.
        for s in np.r_[
            0.019, np.arange(0.157, course.total - 0.139, 0.308), course.total - 0.019
        ]:
            center, right = course.line_at(s)
            normal = course.normal(s)
            for x in (
                -w * 0.5 + 0.159,
                -w * 0.359,
                -0.821,
                0,
                0.821,
                w * 0.359,
                w * 0.5 - 0.159,
            ):
                p = center + x * right

                def height(pos):
                    _, _, _, dist = bvh.ray_cast(
                        (pos + normal * 0.165).tolist(), (-normal).tolist(), 0.269
                    )
                    return None if dist is None else 0.165 - dist

                h = height(p)
                self.stats["surface"] += 1
                if h is None:
                    # Open board joints and casting slots may be narrower than a contact patch.
                    fwd = unit(np.cross(normal, right))
                    neighbours = [
                        height(p + v * 0.043) for v in (fwd, -fwd, right, -right)
                    ]
                    hh = [v for v in neighbours if v is not None]
                    if len(hh) < 2:
                        self.report((course.key, "missing surface"), [s, x, p.round(3)])
                        continue
                    h = max(hh)
                    self.stats["narrow joints"] += 1
                if not -0.080 < h < 0.081:
                    self.report(
                        (course.key, "ride height"), [s, x, round(h, 4), p.round(3)]
                    )
                if abs(h) > abs(self.peaks.get(course.key, [0])[0]):
                    self.peaks[course.key] = [
                        round(h, 6),
                        round(s, 4),
                        round(x, 4),
                        p.round(4).tolist(),
                    ]
                self.worst[0] = min(self.worst[0], h)
                self.worst[1] = max(self.worst[1], h)

    def travel(self, course, scene, minimum, maximum, divider):
        w = min(course.widths)
        if course.spec.get("stopped"):
            return
        for sign in (-1, 1):
            for s in np.linspace(
                0.0, course.total, 1 + max(31, math.ceil(course.total / 0.438))
            ):
                x = sign * min(1.357, max(0, (w - 4.5) * 0.941)) if not divider else 0
                origin, basis = course.chassis(s, x, sign)
                # Transform the environment into vehicle space to reuse the same vehicle BVH.
                lo = origin - self.envelope
                hi = origin + self.envelope
                keep = np.all((maximum >= lo) & (minimum <= hi), axis=1)
                tri = (scene[keep] - origin) @ basis
                close = tri[
                    np.all((tri.max(1) > self.lo) & (tri.min(1) < self.hi), axis=1)
                ]
                self.stats["chassis"] += 1
                if len(close):
                    hit = self.tree.overlap(tree(close))
                    if hit:
                        a, b = hit[0]
                        self.report(
                            (course.key, "pickup", sign),
                            [
                                round(s, 3),
                                len(hit),
                                self.shell[a].mean(0).round(3),
                                (close[b] @ basis.T + origin).mean(0).round(3),
                            ],
                        )

    def standing(self, truck):
        free = Clearances()
        fitted = {}
        for mark, stall in truck.entry.get("laybys", {}).items():
            id = stall["vehicle"]
            mesh = self.truck if id == 1 else Assembly(self.data[id]).geom()
            size = np.ptp(mesh, axis=(0, 1))
            assert size[0] < stall["width"] and size[2] < stall["length"], (
                id,
                size,
                stall,
            )
            fitted[mark] = mesh @ rot(stall["degrees"]).T + truck.anchors[mark]
        if fitted:
            free.check(truck.entry["id"], fitted, tree(truck.geom()))
            free.finish("Parked vehicles")
            self.stats["parking"] += free.count

    def run(self, rec):
        truck = Assembly(rec)
        self.standing(truck)
        groups = {}
        for key, spec in rec["courses"].items():
            line = Course(rec, key)
            self.stats["courses"] += 1
            if spec["mode"] != "road":
                continue
            self.stats["roads"] += 1
            pose = spec.get("pose", {})
            signature = tuple(sorted(pose.items()))
            if signature not in groups:
                scene = truck.posed(pose) if pose else truck.geom()
                groups[signature] = (
                    scene,
                    tree(scene),
                    scene.min(axis=1),
                    scene.max(axis=1),
                )
            scene, bvh, lo, hi = groups[signature]
            self.ride(line, bvh)
            if "--surface" not in sys.argv:
                self.travel(line, scene, lo, hi, spec.get("single", False))
        self.stats["assets"] += 1
        if "--verbose" in sys.argv:
            print("TESTED", rec["id"], self.stats["chassis"], flush=True)


def embark(data, test):
    """Mate all three drive surfaces, exercise both approaches on the export."""
    ramp, ferry = Assembly(data[717]), Assembly(data[718])
    offset = ramp.anchors["Out"] - ferry.anchors["Handoff_0"]
    crossing = ramp.entry["courses"]["Main"]["strip"]
    middle = ferry.entry["courses"]["Main"]["strip"] + offset
    far = np.array(crossing)[::-1] * [1, 1, -1] + [0, 0, 2 * offset[2]]
    assert np.allclose(crossing[-1], middle[0]) and np.allclose(middle[-1], far[0])
    course = np.concatenate([crossing, middle[1:], far[1:]]).tolist()
    ref = dict(
        id="Ferry run", courses={"Trip": dict(strip=course, start=None, end=None)}
    )
    trip = Course(ref, "Trip")
    bank = ramp.geom()
    dock = ferry.geom() + offset
    other = bank @ rot(180).T + [0, 0, 2 * offset[2]]
    checks = Clearances()
    checks.check(
        "Mate across open seam",
        dict(
            departure=bank + [0, 0, 0.0003], ship=dock, arrival=other - [0, 0, 0.0003]
        ),
    )
    for k, stall in ferry.entry["laybys"].items():
        truck = (
            test.truck
            if int(stall["vehicle"]) == 1
            else Assembly(data[stall["vehicle"]]).geom()
        )
        car = tree(truck @ rot(stall["degrees"]).T + ferry.anchors[k])
        for part in ("Apron_0", "Apron_1"):
            for v in ferry.values(part, 31):
                checks.pair((k, part), v, car, tree(ferry.transformed(part, v)))
    checks.finish("Approach seams and plates with cars aboard")
    mesh = np.concatenate([bank, dock, other])
    for single in [True, False]:
        test.travel(trip, mesh, mesh.min(1), mesh.max(1), single)
    test.ride(trip, tree(mesh))


if __name__ == "__main__":
    data = models()
    ids = (
        set(map(int, sys.argv[sys.argv.index("--ids") + 1].split(",")))
        if "--ids" in sys.argv
        else set(range(625, 730))
    )
    test = RoadCheck(data)
    for i in sorted(ids):
        if "courses" in data[i]:
            test.run(data[i])
    if {717, 718} <= ids:
        embark(data, test)
    if "--surface" in sys.argv:
        for key, peak in sorted(test.peaks.items(), key=lambda pair: -abs(pair[1][0])):
            print(key, peak)
    print(dict(test.stats), "ride range", np.round(test.worst, 4), "metres")
    assert test.stats["courses"] and not test.failures, list(test.failures)
