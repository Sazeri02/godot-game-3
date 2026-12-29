"""Place the original and revised GLB proofs side by side, with a per-item log.
The first release is b7e82f6. See the authoring guide to rebuild its proof sets.
"""

from sheets import *
from PIL import ImageOps


def page_proof(group, title, out, number):
    w = 286
    h = 264
    left = 38
    width = 4 * w + 2 * left + 24
    canvas = Image.new("RGB", (width, len(group) * h + 168), PAPER)
    g = ImageDraw.Draw(canvas)
    g.rectangle((0, 0, width, 86), fill=NAVY)
    g.text(
        (left, 17),
        "DON’T DROP IT!    /    SECOND ART REVIEW",
        fill=ORANGE,
        font=font(14, True),
    )
    g.text((left, 40), title, fill=PAPER, font=font(28, True))
    g.text(
        (width - left, 45),
        f"{group[0]['id']:04} – {group[-1]['id']:04}",
        fill=PAPER,
        font=font(24, True),
        anchor="rm",
    )
    for j, label in enumerate(["V3    /    Original", "V4    /    Revised"]):
        g.text(
            (left + w + j * (w * 2 + 24), 111),
            label,
            fill=MUTED if not j else NAVY,
            font=font(18, True),
            anchor="mm",
        )
    for row, a in enumerate(group):
        top = row * h + 135
        g.text(
            (left, top + 11),
            f"{a['id']:04}    " + friendly(a["name"]),
            font=font(17, True),
            fill=NAVY,
            anchor="lm",
        )
        g.text(
            (width - left, top + 11),
            f"{a['versions'][3]['tri']:,}   →   {a['versions'][4]['tri']:,} triangles",
            fill=MUTED,
            font=font(15),
            anchor="rm",
        )
        file = f"{a['id']:04}_{a['name']}.png"
        for i, key in enumerate(("v3/stills", "v3/back", "stills", "v4back")):
            x = left + i * w + (24 if i >= 2 else 0)
            y = top + 27
            p = ROOT / ".scratch" / key / file
            g.rectangle((x, y, x + w, y + 221), fill="#ebe8e2" if i < 2 else "#e0eae9")
            with Image.open(p) as im:
                im = im.crop(im.getbbox())
                im = ImageOps.contain(im, (w - 17, 204), Image.Resampling.LANCZOS)
                canvas.paste(
                    im, (x + (w - im.width) // 2, y + (221 - im.height) // 2), im
                )
    g.text(
        (left, canvas.height - 21),
        "Front and rear views  •  Generated from GLBs in Blender  •  Each view framed independently",
        font=font(13),
        fill=MUTED,
        anchor="lm",
    )
    g.text(
        (width - left, canvas.height - 21),
        f"{number:02}",
        font=font(15, True),
        fill=NAVY,
        anchor="rm",
    )
    canvas.save(out, quality=90, optimize=True)


def publish(key):
    prefix, first, n, title = book(key)
    src = ROOT / f"docs/revisions/{prefix}.jsonl"
    rows = [json.loads(line) for line in src.read_text().splitlines()]
    out = ROOT / f"docs/comparison/{prefix}"
    out.mkdir(parents=True, exist_ok=True)
    pages = math.ceil(n / 8)
    num = math.ceil(n / pages)
    assert len(rows) == n
    lines = [
        f"# {title} · Art review",
        "",
        f"[Current models](../../books/{prefix}.md) · [Original release](https://github.com/Sazeri02/godot-game-3/tree/b7e82f671636b042d6e9c2636b583b2e5a1591d1/game/art/{prefix}) · [Full revision records](../../revisions/{prefix}.jsonl)",
        "",
        "The two columns on the left show the first release. The right pair shows the revised model rendered with matching cameras. The notes below each print describe the changes made after the initial 1,500 models were complete.",
        "",
    ]
    for j in range(pages):
        chunk = rows[j * num : (j + 1) * num]
        nm = f"{j+1:02}.jpg"
        page_proof(chunk, title, out / nm, j + 1)
        section = f"{chunk[0]['id']:04}–{chunk[-1]['id']:04}"
        lines.extend(
            [
                f"## {section}",
                "",
                f"![Front and rear comparisons for models {section}]({nm})",
                "",
                "| ID | Asset | What changed |",
                "|---|---|---|",
            ]
        )
        for a in chunk:
            note_text = (
                " ".join(x.rstrip(".") + "." for x in a["v4"])
                .replace("|", "/")
                .replace("\n", " ")
            )
            lines.append(f"| {a['id']:04} | {friendly(a['name'])} | {note_text} |")
        lines.append("")
    (out / "README.md").write_text("\n".join(lines))
    print(f"{n} comparisons, {pages} plates in {out}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("keys", nargs="+")
    keys = p.parse_args().keys
    for key in ([x[0] for x in BOOKS] if keys == ["all"] else keys):
        publish(key)
