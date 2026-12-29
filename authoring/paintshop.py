"""Optional packed albedo maps for enamel and timber.

Coat coordinates on the starter vehicle run from the middle of the grille,
down each side and across the tail. V follows height above the axle. Mud is
laid in streaks from the wheels and worn through at panel rims.
"""

from functools import lru_cache
from pathlib import Path
import bpy, numpy as np, struct, zlib

# Paint, primer, earth, strength of road dust, axle line, front and rear axles.
COATS = {
    1: ("3c96c8", "83b5c6", "986343", 1.0, 0.38, -1.30, 1.255),
    2: ("db6047", "f3ae86", "8b6c48", 0.41, 0.32, -1.17, 0.92),
    3: ("83c797", "e5e5b8", "9b7c59", 0.28, 0.31, -1.03, 1.23),
    4: ("c93e31", "f0c592", "946746", 0.73, 0.38, -1.30, 1.255),
    5: ("fff0c8", "ceceac", "a57e4e", 0.34, 0.38, -1.03, 1.765),
    6: ("378889", "b5d6bc", "98624e", 0.92, 0.38, -1.30, 1.835),
    7: ("376749", "bfbb73", "916241", 1.2, 0.61, -1.30, 1.25),
    8: ("638648", "bcc36d", "926248", 1.19, 0.54, -1.31, 0.69),
    9: ("217c7a", "81b296", "a27459", 1.12, 0.52, -1.78, 2.23),
    10: ("f4aa2d", "ffe499", "9c775a", 0.61, 0.51, -1.83, 1.63),
    11: ("e45d39", "f89e52", "7b5947", 0.58, 0.51, -1.78, 2.23),
    12: ("b7362e", "ec7c59", "775638", 1.09, 0.51, -1.78, 2.23),
    13: ("326aa0", "99b9da", "786969", 0.33, 0.51, -1.78, 2.23),
    22: ("bf4031", "ef9177", "95684e", 0.43, 0.46, -1.699, 5.465),
    14: ("a6dde5", "f8feee", "977d6c", 0.27, 0.51, -1.83, 1.63),
}


def rgb(hexcode):
    return np.array(list(bytes.fromhex(hexcode[-6:])), np.float32)


def png(tile):
    """RGB8 in sRGB space. 'Sub' predictor keeps grain maps relatively small."""

    def block(tag, data):
        return (
            struct.pack(">I", len(data))
            + tag
            + data
            + struct.pack(">I", zlib.crc32(tag + data))
        )

    h, w, _ = tile.shape
    r = np.asarray(np.clip(np.rint(tile), 0, 255), np.uint8)
    r = r.copy()
    r[:, 1:] -= r[:, :-1].copy()
    lines = b"".join(b"\1" + row.tobytes() for row in r)
    return (
        b"\x89PNG\r\n\x1a\n"
        + block(b"IHDR", struct.pack(">2I5B", w, h, 8, 2, 0, 0, 0))
        + block(b"IDAT", zlib.compress(lines, 9))
        + block(b"IEND", b"")
    )


def field(u, v, w, h, seed):
    """Smooth tileable values, mean zero."""
    g = np.random.default_rng(seed).uniform(-1, 1, (h, w)).astype("f")
    u = np.mod(u, 1) * w
    v = np.mod(v, 1) * h
    x, y = np.floor(u).astype("i"), np.floor(v).astype("i")
    a, b = (u - x).astype("f"), (v - y).astype("f")
    a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
    x, y = x % w, y % h
    x1, y1 = (x + 1) % w, (y + 1) % h
    return ((1 - a) * g[y, x] + a * g[y, x1]) * (1 - b) + (
        (1 - a) * g[y1, x] + a * g[y1, x1]
    ) * b


def smooth(a):
    q = np.clip(a, 0, 1)
    return q * q * (3 - 2 * q)


def layers(a, b, q):
    return a + (b - a) * q[..., None]


