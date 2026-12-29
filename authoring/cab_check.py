"""Check visible courier meshes against all 24 vehicles in exported poses.

Make the JSON with inspection/check_cab.gd -- --packed --dump <absolute path>.
See docs/CHARACTERS.md for commands. Input transforms are Godot coordinates.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rigcheck import Assembly, models, np, tree


def check(path):
    rows = models()
    pilot = Assembly(rows[1065])
    frames = json.loads(Path(path).read_text())
    failures = []
    tests = 0
    for ident in range(1, 25):
        seat = Assembly(rows[ident])
        hull = tree(seat.geom())
        poses = frames[str(ident)]
        if len(poses) != 3:
            raise ValueError(f"Missing steering poses in {ident}")
        for frame, joints in enumerate(poses):
            for required in ("Head", "Chest", "Elbow_L", "Elbow_R"):
                if required not in joints:
                    raise ValueError(f"Missing {required} in {ident}")
            for name, basis in joints.items():
                # Hands wrap the rim. The padded seat compresses beneath
                # the hips and the upper legs on open seats.
                if name.startswith(
                    ("Hand", "Thumb", "Finger", "Index", "Tray", "Hips", "Thigh")
                ):
                    continue
                m = np.asarray(basis)
                geo = pilot.geom(name)
                if not len(geo):
                    continue
                placed = geo @ m[:, :3].T + m[:, 3]
                hits = tree(placed).overlap(hull)
                tests += 1
                if hits:
                    tris = np.unique([i for i, _ in hits])
                    contact = placed[tris].mean(axis=(0, 1)) - seat.anchors["Seat"]
                    failures.append(
                        (
                            ident,
                            frame,
                            name,
                            len(tris),
                            (contact * 1000).round().astype(int).tolist(),
                        )
                    )
    print(
        "Driver clearance",
        tests,
        "mesh pairs across 24 vehicles | contacts (mm from seat)",
        failures,
    )
    if failures:
        raise AssertionError(f"{len(failures)} unexpected contacts")


if __name__ == "__main__":
    check(sys.argv[sys.argv.index("--poses") + 1])
