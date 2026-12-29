"""Compare two showroom renders. Give both cameras identical viewing parameters."""

from sheets import ROOT, font, NAVY, PAPER, ORANGE, MUTED
from PIL import Image, ImageDraw
import argparse


def compare(before, after, title, subtitle, out, stacked=False):
    inputs = [Image.open(p).convert("RGB") for p in (before, after)]
    assert inputs[0].size == inputs[1].size
    w, h = inputs[0].size
    grid_w = w if stacked else 2 * w + 4
    header = round(grid_w * 0.071)
    label = round(grid_w * 0.036)
    height = header + (h + label) * (2 if stacked else 1)
    final = Image.new("RGB", (grid_w, height), PAPER)
    g = ImageDraw.Draw(final)
    g.rectangle((0, 0, grid_w, header), fill=NAVY)
    margin = round(grid_w * 0.023)
    g.text(
        (margin, header * 0.5),
        title,
        font=font(round(grid_w * 0.028), True),
        fill=PAPER,
        anchor="lm",
    )
    g.text(
        (grid_w - margin, header * 0.5),
        subtitle,
        font=font(round(grid_w * 0.015), True),
        fill=ORANGE,
        anchor="rm",
    )
    for i, (src, caption) in enumerate(
        zip(inputs, ["01    Original release", "02    Revised model"])
    ):
        x = 0 if stacked else i * (w + 4)
        y = header + i * (h + label) if stacked else header
        g.text(
            (x + margin, y + label * 0.5),
            caption,
            anchor="lm",
            font=font(round(grid_w * 0.014), True),
            fill=NAVY if i else MUTED,
        )
        final.paste(src, (x, y + label))
    final.save(out, quality=94, subsampling=0, optimize=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("original")
    p.add_argument("new")
    p.add_argument("title")
    p.add_argument("subtitle")
    p.add_argument("output")
    p.add_argument("--stacked", action="store_true")
    a = p.parse_args()
    compare(a.original, a.new, a.title, a.subtitle, a.output, a.stacked)