def enamel(ident):
    coat, primer, soil, dust, axle, front, rear = COATS[ident]
    h, w = (512, 1024) if ident == 1 else (256, 512)
    u, v = np.meshgrid(np.arange(w, dtype="f") / w, 1 - np.arange(h, dtype="f") / h)
    # Metres along the unwrapped body, and above the floor.
    s = (u - 0.5) * 7.1
    z = v * 3.22 - 0.113
    d = z - axle
    wash = field(u, v, 22, 13, 123 + ident)
    tooth = field(u, v, 81, 43, 51)
    flake = field(u, v, 306, 147, 98)
    rolled = field(u, v, 159, 29, 43)
    tooth2 = field(u, v, 504, 217, ident + 812)
    texture = 3.13 * wash + 2.97 * tooth + 2.76 * flake + 1.43 * rolled + 2.41 * tooth2
    grad = 0.98 + 0.088 * np.clip((z - 0.689) / 1.42, 0, 1)
    base = grad[..., None] * rgb(coat) + texture[..., None]
    # Wind-driven tracks, projecting backward from each contact patch.
    splash = np.zeros_like(s)
    for start, bias in [(front, 0.934), (rear, 1.073)]:
        tail = s - start
        wet = np.exp(-(((tail - 0.47 - 0.22 * d) / 0.77) ** 2))
        height = (
            0.28 + 0.113 * tail + 0.081 * wash + 0.07 * tooth - 0.05 * rolled
        ) * bias
        arch = np.sqrt((s - start) ** 2 + d**2) - 0.468
        smear = 0.29 * np.exp(-((arch / 0.093) ** 2))
        splash = np.maximum(splash, wet * smooth((height - d + 0.251) / 0.42) + smear)
    # Rear apron picks up thrown gravel under the tail lights.
    splash += (
        0.53
        * np.exp(-(((s - 2.51) / 0.54) ** 2))
        * smooth((0.558 - d + 0.121 * wash) / 0.287)
    )
    splash = np.minimum(1, splash * 0.79 * dust)
    dustveil = smooth((1.38 - z) / 1.117) * dust
    paint = layers(base, rgb(primer), np.maximum(0, 0.07 * dustveil + 0.161 * splash))
    earth = (
        rgb(soil)
        + np.array([21, 17, 15], dtype="f")
        * (tooth + 0.49 * wash + flake * 0.76)[..., None]
    )
    paint = layers(paint, earth, np.clip(dustveil * 0.17 + splash * 0.244, 0, 0.733))
    rough = tooth * 0.212 + flake * 0.257 + tooth2 * 0.128 + wash * 0.041
    muddy = smooth((splash + rough - 0.612) / 0.269)
    paint = layers(paint, earth, muddy * 0.88)
    # Irregular individual flecks, in connected sprays rather than uniform noise.
    rng = np.random.default_rng(1637 + ident)
    for a, b, density in (
        (front + 0.56, 0.583, 134),
        (rear + 0.328, 0.757, 158),
        (2.402, 0.692, 72),
    ):
        for j in range(round(density * dust)):
            x = a + rng.normal(0, 0.336)
            y = b + rng.exponential(0.113) + rng.uniform(-0.16, 0.046) + 0.16 * (x - a)
            radius = rng.uniform(0.004, 0.0315) * max(0.19, 1 - (y - b) * 1.34)
            px = int((x / 7.1 + 0.5) * w)
            py = int((1 - (y + 0.113) / 3.22) * h)
            ext = max(2, int(radius * w / 7.1 * 2 + 3))
            if min(px, py) < ext or px + ext >= w or py + ext >= h:
                continue
            sel = np.s_[py - ext : py + ext + 1, px - ext : px + ext + 1]
            dx = (s[sel] - x) / radius
            dy = (z[sel] - y) / radius
            dist = (
                np.sqrt((0.943 * dx) ** 2 + ((dy - 0.218 * dx) * 1.033) ** 2)
                + 0.39 * flake[sel]
                + 0.163 * tooth2[sel]
            )
            q = smooth((1.094 - dist) * 3.32)
            shade = (
                rgb(soil)
                + rng.uniform(-31, 29)
                + np.clip(dy, -0.9, 0.72)[..., None] * 27
                + texture[sel][..., None] * 1.31
            )
            paint[sel] = layers(paint[sel], shade, 0.917 * q)
    return png(paint)


def timber():
    # Long radial fibres curving around pin knots. Linear repeat at 96 cm.
    h, w = 128, 256
    u, v = np.meshgrid(np.arange(w, dtype="f") / w, np.arange(h, dtype="f") / h)
    drift = field(u, v, 4, 9, 133)
    v = v + 0.008 * drift
    shade = np.zeros_like(v)
    for a, b in ((0.22, 0.74), (0.397, 0.235), (0.831, 0.635)):
        dif = (u - a + 0.5) % 1 - 0.5
        off = (v - b + 0.5) % 1 - 0.5
        r = (dif / 0.054) ** 2 + (off / 0.057) ** 2
        shade -= np.exp(-3.691 * r) * 63
        v -= off * 0.797 * np.exp(-0.33 * r)
    f = field(u, v, 4, 34, 17)
    g = field(u, v, 12, 73, 83)
    rings = np.sin((v * 17 + 0.094 * drift + f * 0.13) * np.pi * 2)
    color = 242 + shade + 7 * f + 8 * g - 18 * np.maximum(0, rings) ** 6
    return png(np.stack([color + 4, color, color - 5], axis=2))


