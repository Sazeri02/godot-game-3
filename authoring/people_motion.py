"""Check the tailor's seams in motion. All geometry is taken from the
exported GLBs. The walking and hand curves match inspection/people.gd.
"""

import sys, math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from people_check import *


def walk_pose(row, t):
    stride = row["stride"]
    travel = stride["travel"]
    dip = stride["dip"] * (0.832 + 0.168 * math.cos(math.tau * (t - 0.03) * 2))
    result = {}
    for chain in stride["chains"]:
        u = (t + chain["phase"]) % 1
        v = max(0, min(1, (u - 0.56) / 0.44))
        delta = np.array(
            [
                dip + 0.186 * math.sin(math.pi * v) ** 2 * travel,
                (0.28 - u + v * v * (3 - 2 * v)) * travel,
            ]
        )
        keys = [chain[k] for k in ["hip", "knee", "ankle"]]
        hip, knee, ankle = [np.asarray(row["pivots"][k])[1:] for k in keys]
        top = knee - hip
        low = ankle - knee
        target = ankle - hip + delta
        r = np.linalg.norm(target)
        d = (top @ top - low @ low + r * r) / (2 * r)
        normal = np.array([-target[1], target[0]]) / r

        def cross(a, b):
            return a[0] * b[1] - b[0] * a[1]

        def arc(a, b):
            return math.degrees(math.atan2(cross(a, b), a @ b))

        joint = target * (d / r) + normal * np.sign(
            cross(ankle - hip, top)
        ) * math.sqrt(max(0, top @ top - d * d))
        upper = arc(top, joint)
        lower = arc(low, target - joint)
        result.update(zip(keys, (upper, lower - upper, -lower)))
    return result, dip


def limbs(row, t):
    a = t * math.tau
    result = {"Head": math.sin(a) * 6.3}
    for s in ("_L", "_R"):
        name = row["grasp"]["Grip" + s]["pose"]
        if name == "wave":
            result["Hand" + s] = 22 * math.sin(a * 3)
            result["Elbow" + s] = 6 * math.cos(a * 3)
        elif name == "cheer":
            result["Shoulder" + s] = -8 * math.cos(a * 2)
        elif name in ("rest", "down", "stride"):
            result["Shoulder" + s] = (-12 if s == "_L" else 12) * math.cos(a)
    return result


def skirt_clear(r, checks):
    a = Assembly(r)
    if "Skirt" not in a.points and "Apron" not in a.points:
        return
    name = "Skirt" if "Skirt" in a.points else "Apron"
    skirt = a.geom(name)
    fabric = tree(skirt)
    # Overlap at the waist is the attachment.
    for t in list(np.arange(64) / 64) + [None]:
        motion, dip = walk_pose(r, t) if t is not None else ({}, 0)
        frames = a.transforms(motion)
        for s in ["_L", "_R"]:
            keys = [k + s for k in ["Thigh", "Shin", "Foot"]]
            tr = np.concatenate(
                [
                    a.geom(k) @ np.asarray(frames[k].to_3x3()).T
                    + np.asarray(frames[k].translation)
                    for k in keys
                ]
            )
            if tr[..., 1].min() - dip < -0.00009:
                raise ValueError(("heel", r["id"], s, t, tr[..., 1].min() - dip))
            masked = tr[tr[..., 1].max(axis=1) < 0.676 * r["avatar_scale"]]
            checks.pair((r["id"], name, s), t, fabric, tree(masked), masked)


def hands(r, checks):
    a = Assembly(r)
    # Clearance between the head (including headgear), carried objects,
    # bags, and the freely moving forearms.
    parts0 = [
        (
            s,
            [
                k + s
                for k in (
                    "Hand",
                    "Thumb",
                    "Fingers",
                    "FingersTip",
                    "Index",
                    "IndexTip",
                    "Elbow",
                )
            ],
        )
        for s in ["_L", "_R"]
    ]
    parts0.append(
        (
            "head",
            [
                "Head",
                "Eyes",
                "Ears",
                "Spectacles",
                "Coiffure",
                "Headwear",
                "Goggles",
                "SideLocks",
                "Whiskers",
                "Veil",
            ],
        )
    )
    fixed = [
        k
        for k in ["Chest", "Hips", "Skirt", "Apron", "Backpack", "Mantle"]
        if k in a.points
    ]
    cache = {k: tree(a.geom(k)) for k in fixed if len(a.geom(k))}
    keys = a.transforms({})
    props = {}
    for s in ["_L", "_R"]:
        if "Tool" + s in keys:
            absent = a.transforms({}, ["Tool" + s])
            props[s] = [
                k for k in keys if k not in absent and not k.startswith("Mount_")
            ]
    for t in np.arange(25) / 25:
        pose = limbs(r, t)
        frames = a.transforms(pose)

        def cluster(seq):
            return np.concatenate(
                [
                    a.geom(k) @ np.asarray(frames[k].to_3x3()).T
                    + np.asarray(frames[k].translation)
                    for k in seq
                    if k in frames and len(a.geom(k))
                ]
            )

        head = cluster(parts0[-1][1])
        top = tree(head)
        if "Backpack" in cache:
            checks.pair((r["id"], "back", "head"), t, cache["Backpack"], top, head)
        for s, indices in parts0[:2]:
            hand = cluster(indices)
            checks.pair((r["id"], "head", s), t, top, tree(hand), hand)
            if s in props:
                prop = cluster(props[s])
                checks.pair((r["id"], "tool", s), t, top, tree(prop), prop)
            if "Backpack" in cache:
                checks.pair(
                    (r["id"], "pack", s), t, cache["Backpack"], tree(hand), hand
                )


if __name__ == "__main__":
    records = models()
    ids = [i for i in range(1065, 1115) if records[i].get("grasp")]
    if "--ids" in sys.argv:
        ids = [int(i) for i in sys.argv[sys.argv.index("--ids") + 1].split(",")]
    hems = Clearances()
    gest = Clearances()
    for i in ids:
        if "--gestures" not in sys.argv:
            skirt_clear(records[i], hems)
        if "--hems" not in sys.argv:
            hands(records[i], gest)
    print("Moving forearms", gest.count, "gestures", dict(gest.issues), flush=True)
    hems.finish("Stride through skirt")
    gest.finish("Arms and carried items")
