"""Find co-planar surfaces that compete for the same pixels at rest.
Needs C++17, Python and NumPy. This is a visual aid. A same-colour
lap on a beam has less impact than an overlap between two materials.
Positions in the report use Blender XYZ, metres.
"""

from pathlib import Path
from clearance import ROOT, triangles
import argparse, ctypes, tempfile, subprocess
import numpy as np


def library(folder):
    source = Path(__file__).with_suffix(".cpp")
    lib = Path(folder) / "depth_check.so"
    subprocess.run(
        ["c++", "-std=c++17", "-O3", "-shared", "-fPIC", str(source), "-o", str(lib)],
        check=True,
    )
    fn = ctypes.CDLL(str(lib)).depth_ties
    fn.argtypes = [
        ctypes.c_void_p,
        ctypes.c_int,
        ctypes.c_int,
        ctypes.c_double,
        ctypes.c_void_p,
        ctypes.c_int,
    ]
    fn.restype = ctypes.c_int
    return fn


def inspect(tris, fn, w=256, limit=3):
    if not len(tris):
        return 0, [], []
    result = []
    count = []
    sides = ["front", "rear", "right", "left", "top", "under", "corner", "return"]
    for face, eye in zip(
        sides,
        [
            [0, 0, 1],
            [0, 0, -1],
            [1, 0, 0],
            [-1, 0, 0],
            [0, 1, 0],
            [0, -1, 0],
            [0.54, 0.422, 1],
            [-0.88, 0.193, -0.46],
        ],
    ):

        def unit(a):
            return a / np.linalg.norm(a)

        view = unit(eye)
        right = unit(np.cross([0, 1, 0] if not eye[1] in (1, -1) else [0, 0, 1], view))
        up = np.cross(view, right)
        projected = tris @ np.array([right, up, view]).T
        lo = projected.min((0, 1))
        span = float(max((projected.max((0, 1)) - lo)[:2]))
        factor = (w - 3) / span
        coords = np.ascontiguousarray(
            (projected - lo) * factor + [1.449, 1.538, 0], np.float64
        )
        pairs = np.zeros((limit, 3), np.int32)
        total = fn(
            coords.ctypes.data,
            len(coords),
            w,
            0.0000023 * factor,
            pairs.ctypes.data,
            limit,
        )
        count.append(total)
        result.extend((int(n), face, int(i), int(j)) for n, i, j in pairs if n)
    return sum(count), count, sorted(result, reverse=True)


def point(tri):
    x, z, y = tri.mean(0)
    return f"({x:.3f},{-y:.3f},{z:.3f})"


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("files", nargs="+", type=Path)
    p.add_argument("--size", type=int, default=256)
    p.add_argument("--limit", type=int, default=2)
    opt = p.parse_args()
    assert opt.size >= 16 and opt.limit > 0
    with tempfile.TemporaryDirectory() as temp:
        fn = library(temp)
        for source in opt.files:
            for path in sorted(source.rglob("*.glb")) if source.is_dir() else [source]:
                tri = triangles(path, opaque=True)
                total, counts, pairs = inspect(tri, fn, opt.size, opt.limit)
                print(
                    total,
                    path.stem,
                    counts,
                    " ".join(
                        f"{face} {n} {point(tri[i])}/{point(tri[j])}"
                        for n, face, i, j in pairs[: opt.limit]
                    ),
                    flush=True,
                )
