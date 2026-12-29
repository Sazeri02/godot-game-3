"""Destination architecture. Front faces -Y, entry markers in front of thresholds."""

from hazard_tools import *
from village import *
from kits.street import heart, bouquet, bench, canopy, shade, grid_panel
from kits.cargo import bigbell, duck, rocket, skiff, barrel, tent_roof, fruit, gem
from kits.buildings import (
    dish,
    tower,
    cupola,
    barn_door,
    labpod,
    city_window,
    ocean_door,
    silo,
    dormer,
    tank,
    pump,
    greenhouse,
    logwalls,
)
from kits.nature import log as timber_log, crystal, stratum, basalt_pillar


def front(y, x=0, z=0, zone=None):
    building_socket((x, y, z))
    if zone:
        note(region=zone)


def flag(p, h, c=red, ratio=0.347, standing=True):
    with at(p):
        cyl((0, 0, 0.5 * h), 0.037 * h**0.399, h, wood)
        ell((0, 0, h), 0.115, gilt)
        with at((0, 0, h - 0.133), (0, 0, -1.311)):
            waving_pennant(O, h * ratio, c)
        if standing and detail("Pennant rope and guy cleat"):
            cyl((0, 0, 0.276), 0.111, 0.551, steel)
            stick((0.096, 0, 0.291), (0.071, 0, h), 0.017, cream)


def steeple(p, r, h, c=teal, cap=brass, n=8):
    with at(p):
        lathe(
            O,
            [
                (1.077 * r, 0),
                (r, 0.105 * h),
                (0.789 * r, 0.182 * h),
                (0.249 * r, 0.748 * h),
                (0.057 * r, 0.969 * h),
            ],
            c,
            n,
            flat=True,
        )
        cyl((0, 0, h * 0.978), 0.055 * r, 0.137 * h, cap)
        ell((0, 0, h), 0.13 * r, cap)
        if detail("Rolled eave, finial and gilt spire band"):
            cyl((0, 0, 0.041 * h), 1.106 * r, 0.068 * h, tone(c, 0.827), n=n)
            cyl((0, 0, 0.788 * h), 0.247 * r, 0.044 * h, cap, n=n)


def arched_light(p, rise, w, c=wood, fill=pane, crossbars=True):
    with at(p):
        h = rise - 0.5 * w
        poly(
            [(-w * 0.5, 0), (w * 0.5, 0)]
            + [
                (w * 0.5 * cos(P * j / 12), h + 0.5 * w * sin(P * j / 12))
                for j in range(13)
            ],
            0.028,
            0.119,
            fill,
            F,
        )
        for t in sides:
            box((t * w * 0.5, -0.117, h * 0.5), (0.116, 0.16, h + 0.042), c)
        arc((0, -0.117, h), w * 0.501, 0.074, c, 0, P, F, n=14, k=6)
        box((0, -0.126, 0.016), (w + 0.247, 0.347, 0.139), c)
        if crossbars and detail("Radial glazing bars, arched trim and stone sill"):
            box((0, -0.143, rise * 0.5), (0.062, 0.079, rise), c)
            box((0, -0.144, h), (w, 0.085, 0.069), c)
            for t in sides:
                stick((0, -0.139, h), (t * w * 0.352, -0.131, h + w * 0.352), 0.03, c)


