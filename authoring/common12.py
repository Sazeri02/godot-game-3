"""Foundry colours, bearings, joints and labels for street apparatus."""

from pelt import *
from roadbed import Run, godpos, add_course, register_link
from screenprint import Print, plate, print_face, round_rect, round_loop
from hazard_tools import girder

IRON = "M3a404a"
SEAM = "282831"
SHADE = "17232a"
LEAD = "M525861"
WORN = "M849399"
PALE = "Mccd6d2"
GILT = "Me5a54b"
IVORY = "ffeacc"
PINE = "17504b"
TURQ = "188486"
ICE = "77d7d2"
POOL = "155a78"
AZURE = "247cb3"
RED = "ca3531"
DARK_RED = "8d2624"
ANVIL = "33383d"
OCHRE = "ed9b24"
AMBER = "f5b62b"
LACQUER = "f56127"
PARADE = "be304c"
ROSE = "f56574"
OAK = "Bbd7842"
TEAK = "B804731"
RUST = "a14f32"
COPPER = "Mbc6a39"
CURB = "Nbaa895"
PAVING = "N6e6870"
DAY = "Lfff4b7"
STOP = "Xff4b38"
CAUTION = "Eff8627"
GO = "A63f1ae"
SKY = "G86d9f4"
MIDNIGHT = "1b3445"
WIND = "215567"
QUARRY = "Q947e70"
STORM = "Q877979"
LEFT = (-1, 0, 0)


def equipment():
    return source.model.info.setdefault("hazard", dict(bodies=[], moves={}))


def contact(p, ext, key="Hull", form="box", rotate=None):
    """A conservative game proxy in the rest frame of a named part.
    extent is full width, depth, height in modelling space.
    """
    data = equipment()["bodies"]
    x, y, z = ext
    assert min(ext) > 0
    data.append(dict(part=key, p=godpos(p), size=[x, z, y], form=form))
    if rotate:
        data[-1]["rotate"] = list(rotate)


def cycle(name, style="swing", rate=1.0, off=0.0, on=None, phase=0.0):
    """Each moving property has a deterministic sample and an optional hand control."""
    e = equipment()["moves"]
    assert name not in e
    if on is None:
        q = source.model.info["motion"][name]["range"]
        if q is None:
            on = 360
        else:
            off, on = q
    e[name] = dict(style=style, rate=rate, off=off, on=on, phase=phase)


def checked(*keys):
    meta = source.model.info.setdefault("clearance", [])
    for k in keys:
        if k not in meta:
            meta.append(k)


def linked(name, **children):
    source.model.info.setdefault("drive_ratios", {}).setdefault(name, {}).update(
        children
    )


def level(name, parent):
    source.model.info.setdefault("counterturn", {})[name] = parent


def signal(name, p, c="ffba72", energy=0.755, r=3.5):
    socket(name, p)
    source.model.info.setdefault("fixtures", {})[name] = dict(
        color=c, energy=energy, range=r
    )


@contextmanager
def face_plate(p, dir=F, spin=0):
    """The outward face of the fitting looks along -Y in this frame."""
    q = V(F).rotation_difference(V(dir)).to_matrix() if dir != Y else mat((0, 0, P))
    with at(p, q @ mat((0, spin, 0))):
        yield


def bearing12(p, r, d, c=IRON, axis=X, inner=0.6, n=20):
    """Two cast lips and a clear bore. Origin is at its centre."""
    with at(p, axes(axis), scale=(r, r, d)):
        lathe(
            O,
            [
                (inner, -0.5),
                (0.903, -0.5),
                (1, -0.414),
                (1, 0.412),
                (0.91, 0.5),
                (inner, 0.5),
            ],
            c,
            n=n,
            closed=True,
        )


def spindle(p, r, d, c=IRON, axis=X, n=16):
    cyl(p, r, d, c, axis, b=min(0.022, 0.11 * r), n=n)


