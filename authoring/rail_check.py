"""Roll the tram down a straight length of track and test each tread against each rail."""

from pathlib import Path
import sys, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import transform
from crossfit import catalog, triangles, tree, np, ROOT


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


if __name__ == "__main__":
    data = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for row in json.loads((folder / "game/catalog/03_cargo.json").read_text()):
            row["file"] = str(folder / row["file"])
            data[row["id"]] = row
    run(data)