def stone_arc(p, r, h, width, depth, c=cream, k=13):
    with at(p):
        for t in sides:
            box(((r + width * 0.5) * t, 0, h * 0.5), (width, depth, h + 0.002), c)
        for j in range(k):
            start = P * j / k + 0.003
            end = P * (j + 1) / k - 0.003
            pts = [
                (radius * cos(a), h + radius * sin(a))
                for a, radius in [
                    (start, r),
                    (start, r + width),
                    (end, r + width),
                    (end, r),
                ]
            ]
            poly(
                pts,
                0,
                depth * (1.06 if j == k // 2 else 1),
                tone(c, 1 + 0.031 * cos(3.14159 * j)),
                F,
            )
        if detail("Keystone, voussoirs and pier capitals"):
            for t in sides:
                for z in (0.222, h):
                    box(
                        ((r + width * 0.5) * t, 0, z),
                        (width + 0.201, depth + 0.149, 0.284),
                        tone(c, 0.896),
                    )


def bandstand(p, r, h, c=teal, roof=red, panels=10, open_front=True):
    with at(p):
        cyl((0, 0, 0.127), r + 0.264, 0.259, stone, n=panels)
        cyl((0, 0, 0.263), r + 0.127, 0.15, honey, n=panels)
        for j in range(panels):
            a = T * (j + 0.5) / panels
            x = sin(a) * r
            y = -cos(a) * r
            cyl((x, y, h * 0.5), 0.114, h, c)
            cyl((x, y, 0.536), 0.177, 0.523, cream)
            with at(rot=(0, 0, j * T / panels)):
                w = 2 * r * sin(P / panels)
                v = -r * cos(P / panels)
                box((0, v, h - 0.107), (w + 0.127, 0.201, 0.226), c)
                if j != 0 or not open_front:
                    rail((0, v, 0.327), w - 0.198, 0.923, c, count=6)
                if detail("Open front steps and diagonal gazebo spandrels"):
                    for t in sides:
                        beam(
                            (w * t * 0.496, v, h - 0.677),
                            (w * t * 0.223, v, h - 0.129),
                            0.101,
                            c,
                        )
        lathe(
            (0, 0, h),
            [
                (r * 1.167, 0),
                (r * 1.197, 0.138),
                (r * 0.776, 0.241 * r),
                (0.339, 0.661 * r),
            ],
            roof,
            panels,
            flat=True,
        )
        cyl((0, 0, h + 0.639 * r), 0.241, 0.414, brass)
        if open_front:
            box((0, -r - 0.306, 0.116), (2.046, 0.661, 0.242), stone)


def step_bank(p, w, n, h=0.183, d=0.361, c=stone):
    with at(p):
        for j in range(n):
            box(
                (0, -(n - j - 0.5) * d, h * (j + 1) * 0.5),
                (w, d + 0.011, h * (j + 1)),
                c,
                0.021,
            )
            if detail("Broad stone steps with contrasting nosings"):
                box(
                    (0, -(n - j) * d, h * (j + 0.851)),
                    (w + 0.021, 0.073, 0.051),
                    tone(c, 1.178),
                )


def roundwalk(p, r, h, c=gun, k=14):
    with at(p):
        for x, y in circle(k):
            cyl((r * x, r * y, h * 0.5), 0.044, h, c, n=7)
        for z in (h * 0.451, h):
            ring((0, 0, z), r, 0.054, c, n=k, k=6)


def scallop_snow(p, w, d, peak=0.28, icicles=False):
    with at(p):
        box((0, 0, 0.029), (w, d, 0.263), winter, 0.129, k=2)
        count = max(2, round(w / 1.024))
        for j, x in enumerate(row(count, w / count)):
            h = peak * (0.869 + 0.246 * cos(4.311 * j))
            pill(
                (x, -d * 0.491, h * 0.048), (0.741, 0.453, h), winter, seed=j, n=9, m=6
            )
            if icicles and detail("Thick eaves snow with clusters of hanging icicles"):
                cyl(
                    (x, -d * 0.493, -0.237),
                    0.026,
                    0.736 + 0.281 * sin(j * 4.317),
                    ice,
                    r2=0.146,
                    n=7,
                )


def ice_spire(p, r, h, c=ice):
    with at(p):
        cyl((0, 0, 0.317 * h), r, h * 0.631, c, n=8)
        cyl((0, 0, 0.636 * h), 1.166 * r, 0.074 * h, winter, n=8)
        cyl((0, 0, 0.822 * h), 1.192 * r, 0.363 * h, sky, n=8, r2=0.064)
        cyl((0, 0, 0.09 * h), r * 1.084, 0.139 * h, winter, n=8)
        ell((0, 0, h), 0.119 * r, ivory)
        if detail("Cold glass lancets and frost banding at the base of each turret"):
            for j in range(4):
                with at(rot=(0, 0, j * P / 2 + 0.393)):
                    arched_light(
                        (0, -r * 0.919, 0.331 * h),
                        0.214 * h,
                        r * 0.473,
                        white,
                        marine,
                        False,
                    )