def rivets(p, q, n, r=0.026, axis=F, c=GILT):
    for i in range(n):
        cyl(
            V(p).lerp(V(q), i / (n - 1) if n > 1 else 0.5),
            r,
            r * 0.65,
            c,
            axis,
            b=0,
            n=8,
        )


def lens(p, r, c=DAY, axis=F, rim0=IRON):
    with face_plate(p, axis), at(scale=r):
        lathe(
            O,
            [
                (0.63, -0.44),
                (0.878, -0.33),
                (0.926, -0.18),
                (0.943, 0.119),
                (0.811, 0.232),
            ],
            rim0,
            n=18,
            axis=F,
        )
        disk((0, -0.231, 0), 0.829, 0.18, SEAM, n=18)
        ell((0, -0.324, 0), (0.731, 0.204, 0.731), c, n=16, m=8)
        ring((0, -0.321, 0), 0.744, 0.044, PALE, F, n=18, k=5)


def porch_light(p, r, c=CAUTION, guard=False):
    with at(p, scale=r):
        cyl((0, 0, 0.09), 1.199, 0.284, LEAD, b=0.044, n=14)
        turned(
            O,
            [
                (0.843, 0.181),
                (0.973, 0.313),
                (0.959, 1.105),
                (0.898, 1.311),
                (0.714, 1.488),
                (0.323, 1.581),
            ],
            c,
            n=15,
        )
        ring((0, 0, 0.551), 0.958, 0.044, WORN, Z, n=15, k=6)
        if guard:
            ring((0, 0, 1.58), 0.708, 0.063, IRON, Z, n=15, k=5)
            for x, y in circle(4):
                tube(
                    [
                        (x * 1.083, y * 1.083, 0.167),
                        (x * 1.083, y * 1.083, 1.23),
                        (x * 0.705, y * 0.705, 1.601),
                    ],
                    0.062,
                    IRON,
                    n=6,
                )


def ribs(p, n, d, w, h, c=LEAD):
    with at(p):
        box(O, (w + 0.053, 0.04, (n - 1) * d + h + 0.052), SEAM, 0.019)
        for z in row(n, d):
            box((0, -0.031, z), (w, 0.054, h), c, 0.009, (-0.248, 0, 0))


def glazing(p, w, h, c=IVORY, r=0.106, g=WIND, t=0.072, bar=False, axis=F, shine=True):
    """Recessed rubber gasket and painted highlights for non-through windows."""
    with face_plate(p, axis):
        flat_panel(O, w, h, t, r, c)
        t = t * 0.5
        flat_panel((0, -t - 0.004, 0), w - 0.074, h - 0.074, 0.027, r * 0.774, SEAM)
        flat_panel((0, -t - 0.019, 0), w - 0.131, h - 0.131, 0.018, r * 0.661, g)
        if shine and w > 0.43 and h > 0.38:
            u = min((w - 0.148) * 0.151, 0.261)
            for d in [0.0, u * 0.508]:
                pts = [
                    (-w * 0.5 + 0.117 + d, 0.104 - h * 0.5),
                    (-w * 0.5 + 0.122 + u * 0.314 + d, 0.104 - h * 0.5),
                    (-w * 0.5 + 0.122 + u * 1.511 + d, h * 0.5 - 0.098),
                    (-w * 0.5 + 0.117 + u * 1.216 + d, h * 0.5 - 0.098),
                ]
                poly(
                    pts,
                    t + 0.031,
                    0.009,
                    tint(g, "c1e4ed", 0.226 if not d else 0.134),
                    F,
                )
        if bar:
            box((0, -t - 0.03, 0.204 * h), (w - 0.071, 0.05, 0.05), c, 0.011)


def sign_face(
    p, w, h, c=PALE, axis=F, region=(0, 0, 100, 100), r=0.038, t=0.041, back=None
):
    with face_plate(p, axis):
        plate(O, w, h, t, r, c, region=region, bevel=min(0.007, t * 0.14), back=back)


