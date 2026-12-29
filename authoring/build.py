"""Run with blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/build.py -- vehicles."""

from hashlib import sha256
import bpy, sys, time, math, os, importlib, json, argparse, re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clay
from plan import ROOT, BOOKS, book
from compile_asset import assemble, write_glb


def entries(key):
    mod = importlib.import_module("kits." + key)
    prefix, first, count, title = book(key)
    result = []
    for family, names, fn in mod.GROUPS:
        for i, name in enumerate(names.split() if isinstance(names, str) else names):
            ident = first + len(result)
            assert re.fullmatch("[a-z0-9_]+", name), name
            result.append((ident, family, i, name, fn))
    assert len(set(r[3] for r in result)) == len(result), key
    if len(result) != count and not args.draft:
        raise ValueError((key, len(result), count))
    return result


def native_layout(roots):
    n = math.ceil(math.sqrt(len(roots)))
    x = 0
    y = 0
    widest = 0
    for j in range(0, len(roots), n):
        row = roots[j : j + n]
        height = max(a["size"][2] for root, a in row)
        x = 0
        for root, a in row:
            root.location = (
                x - a["minimum"][0],
                y - a["minimum"][2] * -1 + a["size"][2],
                0,
            )
            x += a["size"][0] + max(0.25, a["size"][0] * 0.22)
        widest = max(widest, x)
        y += height + max(0.25, 0.25 * height)
    bpy.context.view_layer.update()
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                sp = area.spaces.active
                sp.shading.type = "SOLID"
                sp.shading.color_type = "VERTEX"
                sp.shading.show_cavity = True
                sp.shading.cavity_type = "WORLD"
                sp.overlay.show_extras = False
                sp.clip_end = 5000
                sp.region_3d.view_location = (widest * 0.5, y * 0.45, 0)
                sp.region_3d.view_distance = max(2, 1.35 * max(widest, y))


def baseline(prefix):
    """Preserve issued V0–3 records. The original catalog is in b7e82f6."""
    ledger = ROOT / "docs/revisions" / f"{prefix}.jsonl"
    if not ledger.is_file():
        raise RuntimeError("The original revision ledger is required: " + str(ledger))
    return {
        row["id"]: row
        for row in (json.loads(line) for line in ledger.read_text().splitlines())
    }


