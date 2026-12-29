"""Modular architectural forms. Local front faces -Y. All lengths in metres."""

from props import *
from math import atan2, hypot, ceil


def gable(p, w, d, h, c=clay, infill=cream, e=0.367, trim=wood, courses=5):
    """Ridge parallel to Y. The datum is the top of the walls."""
    with at(p):
        a = atan2(h, w / 2)
        half = hypot(w / 2, h)
        if infill:
            poly([(-w * 0.5, 0), (0, h), (w * 0.5, 0)], 0, d, infill, F)
        for s in sides:
            with at((0, 0, h), (0, s * a, 0)):
                box(
                    (s * 0.5 * (half + e), 0, 0.017),
                    (half + e + 0.08, d + e * 2, 0.183),
                    c,
                    0.049,
                )
                if detail(
                    "Overlapping roof courses, verge boards, ridge and projecting eaves"
                ):
                    for j in range(courses):
                        q = (half + e) / courses
                        box(
                            (s * q * (j + 0.5), 0, 0.118),
                            (q + 0.025, d + 1.98 * e, 0.106),
                            tone(c, 1 - 0.034 * (j % 2)),
                            0.025,
                            (0, -s * 0.088, 0),
                        )
                    for t in sides:
                        box(
                            (s * (half + e) * 0.5, t * (d * 0.5 + e), 0.019),
                            (half + e + 0.16, 0.149, 0.244),
                            trim,
                            0.022,
                        )
                    box((s * (half + e), 0, -0.039), (0.127, d + 2 * e, 0.186), trim)
        if refined():
            cyl((0, 0, h + 0.144), 0.167, d + 2 * e + 0.192, tone(c, 1.04), Y, n=10)


def hip(p, w, d, h, c=clay, l=0.35, pagoda=0):
    """Hip cap with a ridge along X and inset ends."""
    with at(p):
        a, b = w * 0.5 + 0.319, d * 0.5 + 0.319
        m = max(0.031, w * l * 0.5)
        mesh(
            [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-m, 0, h), (m, 0, h)],
            [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4), (0, 3, 2, 1)],
            c,
        )
        box((0, 0, -0.065), (a * 2, b * 2, 0.149), c)
        if detail(
            "Raised hip seams, ridge cap, eave shadow and one step of pitched tiles"
        ):
            for s in sides:
                for t in sides:
                    stick((s * a, t * b, 0), (s * m, 0, h), 0.079, tone(c, 1.128))
                beam((-a, s * b, 0), (a, s * b, 0), 0.122, tone(c, 0.84))
                for j in range(1, 4):
                    q = j * 0.25
                    x = a * (1 - q) + m * q
                    beam(
                        (-x, s * b * (1 - q), h * q),
                        (x, s * b * (1 - q), h * q),
                        0.066,
                        tone(c, 0.959),
                    )
            stick((-m - 0.077, 0, h), (m + 0.077, 0, h), 0.112, tone(c, 1.07))


def chimney(p, w=0.812, h=2.78, c=clay, n=1):
    with at(p):
        box((0, 0, h / 2), (w, 0.783 * w, h), c, 0.053)
        box((0, 0, h - 0.087), (w * 1.224, w, 0.191), tone(c, 0.827))
        if detail("Chimney pots, soot openings, flashings and brick patches"):
            for x in row(n, w * 0.914 / n):
                cyl((x, 0, h + 0.144), w * 0.272 / n, 0.317, c, r2=w * 0.229 / n)
                cyl((x, 0, h + 0.318), w * 0.302 / n, 0.106, tone(c, 0.912))
                cyl((x, 0, h + 0.377), w * 0.173 / n, 0.018, coal)
            box((0, 0, h - 0.361), (1.081 * w, 0.876 * w, 0.071), cream)
            for s in sides:
                box(
                    (s * w * 0.159, -w * 0.394, h - 0.611 - 0.14 * s),
                    (w * 0.438, 0.039, 0.122),
                    tone(c, 1.163),
                )


def sill(p, w=1.15, n=5, c=wood, petals=coral):
    with at(p):
        box((0, -0.151, -0.118), (w, 0.359, 0.284), c, 0.044)
        box((0, -0.161, 0.015), (w + 0.084, 0.404, 0.064), tone(c, 1.161))
        if detail("Planter greenery with individual blossom clusters"):
            for j, x in enumerate(row(n, w / n)):
                z = 0.093 + 0.056 * (j % 2)
                ell(
                    (x, -0.204, z),
                    (0.639 * w / n, 0.162, 0.151),
                    leaf if j % 2 else green,
                    n=8,
                )
                ell((x, -0.324, z + 0.056), 0.08, petals if j % 3 else white, n=7)


