"""Print a directory for each book from Blender proofs. Requires Python + Pillow."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from plan import ROOT, BOOKS, book
from functools import lru_cache
import argparse, json, math

NAVY = "#182c41"
ORANGE = "#ffb649"
MUTED = "#506679"
PAPER = "#fcf9f2"


@lru_cache(None)
def font(size, bold=False):
    return ImageFont.truetype("DejaVuSans" + ("-Bold" if bold else "") + ".ttf", size)


def friendly(s):
    return " ".join(
        (
            t.upper()
            if t
            in [
                "atm",
                "ev",
                "rv",
                "rc",
                "led",
                "ufo",
                "tv",
                "rf",
                "cb",
                "gps",
                "ac",
                "v8",
                "v6",
                "v12",
                "bmx",
            ]
            else t.capitalize()
        )
        for t in s.split("_")
    )


def make_sheet(items, title, prefix, page, total, out):
    cols = 4 if len(items) <= 16 else 5
    rows = math.ceil(len(items) / cols)
    w, h = 340, 308
    width = cols * w + 48
    height = rows * h + 184
    canvas = Image.new("RGB", (width, height), PAPER)
    g = ImageDraw.Draw(canvas)
    g.rectangle((0, 0, width, 114), fill=NAVY)
    g.rounded_rectangle((33, 27, 98, 90), 15, fill=ORANGE)
    g.text((65, 58), prefix[:2], fill=NAVY, font=font(31, True), anchor="mm")
    g.text(
        (121, 26),
        "DON’T DROP IT!     /     MODEL LIBRARY",
        fill=ORANGE,
        font=font(16, True),
    )
    g.text((119, 50), title, fill=PAPER, font=font(36, True))
    g.text(
        (width - 35, 57),
        f"{items[0]['id']:04} – {items[-1]['id']:04}",
        fill=PAPER,
        font=font(28, True),
        anchor="rm",
    )
    for i, a in enumerate(items):
        x = 24 + i % cols * w
        y = 130 + i // cols * h
        bg = ["#e7ece9", "#e7eaed", "#f1e9dd"][(i // cols + i) % 3]
        g.rounded_rectangle((x + 8, y + 5, x + w - 8, y + h - 6), 17, fill=bg)
        stem = Path(a["file"]).stem
        with Image.open(ROOT / ".scratch/stills" / (stem + ".png")) as im:
            assert im.width > 0 and im.getbbox()
            im.thumbnail((w - 32, h - 66), Image.Resampling.LANCZOS)
            canvas.paste(
                im, (x + (w - im.width) // 2, y + 11 + (h - 66 - im.height) // 2), im
            )
        g.rounded_rectangle((x + 22, y + h - 45, x + 84, y + h - 17), 7, fill=NAVY)
        g.text(
            (x + 53, y + h - 31),
            f"{a['id']:04}",
            font=font(17, True),
            fill=PAPER,
            anchor="mm",
        )
        name = friendly(a["name"])
        size = 18
        while g.textlength(name, font=font(size, True)) > w - 116:
            size -= 1
        g.text(
            (x + 94, y + h - 31), name, font=font(size, True), fill=NAVY, anchor="lm"
        )
    g.text(
        (33, height - 27),
        "BLENDER   /   CYCLES      •      INDIVIDUAL FITS, NOT TO SCALE",
        font=font(14, True),
        fill=MUTED,
        anchor="lm",
    )
    g.text(
        (width - 33, height - 27),
        f"PLATE  {page:02}  /  {total:02}",
        font=font(16, True),
        fill=NAVY,
        anchor="rm",
    )
    out.parent.mkdir(exist_ok=True, parents=True)
    canvas.save(out, quality=91, subsampling=0, optimize=True)


def build(key):
    prefix, start, n, title = book(key)
    items = json.loads((ROOT / "game/catalog" / (prefix + ".json")).read_text())
    assert [a["id"] for a in items] == list(range(start, start + n))
    npages = math.ceil(n / 20)
    k = math.ceil(n / npages)
    lines = [
        f"# {title}",
        "",
        f"[Library directory](../../README.md) · {n} models · [Revision log](../revisions/{prefix}.jsonl) · [Source](../../authoring/kits/{key}.py)",
        "",
        "Each plate shows the actual GLBs rendered in Blender. Sizes below use Godot X × Y × Z in metres. Each Blender collection shares the name of its GLB.",
        "",
    ]
    if all(a.get("revision") == 4 for a in items):
        lines.extend(
            [
                f"[Review recipes](../../authoring/review/{key}.py) · [Before and after](../comparison/{prefix}/README.md)",
                "",
            ]
        )
    for j in range(npages):
        chunk = items[j * k : (j + 1) * k]
        out = ROOT / f"docs/sheets/{prefix}/{j+1:02}.jpg"
        make_sheet(chunk, title, prefix, j + 1, npages, out)
        lines.extend(
            [
                f"## {chunk[0]['id']:04}–{chunk[-1]['id']:04}",
                "",
                f"![Plate {j+1} for {title}](../sheets/{prefix}/{out.name})",
                "",
                "| ID | Model · GLB | Family | Size (m) | Triangles | Source |",
                "|---|---|---|---|---:|---|",
            ]
        )
        for a in chunk:
            dims = " × ".join(f"{x:.3f}" for x in a["size"])
            lines.append(
                f"| {a['id']:04} | [{friendly(a['name'])}](../../{a['file']}) | {friendly(a['family'])} | {dims} | {a['triangles']:,} | [Blend](../../{a['source']}) |"
            )
        lines.append("")
    guide = ROOT / f"docs/books/{prefix}.md"
    guide.parent.mkdir(exist_ok=True, parents=True)
    guide.write_text("\n".join(lines))
    print(guide)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("keys", nargs="+")
    selected = parser.parse_args().keys
    for key in ([x[0] for x in BOOKS] if selected == ["all"] else selected):
        build(key)