def batch(key):
    prefix, first, count, title = book(key)
    rows = entries(key)
    review = None
    if (ROOT / "authoring/review" / f"{key}.py").is_file():
        review = importlib.import_module("review." + key)
        issued = baseline(prefix)
    refresh = {int(k) for k in args.refresh.split(",")} if args.refresh else set()
    if refresh:
        if not refresh <= {v[0] for v in rows}:
            raise ValueError("ID outside selected book")
        if (
            not review
            or any((args.only, args.draft, args.quick, args.dest, args.no_blend))
            or args.book_size != 10
        ):
            raise ValueError(
                "Refresh only works on a complete revised book with standard source packs"
            )
        old_catalog = json.loads((ROOT / "game/catalog" / f"{prefix}.json").read_text())
        if len(old_catalog) != count or any(
            v.get("revision") != 4 for v in old_catalog
        ):
            raise ValueError("Complete this V4 book before using a selective rebuild")
    all_meta = []
    history = []
    for family in dict.fromkeys(r[1] for r in rows):
        items = [r for r in rows if r[1] == family]
        for chunk in range(0, len(items), args.book_size):
            chunk_rows = items[chunk : chunk + args.book_size]
            blend_path = (
                Path("authoring/blends")
                / prefix
                / f"{chunk_rows[0][0]:04}_{family}.blend"
            )
            if refresh and not any(v[0] in refresh for v in chunk_rows):
                continue
            roots = []
            bpy.ops.wm.read_factory_settings(use_empty=True)
            bpy.context.scene.unit_settings.system = "METRIC"
            bpy.context.preferences.filepaths.save_version = 0
            for ident, _, index, name, fn in chunk_rows:
                slug = f"{ident:04}_{name}"
                if args.only and not any(term in slug for term in args.only.split(",")):
                    continue
                print("MODEL", slug, flush=True)
                path = Path("game/art") / prefix / family / (slug + ".glb")
                versions = []
                if review:
                    original = issued[ident]
                    assert original["name"] == name, slug
                    versions = original["versions"][:4]
                for stage in ([4] if review else [3] if args.quick else range(4)):
                    asset = clay.reset(ident, stage)
                    if review and hasattr(review, "build"):
                        review.build(ident, family, index, name, fn)
                    else:
                        fn(index, name)
                    if review:
                        review.finish(ident, family, index, name)
                        if not asset.edits:
                            raise ValueError(("Missing art review", slug))
                    out = assemble(asset, slug, family)
                    target = (
                        ROOT / path
                        if stage >= 3 and not args.dest
                        else (
                            ROOT / args.dest / path
                            if stage >= 3
                            else ROOT / ".scratch" / ("v" + str(stage)) / path
                        )
                    )
                    stats = write_glb(out, asset, target)
                    versions.append(
                        {
                            "v": stage,
                            "tri": stats["triangles"],
                            "sha256": sha256(target.read_bytes()).hexdigest(),
                        }
                    )
                    if stage < 3:
                        coll = out[0].users_collection[0]
                        datablocks = [ob.data for ob in out if ob.data is not None]
                        bpy.data.batch_remove(out + datablocks + [coll])
                if not args.quick:
                    if (
                        len({v["sha256"] for v in versions}) != (5 if review else 4)
                        or not (asset.changes or review)
                        or versions[1]["tri"] == versions[0]["tri"]
                        or versions[2]["tri"] == versions[1]["tri"]
                    ):
                        raise ValueError(
                            ("Missing refinement", slug, versions, asset.changes)
                        )
                    history.append(
                        {
                            "id": ident,
                            "name": name,
                            "v2": original["v2"] if review else asset.changes,
                            "versions": versions,
                            **({"v4": asset.edits} if review else {}),
                        }
                    )
                roots.append((out[0], stats))
                all_meta.append(
                    dict(
                        id=ident,
                        name=name,
                        book=key,
                        family=family,
                        file=str(path),
                        source=str(blend_path),
                        **stats,
                    )
                )
            if not roots or args.only or args.draft or args.no_blend or args.dest:
                continue
            native_layout(roots)
            (ROOT / blend_path).parent.mkdir(parents=True, exist_ok=True)
            bpy.ops.wm.save_as_mainfile(
                filepath=str(ROOT / blend_path), compress=True, check_existing=False
            )
    if refresh:
        indexed = {v["id"]: v for v in old_catalog}
        indexed.update({v["id"]: v for v in all_meta})
        issued.update({v["id"]: v for v in history})
        history = [issued[i] for i, *_ in rows]
        all_meta = [indexed[i] for i, *_ in rows]
        assert all(
            item["id"] == i and item["name"] == name
            for (i, _, _, name, _), item in zip(rows, all_meta)
        )
    if args.dest and (args.preview_index or args.merge_index):
        preview = ROOT / args.dest / "game" / "catalog" / f"{prefix}.json"
        preview.parent.mkdir(exist_ok=True, parents=True)
        updates = {}
        if args.merge_index and preview.is_file():
            if preview.is_symlink():
                raise ValueError("Do not overwrite a linked index")
            updates.update(
                {item["id"]: item for item in json.loads(preview.read_text())}
            )
        updates.update({item["id"]: item for item in all_meta})
        preview.write_text(json.dumps([updates[i] for i in sorted(updates)], indent=2))
    if not args.only and not args.draft and not args.quick and not args.dest:
        path = ROOT / "game/catalog" / f"{prefix}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "[\n"
            + ",\n".join(json.dumps(r, separators=(",", ":")) for r in all_meta)
            + "\n]\n"
        )
        ledger = ROOT / "docs/revisions" / f"{prefix}.jsonl"
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(
            "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in history)
        )
    print(
        "FINISHED",
        key,
        len(all_meta),
        "assets",
        sum(m["triangles"] for m in all_meta),
        "triangles",
        flush=True,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("books", nargs="+")
    p.add_argument(
        "--quick", action="store_true", help="Proof only, do not create ledger"
    )
    p.add_argument("--draft", action="store_true")
    p.add_argument("--dest", help="Staging directory for test builds, GLBs only")
    p.add_argument(
        "--preview-index",
        action="store_true",
        help="Write a matching catalog in --dest, including for partial builds",
    )
    p.add_argument(
        "--merge-index",
        action="store_true",
        help="Update the preview index in --dest while retaining older partial builds",
    )
    p.add_argument("--no-blend", action="store_true")
    p.add_argument("--only", help="comma separated file substrings, GLB only")
    p.add_argument(
        "--refresh",
        help="Rebuild complete source packs around these numeric IDs in an already reviewed book",
    )
    p.add_argument("--book-size", type=int, default=10)
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1 :])
    for key in (
        [name for name, _, _ in BOOKS] if args.books == ["all"] else args.books
    ):
        batch(key)
