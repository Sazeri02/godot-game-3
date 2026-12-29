"""Mate 0325 to the rollers on 0087 using the two authored anchors."""

from pathlib import Path
import sys, json

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sequence import transform
from crossfit import catalog, triangles, tree, np, ROOT


def test(data, debug=False):
    carrier = data[87]
    boat = data[325]
    job = boat["transport"]["87"]
    offset = (
        np.array(carrier["anchors"][job["carrier"]]) - boat["anchors"][job["cargo"]]
    )
    rig = triangles(ROOT / carrier["file"], skip={"Winch"})
    winch = triangles(ROOT / carrier["file"], include={"Winch"})
    hull = triangles(ROOT / boat["file"], skip=set(job["stow"])) + offset
    body = tree(rig)
    failed = False

    def paths(fixed, moving):
        clashes = tree(fixed).overlap(tree(moving))
        if clashes and debug:
            print(
                "First locations",
                np.array(
                    [
                        moving[j].mean(0)
                        for _, j in clashes[:: max(1, len(clashes) // 5)]
                    ][:6]
                ).round(3),
            )
        return len(clashes)

    for rise in [
        1.213,
        0.831,
        0.599,
        0.421,
        0.288,
        0.173,
        0.089,
        0.044,
        0.021,
        0.004,
        0,
    ]:
        m = hull + [0, rise, 0]
        count = paths(rig, m)
        print("Lowering from", rise, count, "contacts", flush=True)
        if count:
            failed = True
            if rise == 0 and debug:
                checked = tree(m)
                for a, b in body.overlap(checked)[:4]:
                    print("Bunk", rig[a].round(3), "Keel", m[b].round(3))
    turns = 37
    for deg in np.linspace(-180, 180, turns):
        other = transform(carrier, "Winch", winch, deg)
        if paths(other, hull):
            failed = True
            print("Handle clash", deg, flush=True)
            break
    drops = [0.0005, 0.001, 0.002, 0.003, 0.004, 0.006]
    for d in drops:
        if len(body.overlap(tree(hull - [0, d, 0]))):
            print("Keel support within", 1000 * d, "mm")
            break
    else:
        failed = True
    print("Winch", turns, "poses. Fit", not failed)
    assert not failed


if __name__ == "__main__":
    data = catalog()
    if "--draft" in sys.argv:
        folder = ROOT / sys.argv[sys.argv.index("--draft") + 1]
        for row in json.loads((folder / "game/catalog/03_cargo.json").read_text()):
            row["file"] = str(folder / row["file"])
            data[row["id"]] = row
    test(data, "--details" in sys.argv)