def plain_print(
    word, bg=RED, fg=IVORY, edge=None, h=47, text_w=78, width=352, height=96, t=1.421
):
    art = Print(bg, width, height)
    if edge:
        art.rect(edge, 50, 50, 98, 94, 4)
        art.rect(bg, 50, 50, 95, 85, 3)
    art.text(fg, word, 50, 50, text_w, h, t)
    return art


def enamel_end(p, w, h, word, c, face=F):
    with face_plate(p, face):
        flat_panel((0, 0, 0), w, h, 0.033, min(0.07, h * 0.21), c)
        digits((0, -0.017, 0), word, h * 0.57, IVORY)


def sidebox(side, d, y, z, width, height, base, trim=GILT):
    with face_plate((side * d, y, z), (side, 0, 0)):
        flat_panel(O, width, height, 0.064, 0.091, base)
        gasket(
            (0, -0.031, 0), width - 0.099, height - 0.086, 0.04, 0.012, trim, n=3, k=6
        )


def coil12(p, length, r, c=GILT, n=4, gauge=0.028, axis=Z, steps=11):
    with at(p, axes(axis)):
        tube(
            [
                (
                    r * cos(t * T / n0),
                    r * sin(t * T / n0),
                    length * (t / (n * n0) - 0.5),
                )
                for n0 in [steps]
                for t in range(n * n0 + 1)
            ],
            gauge,
            c,
            n=6,
        )


def ladder12(p, w, h, n, metal=WORN, axis=F):
    with face_plate(p, axis):
        for s in sides:
            x = s * w * 0.5
            cyl((x, 0, 0), 0.033, h, metal, n=10)
            for z in (h * 0.434, -h * 0.437):
                disk((x, 0.083, z), 0.036, 0.212, LEAD, n=9)
        for z in row(n, (h - 0.173) / (n - 1)):
            cyl((0, 0, z), 0.026, w, metal, X, n=8)


def webbing(path, w, c=OCHRE, axis=Y):
    strip(path, w, 0.022, c, axis)
    strip(path, 0.47 * w, 0.024, tint(c, IVORY, 0.213), axis)


def handwheel12(p, r, axis=Z, c=RED):
    with at(p, axes(axis), r):
        ring(O, 0.931, 0.081, c, n=24, k=7)
        for x, y in circle(5):
            stick((0, 0, -0.127), (x * 0.941, y * 0.941, 0), 0.093, c, 0.073, n=7)
        cyl((0, 0, -0.059), 0.27, 0.362, c, b=0.04, n=12)
        bolt((0, 0, 0.104), 0.17, Z, GILT)


def chip12(p, size, seed, c=STORM, n=7, rot=None):
    """A broken block with facets on both the crown and the underside."""
    with at(p, rot, size):
        rings = []
        for i, (r, z) in enumerate([(0.817, -0.75), (1, 0.12), (0.614, 0.868)]):
            ring = []
            for j in range(n):
                noise = seed * 1.721 + j * 7.793 + i * 1.265
                a = (j + 0.134 * sin(noise)) * T / n
                span = r * (1 + cos(noise * 1.751) * 0.161)
                ring.append(
                    (
                        cos(a) * span + 0.147 * z * sin(seed),
                        sin(a) * span + 0.076 * z * cos(seed),
                        z + 0.128 * sin(noise * 1.523),
                    )
                )
            rings.append(ring)
        skin(rings, c, flat=True)