def light_window(
    p, w=1.141, h=1.349, c=white, fill=pane, shutters=None, cross=1, box_color=None
):
    with at(p):
        box((0, -0.034, 0), (w, 0.092, h), fill, 0.022)
        for s in sides:
            box((s * w * 0.5, -0.089, 0), (0.109, 0.142, h + 0.172), c)
            box((0, -0.086, s * h * 0.5), (w + 0.119, 0.147, 0.107), c)
        if detail("Window sill, sash bars, trim, shutter boards where fitted"):
            box(
                (0, -0.135, -h * 0.5 - 0.057), (w + 0.338, 0.311, 0.104), tone(c, 0.919)
            )
            if cross:
                for x in row(cross, w / (cross + 1)):
                    box((x, -0.101, 0), (0.067, 0.093, h), c)
                box((0, -0.101, h * 0.131), (w, 0.094, 0.061), c)
            if shutters:
                for s in sides:
                    x = (w * 0.668 + 0.135) * s
                    box((x, -0.054, 0), (w * 0.29, 0.113, h + 0.062), shutters, 0.034)
                    for j in sides:
                        box(
                            (x, -0.123, j * h * 0.291),
                            (w * 0.273, 0.059, 0.101),
                            tone(shutters, 0.801),
                        )
            if box_color:
                sill((0, -0.061, -h * 0.544), w + 0.141, petals=box_color)


def door(p, w=1.241, h=2.251, c=wood, frame=cream, style="lit", step=1):
    """Front decorative door on the wall surface. Datum is threshold."""
    with at(p):
        box((0, -0.07, h * 0.5), (w, 0.169, h), c, 0.037)
        for s in sides:
            box(
                (s * (w * 0.5 + 0.051), -0.091, h * 0.5),
                (0.134, 0.218, h + 0.107),
                frame,
            )
        box((0, -0.092, h + 0.049), (w + 0.313, 0.219, 0.143), frame)
        if style == "lit":
            light_window(
                (0, -0.146, h * 0.67), 0.684 * w, 0.381 * h, frame, pane, cross=1
            )
        elif style == "arch":
            disk((0, -0.061, h - 0.01), w * 0.531, 0.17, c)
            arc((0, -0.121, h), w * 0.541, 0.081, frame)
        elif style == "plank":
            for x in row(6, w / 6):
                box(
                    (x, -0.162, h * 0.497),
                    (w * 0.15, 0.059, h * 0.978),
                    tone(c, 1 + 0.043 * sin(x * 11)),
                )
        if detail("Recessed door panel, brass knob, threshold and doorstep"):
            if style != "plank":
                box((0, -0.16, h * 0.203), (0.79 * w, 0.067, h * 0.284), tone(c, 0.89))
            ell((0.354 * w, -0.221, h * 0.447), 0.071, gilt)
            if step:
                box((0, -0.261, -0.061), (w + 0.443, 0.722, 0.187), stone, 0.041)


def rail(p, w, h=0.917, c=wood, count=None):
    with at(p):
        for s in sides:
            box((s * w * 0.5, 0, h * 0.5), (0.143, 0.143, h), c)
        for z in (0.142, h):
            box((0, 0, z), (w + 0.116, 0.128, 0.109), c)
        if detail("Separate spindles and top rail caps"):
            n = count or max(1, round(w / 0.362) - 1)
            for x in row(n, w / (n + 1)):
                box((x, 0, h * 0.526), (0.067, 0.064, h * 0.878), tone(c, 1.12))
            for s in sides:
                box((s * w * 0.5, 0, h + 0.043), (0.174, 0.177, 0.114), tone(c, 1.085))


def balcony(p, w=3.48, d=1.339, c=bark):
    with at(p):
        box((0, -0.492 * d, 0), (w + 0.194, d + 0.131, 0.213), tone(c, 1.154))
        rail((0, -d, 0.068), w, c=c)
        for s in sides:
            with at((s * w * 0.5, -d * 0.5, 0.068), (0, 0, P / 2)):
                rail(O, d, c=c)
            if detail("Cantilever knee braces"):
                beam(
                    (s * w * 0.372, 0, -0.874),
                    (s * w * 0.372, -0.781 * d, -0.083),
                    0.161,
                    c,
                )


def awning(p, w, d=1.257, c=red, n=9, tilt=0.281):
    with at(p):
        for j, x in enumerate(row(n, w / n)):
            k = c if j % 2 == 0 else white
            box(
                (x, -0.5 * d * cos(tilt), -d * 0.5 * sin(tilt)),
                (w / n + 0.005, d, 0.127),
                k,
                0.028,
                (tilt, 0, 0),
            )
            if detail(
                "Striped canvas, folded hem, curved scallops and suspension bars"
            ):
                box(
                    (x, -d * cos(tilt), -d * sin(tilt) - 0.06), (w / n, 0.079, 0.176), k
                )
                ell(
                    (x, -d * cos(tilt), -d * sin(tilt) - 0.149),
                    (0.503 * w / n, 0.038, 0.136),
                    k,
                    n=8,
                )
        for s in sides:
            stick(
                (s * w * 0.463, -0.011, -d * 0.797),
                (s * w * 0.463, -d * 0.911, -d * sin(tilt) - 0.103),
                0.044,
                gun,
            )


