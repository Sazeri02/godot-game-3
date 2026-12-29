"""Audit the catalog, independently parsing the GLBs. Requires Python and NumPy.
Use --partial while authoring individual books. No GitHub or DCC calls.
"""

import argparse, hashlib, json, struct
from pathlib import Path
import numpy as np
from plan import ROOT, BOOKS, book


def glb(path):
    buf = path.read_bytes()
    magic, version, total, size, tag = struct.unpack_from("<4sIII4s", buf)
    assert (magic, version, total, tag) == (b"glTF", 2, len(buf), b"JSON"), path
    data = json.loads(buf[20 : 20 + size])
    offset = 28 + size

    def attr(i):
        a = data["accessors"][i]
        view = data["bufferViews"][a["bufferView"]]
        typ = {5123: "<u2", 5125: "<u4", 5126: "<f4"}[a["componentType"]]
        cnt = {"SCALAR": 1, "VEC3": 3, "VEC4": 4}[a["type"]]
        return np.frombuffer(
            buf,
            dtype=typ,
            count=a["count"] * cnt,
            offset=offset + view.get("byteOffset", 0),
        ).reshape(-1, cnt)

    cloud = []
    faces = 0
    flat = 0

    def walk(i, origin):
        nonlocal faces, flat
        node = data["nodes"][i]
        assert not {"rotation", "scale", "matrix"}.intersection(node)
        base = origin + np.array(node.get("translation", [0, 0, 0]))
        if "mesh" in node:
            for p in data["meshes"][node["mesh"]]["primitives"]:
                attrs = p["attributes"]
                pts = attr(attrs["POSITION"]) + base
                nrm = attr(attrs["NORMAL"])
                assert np.isfinite(pts).all() and np.isfinite(nrm).all(), path
                assert np.allclose(np.linalg.norm(nrm, axis=1), 1, atol=0.0001), path
                ix = attr(p["indices"]).reshape(-1, 3)
                tri = pts[ix]
                flat += int(
                    np.count_nonzero(
                        np.linalg.norm(
                            np.cross(tri[:, 2] - tri[:, 0], tri[:, 1] - tri[:, 0]),
                            axis=1,
                        )
                        < 1e-13
                    )
                )
                faces += len(ix)
                cloud.append(pts)
        for j in node.get("children", []):
            walk(j, base)

    walk(0, np.zeros(3))
    pts = np.concatenate(cloud)
    lo = pts.min(0)
    hi = pts.max(0)
    assert (hi > lo).all(), path
    # Ignore names, surface colors, node ordering, translation and rescaling.
    normalised = np.rint((pts - lo) / (hi - lo) * 10000).astype("<i4")
    ordered = normalised[np.lexsort(normalised.T)]
    return (
        faces,
        hi - lo,
        flat,
        hashlib.sha256(ordered.tobytes()).hexdigest(),
        hashlib.sha256(buf).hexdigest(),
    )


def audit(partial=False, only=""):
    sigs = {}
    paths = set()
    sources = set()
    triangles = 0
    degenerate = []
    errors = []
    for key, _, _ in BOOKS:
        if only and only != key:
            continue
        prefix, start, count, title = book(key)
        manifest = ROOT / "game/catalog" / f"{prefix}.json"
        if not manifest.exists() and partial:
            continue
        records = json.loads(manifest.read_text())
        assert [r["id"] for r in records] == list(range(start, start + count)), prefix
        history = [
            json.loads(s)
            for s in (ROOT / "docs/revisions" / f"{prefix}.jsonl")
            .read_text()
            .splitlines()
        ]
        assert len(history) == count
        for r, h in zip(records, history):
            ident = r["id"]
            name = r["name"]
            expected = f"game/art/{prefix}/{r['family']}/{ident:04}_{name}.glb"
            assert (
                r["file"] == expected and h["id"] == ident and h["name"] == name
            ), expected
            assert (ROOT / r["source"]).is_file(), expected
            versions = h["versions"]
            steps = 5 if (ROOT / "authoring/review" / f"{key}.py").is_file() else 4
            assert [v["v"] for v in versions] == list(range(steps)) and len(
                {v["sha256"] for v in versions}
            ) == steps, expected
            if steps == 5:
                assert h["v4"] and all(s.strip() for s in h["v4"]), expected
            assert len({v["tri"] for v in versions[:3]}) == 3 and h["v2"], expected
            path = ROOT / expected
            faces, size, flat, sig, digest = glb(path)
            assert (
                digest == versions[-1]["sha256"]
                and faces == r["triangles"] == versions[-1]["tri"]
            ), expected
            assert np.allclose(size, r["size"], atol=0.00001), expected
            if sig in sigs:
                errors.append(f"Equivalent geometry {expected} and {sigs[sig]}")
            if flat:
                degenerate.append((ident, name, flat))
            paths.add(path)
            sources.add(ROOT / r["source"])
            sigs[sig] = expected
            triangles += faces
        print(prefix, count, "OK", flush=True)
    if not only and not partial:
        assert len(paths) == 1500
        assert paths == set((ROOT / "game/art").rglob("*.glb"))
        assert sources == set((ROOT / "authoring/blends").rglob("*.blend"))
    print(
        len(paths),
        "models",
        len(sigs),
        "unique normalized point sets",
        len(sources),
        "sources",
        triangles,
        "triangles",
    )
    if degenerate:
        print("Zero-area triangles", degenerate)
    if errors or degenerate:
        raise ValueError(errors + degenerate)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--partial", action="store_true")
    p.add_argument("--only", default="")
    a = p.parse_args()
    audit(a.partial, a.only)
