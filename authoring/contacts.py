"""Find isolated details in a model's authored rest pose using the source shells.
Run in Blender, e.g. -P authoring/contacts.py -- 210-220. This is an artist's aid.
Separate axles, multiple objects on the floor and intentional effects are expected.
"""

from pathlib import Path
import sys, importlib

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collections import defaultdict
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import numpy as np
import clay, argparse
from stations import catalog
from plan import ROOT
from impact import original


class Shell:
    def __init__(self, key, piece, span):
        a, b, u, v, c = span
        self.part = key
        self.color = c
        self.points = piece.v[a:b]
        self.faces = [tuple(i - a for i in p) for p in piece.f[u:v]]
        pts = np.array(self.points)
        self.lo = pts.min(0)
        self.hi = pts.max(0)
        self.area = np.sum(self.hi - self.lo)
        self.tree = None

    def mesh(self):
        if not self.tree:
            self.tree = BVHTree.FromPolygons(self.points, self.faces)
        return self.tree

    def connected(self, other, tol):
        if self.mesh().overlap(other.mesh()):
            return True
        for one, two in [(self, other), (other, self)]:
            lo = two.lo - tol
            hi = two.hi + tol
            for p in one.points:
                if not (
                    lo[0] <= p.x <= hi[0]
                    and lo[1] <= p.y <= hi[1]
                    and lo[2] <= p.z <= hi[2]
                ):
                    continue
                if two.mesh().find_nearest(p, tol)[0] is not None:
                    return True
        return False

    def label(self):
        center = (self.lo + self.hi) * 0.5
        return (
            self.part
            + " "
            + self.color
            + " "
            + " ".join(str(round(float(i), 3)) for i in center)
        )


def disjoint(asset, epsilon=None, where=False, ground=None):
    shells = [Shell(k, p, a) for k, p in asset.parts.items() for a in p.shells]
    lo = np.array([s.lo for s in shells])
    hi = np.array([s.hi for s in shells])
    scale = (hi.max(0) - lo.min(0)).max()
    tol = epsilon if epsilon is not None else max(0.0004, min(0.005, 0.0018 * scale))
    floor = (lo.min(0)[2] if ground is None else ground) + tol
    group = list(range(len(shells)))

    def root(i):
        while i != group[i]:
            group[i] = group[group[i]]
            i = group[i]
        return i

    # Mark surfaces meeting other shells. Work from the largest piece down,
    # skipping narrow phase for pairs already linked through an intermediate.
    order = sorted(range(len(shells)), key=lambda j: -shells[j].area)
    for n, i in enumerate(order):
        candidates = set(
            np.flatnonzero(np.all((lo[i] - tol <= hi) & (hi[i] + tol >= lo), axis=1))
        )
        for j in order[:n]:
            if j not in candidates or root(i) == root(j):
                continue
            if shells[i].connected(shells[j], tol):
                group[root(i)] = root(j)
    by = defaultdict(list)
    for i in order:
        by[root(i)].append(shells[i])
    bundles = sorted(by.values(), key=lambda b: -sum(s.area for s in b))
    if where:
        for group0 in bundles[1:]:
            if min(o.lo[2] for o in group0) <= floor:
                continue
            other = [s for s in shells if s not in group0]
            verts = []
            faces = []
            for ob in other:
                k = len(verts)
                faces.extend(tuple(j + k for j in f) for f in ob.faces)
                verts.extend(ob.points)
            world = BVHTree.FromPolygons(verts, faces)
            dist = 1000
            for s in group0:
                for v in s.points:
                    q, normal, idx, gap = world.find_nearest(v, dist)
                    if q is not None and gap < dist:
                        dist = gap
                        pair = (np.array(v), np.array(q))
            p, q = pair
            print(
                "  ",
                len(group0),
                group0[0].label(),
                "near",
                p.round(3),
                "gap",
                int(round(dist * 1000)),
                "mm",
                np.round(q - p, 3),
                flush=True,
            )
    return [
        (len(b), b[0].label()) for b in bundles[1:] if min(o.lo[2] for o in b) > floor
    ]


def source_model(item):
    ident = item["id"]
    asset = clay.reset(ident, 4)
    fn, i, slug = original(ident)
    key = item["book"]
    if (ROOT / "authoring/review" / (key + ".py")).exists():
        review = importlib.import_module("review." + key)
        if hasattr(review, "build"):
            review.build(ident, item["family"], i, slug, fn)
        else:
            fn(i, slug)
        review.finish(ident, item["family"], i, slug)
    else:
        fn(i, slug)
    return asset


if __name__ == "__main__":
    db = catalog()
    p = argparse.ArgumentParser()
    p.add_argument("spans", nargs="+")
    p.add_argument("--epsilon", type=float)
    p.add_argument("--where", action="store_true")
    p.add_argument(
        "--ground",
        type=float,
        help="Ignore groups that reach this local Z, e.g. zero for plants with buried roots",
    )
    p.add_argument("--max", type=int, default=8)
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    for span in args.spans:
        a, *b = map(int, span.split("-"))
        for ident in range(a, b[0] + 1 if b else a + 1):
            item = db[ident]
            asset = source_model(item)
            print("Model", ident, flush=True) if args.where else None
            unlinked = disjoint(asset, args.epsilon, args.where, args.ground)
            print(
                ident,
                item["name"],
                len(unlinked),
                unlinked[: args.max] if unlinked else "",
                flush=True,
            )
