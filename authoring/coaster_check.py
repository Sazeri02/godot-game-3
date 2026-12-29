"""Check the complete offset loop. Headless Blender. Use contact points from the actual tyre meshes."""

from pathlib import Path
import sys, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import transform
from crossfit import tree
from clearance import triangles
from stations import catalog
from plan import ROOT
import numpy as np


def coaster(entry, base):
    stage = entry["file"]
    track = triangles(base / stage, include={"Hull"})
    car = triangles(base / stage, include={"Car"})
    path = tree(track)
    pivot = np.array(entry["pivots"]["Car"])
    angles = entry["drive_ratios"]["Travel"]["Car"]
    span = abs(entry["motion"]["Travel"]["range"][0])
    assert abs(angles * span + 360) < 0.0001
    # Narrow circumferential tread faces. Interpolate across the tyre
    # to include the midline as well as the rounded shoulders.
    rims = []
    for s in [-1, 1]:
        for t in [-1, 1]:
            origin = np.array([s * 0.219, 0.644, t * 0.387 - s * 0.0247 + pivot[2]])
            diff = car - origin
            mask = (
                (np.linalg.norm(diff[:, :, [0, 1]], axis=2).min(axis=1) > 0.106)
                & (np.linalg.norm(diff[:, :, [0, 1]], axis=2).max(axis=1) < 0.113)
                & (np.abs(diff[:, :, 2]).max(axis=1) < 0.055)
            )
            band = car[mask]
            assert len(band) > 12, len(band)
            samples = (band[:, 0] + band[:, 1]) * 0.5
            samples = np.concatenate(
                [
                    samples,
                    (band[:, 0] + band[:, 2]) * 0.5,
                    (band[:, 1] + band[:, 2]) * 0.5,
                ]
            )
            rims.append(samples[samples[:, 1] < 0.574])
    gaps = []
    contacts = []
    for j in range(241):
        dist = -span * j / 240

        def pose(v):
            return transform(
                entry, "Travel", transform(entry, "Car", v, dist * angles), dist
            )

        vehicle = pose(car)
        overlaps = tree(vehicle).overlap(path)
        if overlaps:
            a, b = overlaps[0]
            contacts.append(
                (
                    j,
                    len(overlaps),
                    vehicle[a].mean(axis=0).round(4),
                    track[b].mean(axis=0).round(4),
                )
            )
        for pts in rims:
            gaps.append(min(path.find_nearest(p)[3] for p in pose(pts)))
    print("Coaster 0388", len(contacts), "colliding poses", contacts[:2])
    print(
        len(gaps),
        "wheel gaps in millimetres",
        np.round(np.array([min(gaps), max(gaps)]) * 1000, 3),
    )
    assert not contacts and max(gaps) < 0.007


if __name__ == "__main__":
    base = ROOT
    if "--draft" in sys.argv:
        base = ROOT / sys.argv[sys.argv.index("--draft") + 1]
    entry = next(
        r
        for r in json.loads((base / "game/catalog/03_cargo.json").read_text())
        if r["id"] == 388
    )
    coaster(entry, base)