def endwall(w, d, z, h, c, baseheight=0.43, basecolor=stone):
    box((0, 0, z + h * 0.5), (w, d, h), c, 0.052)
    if baseheight > 0:
        box(
            (0, 0, z + baseheight * 0.5),
            (w + 0.085, d + 0.085, baseheight),
            basecolor,
            0.036,
        )


def shutters(p, w, d, h, n=11, c=teal):
    with at(p):
        box((0, -0.074, h / 2), (w, 0.158, h), iron)
        for s in sides:
            box(
                (s * (w * 0.5 + 0.108), -0.141, h * 0.511),
                (0.236, 0.291, h * 1.026),
                tone(c, 0.725),
            )
        for z in row(n, h / n):
            box((0, -0.153, h * 0.5 + z), (w, 0.122, 0.947 * h / n), c)
        if detail(
            "Loading shutter cassette, guide rails, vision panels and rubber strip"
        ):
            box((0, -0.121, h + 0.096), (w + 0.517, 0.503, 0.403), tone(c, 0.843))
            box((0, -0.176, 0.075), (w, 0.191, 0.153), tire)
            for x in row(3, w * 0.291):
                box((x, -0.216, h * 0.681), (w * 0.254, 0.069, h * 0.167), navy)
                box((x, -0.245, h * 0.683), (w * 0.227, 0.037, h * 0.129), ice)
            for s in sides:
                box((s * (w * 0.5 + 0.103), -0.289, 0.487), (0.216, 0.091, 0.941), gold)
                for z in row(3, 0.248):
                    box(
                        (s * (w * 0.5 + 0.104), -0.348, z + 0.5),
                        (0.217, 0.039, 0.127),
                        coal,
                    )


def flat_top(p, w, d, c=stone):
    with at(p):
        box((0, 0, 0), (w + 0.35, d + 0.35, 0.269), c, 0.042)
        if detail("Roof coping, parapet cap and recessed roofing felt"):
            box((0, 0, 0.148), (w - 0.24, d - 0.242, 0.073), slate)
            for t in sides:
                box((t * w * 0.5, 0, 0.21), (0.144, d + 0.183, 0.331), c)
                box((0, t * d * 0.5, 0.212), (w + 0.124, 0.162, 0.333), c)


def porch(p, w, d, h=2.734, c=wood, roof=clay, style=0):
    with at(p):
        box((0, -d / 2, 0.027), (w + 0.24, d + 0.192, 0.218), oak)
        for s in sides:
            box((s * (w / 2 - 0.103), -d + 0.089, h * 0.5), (0.159, 0.173, h), c)
        if style:
            gable((0, -d / 2, h), w, d, 0.876, roof, c, e=0.216, courses=3)
        else:
            box(
                (0, -d / 2, h + 0.19),
                (w + 0.43, d + 0.315, 0.203),
                roof,
                0.048,
                (0.21, 0, 0),
            )
        if detail(
            "Porch knees, overhanging deck, side rails and broad timber doorstep"
        ):
            for s in sides:
                beam(
                    (s * (w / 2 - 0.103), -d + 0.084, h - 0.673),
                    (s * (w / 2 - 0.746), -d + 0.084, h),
                    0.133,
                    c,
                )
                with at((s * (w / 2 - 0.095), -d * 0.5, 0.092), (0, 0, P / 2)):
                    rail(O, d - 0.119, 0.772, c)
            box((0, -d - 0.279, -0.043), (1.904, 0.444, 0.186), stone)


def side_windows(w, d, z, n, h=1.249, c=ivory, fill=pane, shutter=None):
    for s in sides:
        with at((s * w * 0.5, 0, z), (0, 0, s * P / 2)):
            for x in row(n, d / (n + 0.271)):
                light_window(
                    (x, 0, 0), min(1.24, d / (n + 0.4) * 0.61), h, c, fill, shutter
                )


def timer_lamp(p, c=iron):
    with at(p):
        box((0, -0.158, 0), (0.246, 0.228, 0.364), lamp)
        for s in sides:
            box((0, -0.157, s * 0.21), (0.298, 0.304, 0.081), c)
        cyl((0, -0.158, 0.287), 0.241, 0.179, c, r2=0.052, n=6)


def building_socket(p):
    socket("Entry", p)
    note(ground=0)