@lru_cache(maxsize=1)
def canvas():
    """Over-under weave with alternate pairs, cream warp and a grey weft."""
    x, y = np.meshgrid(np.arange(128, dtype="f") / 128, np.arange(128, dtype="f") / 128)
    u, v = x * 16 + 0.037 * field(x, y, 6, 4, 61), y * 16 + 0.026 * field(
        x, y, 8, 5, 59
    )
    p = ((u // 1 + v // 1) % 2) == 0
    thick = np.where(p, np.sin(np.pi * (u % 1)), np.sin(np.pi * (v % 1)))
    value = 219 + 27 * thick + 6 * field(x, y, 8, 29, 581) + 6 * field(x, y, 49, 7, 18)
    return png(np.stack([value + 5 * p, value + 2 * p, value - 4 * p], axis=2))


@lru_cache(maxsize=2)
def aggregate(soil):
    """Seamless four-metre ground. Broad washed patches, angled strokes,
    sparse stone flecks. Vehicle tracks are painted along the road mesh."""
    n = 256
    u, v = np.meshgrid(np.arange(n, dtype="f") / n, np.arange(n, dtype="f") / n)
    base = field(u, v, 6, 7, 116)
    cloud = field(u, v, 16, 11, 997)
    small = field(u, v, 42, 36, 39)
    chips = field(u, v, 101, 108, 237)
    grit = field(u, v, 186, 202, 621)
    drag = field(u + 0.008 * base, v - 0.021 * small, 67, 19, 33)
    if soil:
        color = (
            226 + 10 * base + 12 * cloud + 7 * small + 5 * chips + 9 * drag + 4 * grit
        )
        color += 14 * smooth((chips + grit * 0.368 - 0.46) / 0.43)
        color -= 34 * smooth((-small - 0.52 * grit - 0.35 * chips - 0.527) / 0.381)
        return png(
            np.stack([color + 8, color + 3 * small, color - 9 + 6 * base], axis=2)
        )
    color = 231 + 5 * base + 5 * cloud + 4 * drag + 10 * chips + 9 * grit
    color += 21 * smooth((small + chips * 0.61 - 0.681) / 0.29)
    color -= 36 * smooth((-chips - 0.28 * small + 0.65 * grit - 0.724) / 0.32)
    return png(np.stack([color + 2 * cloud, color + 2 * small, color + 4], axis=2))


FIELD = {"K": "Riven_bark", "U": "Canopy", "Q": "Mineral"}


@lru_cache(maxsize=1)
def straw():
    """Repeatable 1.45 m patch. Painted blades break up the pressed layers
    across the large sides of bales, without modelling thousands of hairs."""
    n = 256
    u, v = np.meshgrid(np.arange(n, dtype="f") / n, np.arange(n, dtype="f") / n)
    value = 217 + 19 * field(u, v, 9, 11, 520) + 15 * field(u, v, 13, 53, 34)
    rng = np.random.default_rng(944)
    for j in range(1351):
        angle = rng.normal(0, 0.373 if j < 1050 else 1.361)
        x, y = rng.uniform(0, n, 2)
        length = rng.uniform(13, 44)
        radius = rng.uniform(0.8, 2.48)
        bend = rng.uniform(-1.53, 1.53)
        pigment = rng.choice([158, 181, 208, 237, 245, 258, 267])
        a, b = np.cos(angle), np.sin(angle)
        w, h = int(0.5 * abs(length * a)) + 5, int(0.5 * abs(length * b)) + 5
        sy, sx = np.mgrid[int(y) - h : int(y) + h + 1, int(x) - w : int(x) + w + 1]
        t = ((sx - x) * a + (sy - y) * b) / (length * 0.5)
        z = (sy - y) * a - (sx - x) * b + bend * (1 - t * t)
        mix = np.clip(0.5 + radius * (1 - 0.572 * t * t) - abs(z), 0, 1) * np.clip(
            6 - 6 * abs(t), 0, 1
        )
        ii = (sy % n, sx % n)
        old = value[ii]
        value[ii] = old + 0.918 * mix * (pigment + z * 12 - old)
    return png(np.stack([value + 9, value - 3, value - 17], axis=2))


@lru_cache(None)
def undercoat():
    """Curved locks, built from finer and coarser strokes on a repeating tile."""
    n = 256
    u, v = np.meshgrid(np.arange(n, dtype="f") / n, np.arange(n, dtype="f") / n)
    warp = field(u, v, 6, 4, 73)
    t = u + 0.021 * warp + 0.007 * field(u, v, 17, 11, 33)
    outer = field(t, v, 71, 23, 113)
    inner = field(t, v, 147, 51, 227)
    value = 228 + 13 * outer + 12 * inner + 6 * field(t, v, 19, 11, 134)
    rng = np.random.default_rng(1021)
    for j in range(2130):
        x, y = rng.uniform(0, n, 2)
        length = rng.uniform(4, 13)
        w = rng.uniform(0.49, 1.28)
        roll = warp[int(y), int(x)] * 0.42 + rng.normal(0.0, 0.181)
        sy, sx = np.mgrid[int(y) - 14 : int(y) + 14, int(x) - 10 : int(x) + 11]
        a = (sy - y) / length
        b = (sx - x) - roll * (sy - y) - rng.uniform(-1.82, 1.82) * (1 - a * a)
        stroke = np.clip(0.42 + w * (1 - a * a) - abs(b), 0, 1) * np.clip(
            3.2 - 3.2 * abs(a), 0, 1
        )
        value[sy % n, sx % n] += rng.uniform(-37, 38) * stroke
    return png(np.stack([value + 4, value + 1, value - 2], axis=2))


TEXTURED = "PBFNSIOa" + "".join(FIELD)


@lru_cache(maxsize=3)
def groundcover(key):
    """Small workshop-made tiles. Keep silhouette and local gradients in the mesh."""
    n = 160 if key == "U" else 192
    u, v = np.meshgrid(np.arange(n, dtype="f") / n, np.arange(n, dtype="f") / n)
    base = field(u, v, 5, 6, 103)
    broad = field(u, v, 11, 13, 505)
    dots = field(u, v, 75, 89, 135)
    grain = field(u, v, 151, 165, 502)
    if key == "K":
        x = u + 0.019 * base + 0.0048 * broad + 0.0034 * dots
        plates = field(x, v, 15, 4, 112)
        fibre = field(x, v, 58, 11, 124)
        split = field(x, v, 43, 7, 13) + 0.31 * fibre
        boundary = smooth((0.054 - np.abs(split + 0.08)) * 36)
        value = 221 + 11 * base + 14 * plates + 12 * fibre + 8 * grain + 9 * dots
        value -= (30 + 14 * base) * boundary + 34 * smooth((-fibre - 0.341) * 2.86)
        value += 15 * smooth((split - 0.062) * 18) * (1 - smooth((split - 0.179) * 18))
        return png(
            np.stack([value + 6, value + 2 * base, value - 6 + 5 * broad], axis=2)
        )
    if key == "Q":
        v2 = v + 0.039 * base + 0.018 * broad + 0.003 * grain
        rake = field(u, v2, 8, 35, 411)
        gouges = smooth((-broad + 0.243 * dots - 0.356) * 3.65)
        mica = smooth((dots + 0.63 * grain - 0.562) * 6.63)
        value = (
            222 + 13 * base + 8 * grain + 8 * dots + 14 * rake - 18 * gouges + 26 * mica
        )
        return png(
            np.stack(
                [value + 2 + 8 * base, value + 3 * rake, value + 3 - 7 * base], axis=2
            )
        )
    # Fine clumps and diagonal flecks soften the facets of each branch.
    warp = u + 0.031 * base + 0.012 * broad
    a = field(warp + v, v, 59, 31, 189)
    b = field(warp - v, v, 68, 42, 394)
    shadow = smooth((-a - 0.31 * b - 0.363) * 3.074)
    high = smooth((b + 0.28 * dots - 0.451) * 5.064)
    value = (
        228
        + 11 * base
        + 12 * broad
        + 9 * dots
        + 8 * grain
        + 4 * a
        - 20 * shadow
        + 23 * high
    )
    return png(
        np.stack([value + 6 * base + 3, value + 3, value - 5 * base - 2], axis=2)
    )


def map_name(key, ident):
    if key == "a":
        return "Undercoat"
    if key == "O":
        return "Cut_straw"
    if key == "I":
        return "Print_%04d" % ident
    if key in FIELD:
        return FIELD[key]
    if key in "NS":
        return "Dry_earth" if key == "S" else "Aggregate"
    if key == "F":
        return "Canvas_duck"
    return "Coachwork_%04d" % ident if key == "P" else "Quarter_sawn"


@lru_cache(maxsize=32)
def map_png(key, ident):
    if key == "a":
        return undercoat()
    if key == "O":
        return straw()
    if key == "I":
        import clay

        assert clay.model.seed == ident
        return png(clay.model.artwork.raster())
    if key in FIELD:
        return groundcover(key)
    if key in "NS":
        return aggregate(key == "S")
    if key == "F":
        return canvas()
    return enamel(ident) if key == "P" else timber()


def install(nodes, base, bs, key, ident):
    keyname = map_name(key, ident)
    img = bpy.data.images.get(keyname)
    if not img:
        buf = map_png(key, ident)
        folder = Path(bpy.app.tempdir)
        path = folder / (keyname + ".png")
        path.write_bytes(buf)
        img = bpy.data.images.load(str(path), check_existing=False)
        img.name = keyname
        img.pack()
        img.filepath = "//" + keyname + ".png"
        path.unlink()
    tex = nodes.nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.location = (-680, -125)
    mix = nodes.nodes.new("ShaderNodeMixRGB")
    mix.blend_type = "MULTIPLY"
    mix.location = (-231, 111)
    mix.inputs[0].default_value = 1
    nodes.links.new(base.outputs[0], mix.inputs[1])
    nodes.links.new(tex.outputs[0], mix.inputs[2])
    nodes.links.new(mix.outputs[0], bs.inputs["Base Color"])


def project(piece, ident):
    # Tiled paint and timber have distinct vertices. Set UVs only there.
    data = np.zeros((len(piece.v), 2), np.float32)
    verts = np.asarray(piece.v, np.float32)
    for start, end, _, _, col in piece.shells:
        if len(col) != 7 or col[0] not in TEXTURED:
            continue
        x, y, z = verts[start:end].T
        if col[0] == "I":
            assert start in piece.mapping
        elif col[0] == "P":
            # The two sides meet at the center of each end. The small height
            # bias gives sloped faces grain without texturing the vehicle in world space.
            dist = y + np.sign(y) * (0.887 - np.abs(x)) * smooth(
                (np.abs(y) - 1.664) / 0.419
            )
            if abs(y.mean()) > 1.717 and np.ptp(x) > np.ptp(y):
                dist = y + np.sign(y.mean()) * 0.524 + x * 0.598
            height = z + 0.113 + 0.048 * (np.abs(x) - 0.77)
            if ident == 7:
                height -= 0.51
            if ident == 22:
                dist += 1.724
            if ident in range(9, 15) or ident == 22:
                dist = dist * 0.871
                height = np.minimum(height, 3.208)
            if abs(x.mean()) > 0.68 and np.ptp(y) > 0.827 and 0.31 < np.ptp(x) < 0.52:
                height += 0.477 * (np.abs(x) - 0.672)
            if np.ptp(z) < 0.37 * min(np.ptp(x), np.ptp(y)):
                height += 0.217 * x
            data[start:end, 0] = 0.5 + dist / 7.1
            data[start:end, 1] = height / 3.22
        elif col[0] == "a":
            data[start:end, 0] = (x - 0.767 * y + 0.068 * z + 0.156 * x * z) / 0.57
            data[start:end, 1] = (z + 0.533 * y + 0.163 * x - 0.212 * x * y) / 0.57
        elif col[0] == "O":
            data[start:end, 0] = (x - 0.83 * y + 0.224 * z) / 1.45
            data[start:end, 1] = (z + 0.612 * y + 0.179 * x) / 1.45
        elif col[0] in FIELD:
            scale = {"K": 0.91, "U": 1.357, "Q": 2.615}[col[0]]
            data[start:end, 0] = (x + 0.729 * y + 0.114 * z) / scale
            data[start:end, 1] = (z + 0.451 * y - 0.239 * x) / scale
        elif col[0] in "NS":
            data[start:end, 0] = (x + 0.42 * z) * 0.25
            data[start:end, 1] = (y - 0.23 * z) * 0.25
        elif col[0] == "F":
            data[start:end, 0] = (x + 0.918 * y - 0.141 * z) / 0.278
            data[start:end, 1] = (z + 0.49 * y - 0.34 * x) / 0.278
        else:
            xyz = verts[start:end]
            dims = np.ptp(xyz, axis=0)
            a, b, c = np.argsort(dims)[::-1]
            data[start:end, 0] = xyz[:, a] * 0.873 + xyz[:, c] * 0.36 + 0.37 * start
            data[start:end, 1] = (
                xyz[:, b] * 1.926 + xyz[:, c] * 0.723 + 0.253 * (start % 7)
            )
            data[start:end] -= np.floor(data[start:end].min(0))
    for start, tex in getattr(piece, "mapping", {}).items():
        data[start : start + len(tex)] = tex
    return data