def cedar12(
    p, l, r, k=0, c="K875336", axis=Y, cut="Be1af69", n=20, check=True, knot_span=0.733
):
    """Low-poly sawn timber with bark flutes, scars, and concentric sapwood."""
    with at(p, axes(axis)):

        def flute(a, r, z, i):
            f = (
                1
                + 0.031 * cos(a * 5 + 1.51 * k)
                + 0.021 * sin(a * 13 + k * 0.381)
                + 0.023 * cos(a * 3 + cos(z * 1.582) * 0.516 + k)
            )
            return (r * f * cos(a), r * f * sin(a), z)

        def color(a, r, z, i):
            return tone(
                c,
                1
                + 0.09 * sin(6 * a + k * 2.13)
                + 0.117 * cos(9 * a + k * 0.917 - z * 0.141),
            )

        e = l * 0.5
        turned(
            O,
            [
                (r * 0.93, -e),
                (r, -e + 0.036),
                (r * 1.008, -0.24 * e),
                (r * 0.991, 0.471 * e),
                (r, e - 0.023),
                (r * 0.925, e),
            ],
            c,
            n,
            flute,
            color,
        )
        for s in sides:
            u = r * 0.067 * cos(2.943 * k + s)
            v = r * 0.073 * sin(6.172 * k - s)
            cyl((0, 0, e * s), r * 0.849, 0.025, cut, n=n, b=0.005)
            for i in range(3):
                ring(
                    (u, v, (e + 0.012) * s),
                    r * (0.139 + 0.226 * i),
                    r * 0.027,
                    "Bae713d",
                    Z,
                    n=16,
                    k=5,
                )
            if check:
                a = k * 3.641 + s * 0.604
                with at((0, 0, (e + 0.011) * s), (0, 0, a)):
                    poly(
                        [
                            (r * 0.83, -r * 0.089),
                            (r * 0.828, 0),
                            (r * 0.218, r * 0.121),
                            (r * 0.587, 0),
                        ],
                        0,
                        0.021,
                        TEAK,
                        Z,
                    )
        for i in range(5):
            z = knot_span * e * sin(i * 2.042 + k)
            a = (i + k * 0.931) * 2.368
            with at((0, 0, z), (0, 0, a)):
                cyl(
                    (r * 0.948, 0, 0),
                    r * 0.193,
                    r * 0.314,
                    c,
                    X,
                    n=9,
                    r2=0.155 * r,
                    b=0.009,
                )
                cyl((r * 1.126, 0, 0), r * 0.128, r * 0.086, cut, X, n=11, b=0.006)


def ballast_stripes(p, r, h, c=OCHRE, c2=ANVIL, count=5):
    """Banded upright with a turned cap."""
    with at(p):
        cyl((0, 0, h * 0.5), r, h, c, b=0.037, n=16)
        for i in range(1, count, 2):
            cyl((0, 0, h * (i + 0.5) / count), r + 0.004, h / count, c2, n=16)
        cyl((0, 0, h + 0.009), r * 1.041, 0.063, LEAD, n=16)


def catenary12(a, b, sag, count=31, rod=0.023, c=IRON, seed=0):
    """Set alternating forged links at equal arc-length using a
    parabolic approximation to a freely hanging chain.
    """
    a = V(a)
    b = V(b)

    def along(t):
        return a.lerp(b, t) - V(Z) * (4 * sag * t * (1 - t))

    samples = [along(t / 128) for t in range(129)]
    lengths = [0]
    for u, v in zip(samples, samples[1:]):
        lengths.append(lengths[-1] + (v - u).length)
    step = lengths[-1] / count
    for i in range(count):
        d = (i + 0.5) * step
        j = next(k for k in range(1, 129) if d < lengths[k])
        t = (j - 1 + (d - lengths[j - 1]) / (lengths[j] - lengths[j - 1])) / 128
        tangent = along(t + 0.001) - along(t - 0.001)
        with at(along(t), aim(tangent) @ mat((0, 0, ((i + seed) % 2) * P / 2))):
            # Width leaves a clear bore around the alternating links.
            rr = rod * 2.768
            w = step * 0.5 + rod + 0.0045 - rr
            assert w > 0.0
            path = []
            for s in sides:
                for j in range(8):
                    theta = (1 - j / 7) * P
                    path.append((0, s * rr * cos(theta), s * (w + rr * sin(theta))))
            tube(path, rod, tone(c, 1 + 0.211 * sin(i * 2.411)), n=6, loop=True)
