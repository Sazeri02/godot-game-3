"""Before and after contact prints from transparent Cycles proofs."""

from sheets import *
from PIL import ImageOps


def print_reviews(
    ids, out, before="v3/stills", after="stills", label="Work trucks", cols=3, w=364
):
    rows = math.ceil(len(ids) / cols)
    h = round(w * 0.83)
    group = 2 * h + 81
    width = cols * w + 118
    canvas = Image.new("RGB", (width, rows * group + 129), PAPER)
    g = ImageDraw.Draw(canvas)
    g.rectangle((0, 0, width, 84), fill=NAVY)
    g.text(
        (31, 17), "DON’T DROP IT!   /   ASSET REVIEW", font=font(14, True), fill=ORANGE
    )
    g.text((29, 36), label, font=font(29, True), fill=PAPER)
    g.text(
        (width - 25, 43),
        "BLENDER  •  GLB",
        font=font(15, True),
        fill=PAPER,
        anchor="rm",
    )
    for j, i in enumerate(ids):
        x = 95 + (j % cols) * w
        y = 91 + (j // cols) * group
        for k, key in enumerate([before, after]):
            p = next((ROOT / ".scratch" / key).glob(f"{i:04}_*.png"))
            top = y + 48 + k * (h + 5)
            g.rounded_rectangle(
                (x + 3, top, x + w - 3, top + h),
                10,
                fill="#edeae3" if k == 0 else "#e4eceb",
            )
            if j % cols == 0:
                g.text(
                    (47, top + h // 2 - 12),
                    ["Before", "After"][k],
                    font=font(16, True),
                    anchor="mm",
                    fill=MUTED if k == 0 else NAVY,
                )
                g.text(
                    (47, top + h // 2 + 13),
                    ["V3", "V4"][k],
                    font=font(15),
                    anchor="mm",
                    fill=MUTED,
                )
            with Image.open(p) as im:
                im = im.crop(im.getbbox())
                im = ImageOps.contain(im, (w - 27, h - 19), Image.Resampling.LANCZOS)
                canvas.paste(
                    im, (x + (w - im.width) // 2, top + (h - im.height) // 2), im
                )
        size = 18
        text = f"{i:04}   " + friendly(p.stem[5:])
        while g.textlength(text, font=font(size, True)) > w - 17:
            size -= 1
        g.text(
            (x + w // 2, y + 25), text, font=font(size, True), anchor="mm", fill=NAVY
        )
    g.text(
        (27, canvas.height - 21),
        "Each model is framed separately to show shape and detail.",
        font=font(15),
        fill=MUTED,
        anchor="lm",
    )
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out, quality=93, subsampling=0, optimize=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("ids")
    p.add_argument("out")
    p.add_argument("--title", default="Work trucks")
    p.add_argument("--before", default="v3/stills")
    p.add_argument("--after", default="stills")
    p.add_argument("--cols", default=3, type=int)
    args = p.parse_args()
    print_reviews(
        [int(s) for s in args.ids.split(",")],
        args.out,
        args.before,
        args.after,
        args.title,
        args.cols,
    )
