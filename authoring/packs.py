"""Rear equipment, built from the outside looking in.

Local -Y is the outward face before turning around the shoulder mount. The
oval sockets on the back pad accept the same two loops on every jacket.
"""

from handprops import *

HARNESS = "493027"
BRIDLE = "693822"
SADDLE = "a45427"
CHAMOIS = "f7cb7c"
LINEN = "e4d9b3"


def stitches(a, b, c=CHAMOIS, step=0.014, r=0.0015):
    a, b = V(a), V(b)
    n = max(1, int((a - b).length / step))
    for j in range(n):
        stick(a.lerp(b, (j + 0.131) / n), a.lerp(b, (j + 0.714) / n), r, c, n=5)


def loop_handle(p, w, z, c, hw=0.017):
    with at(p):
        path = bez(
            [
                (-w * 0.5, 0, 0),
                (-w * 0.5, 0, z * 1.331),
                (w * 0.5, 0, z * 1.331),
                (w * 0.5, 0, 0),
            ],
            11,
        )
        flute(path, hw, c, hw * 0.59, right=Y, n=8, q=0.7)


def catch(p, w=0.035, metal=brass, leather=BRIDLE):
    """Stamped roller and tongue on a leather tab, in front elevation."""
    with at(p, scale=w / 0.035):
        gasket(O, 0.049, 0.037, 0.008, 0.0041, metal, n=2, k=6)
        box((0, 0.004, 0), (0.038, 0.012, 0.06), leather, 0.004)
        cyl((0, 0, -0.018), 0.006, 0.037, metal, X, b=0.001, n=10)
        stick((0, -0.006, -0.018), (0, -0.004, 0.017), 0.0029, metal, n=7)
        disk((0, -0.002, 0.025), 0.0038, 0.003, gilt, n=8, b=0.0005)


@contextmanager
def kit(c=HARNESS, rail=0.05):
    socket("BackPin", O)
    with at(rot=(0, 0, P)):
        # Origin is on the upholstered contact face. Local glass and metal
        # parts stay within the footprint of this pad at shoulder height.
        box(
            (0, -rail * 0.5 - 0.006, 0),
            (0.238, rail - 0.012, 0.238),
            weave(c),
            min(rail * 0.369, 0.021),
            k=2,
        )
        for s in sides:
            box(
                (s * 0.071, -0.013, 0.0),
                (0.046, 0.021, 0.194),
                "R" + tone(c, 0.693)[-6:],
                0.01,
            )
            for z in [0.065, -0.065]:
                ring((s * 0.071, -0.0033, z), 0.012, 0.003, brass, Y, n=12, k=5)
                disk((s * 0.071, -0.00255, z), 0.005, 0.005, iron, n=8)
        yield


def mail_pouch(c="b66234", leather="763a23", band="265582"):
    with kit(leather, 0.069):
        press(
            (0, -0.137, 0),
            [
                (-0.266, 0.394, 0.163, 0.048),
                (-0.25, 0.465, 0.181, 0.053),
                (-0.19, 0.481, 0.199, 0.044),
                (-0.017, 0.475, 0.188, 0.037),
                (0.038, 0.458, 0.181, 0.032),
                (0.051, 0.439, 0.16, 0.025),
            ],
            "R" + leather,
        )
        # Raised channel for the last letter in the round, behind the flap.
        box((0, -0.075, 0.076), (0.415, 0.068, 0.101), weave(band), 0.017, k=2)
        for s in sides:
            with at((0.206 * s, -0.133, 0.007)):
                strip(
                    [(0, 0, 0), (0.031 * s, -0.01, 0.065), (0.014 * s, -0.01, 0.097)],
                    0.036,
                    0.02,
                    leather,
                    right=Y,
                )
                ring((0.011 * s, 0, 0.109), 0.033, 0.006, brass, X, n=16, k=6)
                cyl((0.022 * s, 0, 0.039), 0.01, 0.019, brass, X, n=11)
        # The bottom of the visible letter is a shade above the pocket
        # lining. Its pull tab can clear the mouth of the pouch.
        box((0, -0.193, 0.084), (0.414, 0.037, 0.113), leather, 0.014)
        for s in sides:
            box((0.191 * s, -0.143, 0.09), (0.025, 0.091, 0.102), leather, 0.008)
        with limb("Post", (0, -0.143, 0.142), "y", [0, 0.219], "slide"):
            box((0, -0.142, 0.124), (0.316, 0.036, 0.144), "e6b88c", 0.01)
            for i, color in enumerate(["edc972", "54769a", "f9eed7"]):
                x, y, z = [
                    (-0.021, -0.129, 0.152),
                    (0.018, -0.142, 0.163),
                    (0, -0.158, 0.139),
                ][i]
                with at((x, y, z), (0, [-0.042, 0.047, -0.031][i], 0)):
                    box(O, (0.288, 0.011, 0.152), color, 0.004)
                    for s in sides:
                        beam(
                            (s * 0.141, -0.005, 0.074),
                            (0, -0.005, -0.002),
                            0.005,
                            "aa7550",
                            0.001,
                        )
                    box((0.109, -0.006, 0.041), (0.037, 0.004, 0.049), PARCHMENT, 0.001)
                    box((0.109, -0.008, 0.041), (0.028, 0.003, 0.04), MAIL_RED, 0.001)
        box((0, -0.227, -0.077), (0.471, 0.069, 0.273), "R" + c, 0.028, k=2)
        box((0, -0.223, 0.052), (0.476, 0.084, 0.164), c, 0.031, k=2)
        flat_panel((0, -0.263, 0.028), 0.467, 0.202, 0.016, 0.042, "R" + c)
        gasket((0, -0.272, 0.028), 0.448, 0.188, 0.036, 0.0037, leather)
        stitches((-0.173, -0.271, -0.057), (0.173, -0.271, -0.057))
        for s in sides:
            x = s * 0.156
            box((x, -0.253, -0.086), (0.047, 0.037, 0.198), leather, 0.014)
            flap = [
                (x, -0.183, 0.117),
                (x, -0.239, 0.138),
                (x, -0.266, 0.122),
                (x, -0.278, 0.097),
                (x, -0.278, -0.094),
                (x, -0.274, -0.137),
            ]
            strip(flap, 0.036, 0.011, leather)
            catch((x, -0.286, -0.076), 0.04, brass, leather)
            for z in [-0.125, 0.079]:
                disk((x, -0.284, z), 0.0076, 0.006, brass, n=10, b=0.001)
        flight_badge((0, -0.274, 0.014), 1.126, None, brass, band)
        box((0, -0.257, -0.14), (0.126, 0.014, 0.051), leather, 0.006)
        with ticket("ffd583", 144, 64) as a:
            a.text("54261d", "R - 08", 50, 50, 77, 51, 1.3)
        plate((0, -0.266, -0.14), 0.104, 0.034, 0.006, 0.005, brass, bevel=0.001)


def postal_satchel():
    mail_pouch()
    note(clearance=["Post"])
    edit(
        "Layer a double-gusset mail pouch with rolled brass catches and the winged parcel badge. Give Route 08 a visible bundle of stamped letters that slides out of its own pocket."
    )


def roll_bed(p, w, r, c, strap=BRIDLE):
    with at(p, axes(X)):
        cyl(O, r, w, weave(c), b=0.011, n=24)
        for s in sides:
            pts = [
                (
                    (0.009 + f * 0.887 * r) * cos(15 * f),
                    (0.009 + f * 0.887 * r) * sin(15 * f),
                    s * w * 0.5,
                )
                for f in np.arange(0, 1, 0.0156)
            ]
            tube(pts, 0.0039, weave(tone(c, 0.651)), n=6)
            ring(
                (0, 0, s * (0.5 * w - 0.022)),
                r,
                0.0038,
                weave(tone(c, 1.214)),
                Z,
                n=20,
                k=6,
            )
            cyl((0, 0, s * w * 0.291), r + 0.005, 0.043, strap, n=24, b=0.003)
    for s in sides:
        x = p[0] + s * w * 0.291
        y = p[1] + r
        z = p[2]
        box((x, y, z - 0.053), (0.036, 0.018, 0.156), strap, 0.005)
        catch((x, p[1] - r - 0.009, z), 0.036, brass, strap)


def enamel_flask(p, c, top):
    with at(p):
        turned(
            O,
            [
                (0.039, -0.123),
                (0.049, -0.119),
                (0.052, -0.108),
                (0.053, 0.039),
                (0.049, 0.068),
                (0.034, 0.086),
                (0.03, 0.093),
            ],
            gloss(c),
            n=18,
        )
        turned(O, [(0.026, 0.083), (0.028, 0.087), (0.027, 0.13)], chrome, n=18)
        with at((0, 0, 0.128)):
            knurl(0.037, 0, 0.032, top, 15)
            ring((0, 0, 0.021), 0.022, 0.004, brass, Y, n=15, k=6)
        for z in (-0.105, 0.041):
            ring((0, 0, z), 0.052, 0.0027, chrome, Z, n=18, k=6)


def trail_pack(c="237772", accent="da652b", leather=BRIDLE):
    dark = tone(c, 0.726)
    with kit(leather, 0.075):
        sections(
            [
                (-0.342, 0.146, 0.079, -0.17),
                (-0.325, 0.166, 0.094, -0.169),
                (-0.237, 0.2, 0.117, -0.169),
                (-0.111, 0.201, 0.129, -0.165),
                (0.036, 0.194, 0.126, -0.158),
                (0.134, 0.186, 0.116, -0.162),
                (0.187, 0.145, 0.083, -0.171),
            ],
            weave(c),
            n=20,
            q=0.509,
        )
        press(
            (0, -0.169, -0.36),
            [
                (0.0, 0.298, 0.174, 0.04),
                (0.007, 0.352, 0.194, 0.051),
                (0.027, 0.395, 0.22, 0.056),
                (0.081, 0.401, 0.243, 0.053),
            ],
            leather,
            n=3,
        )
        # Twin frame stays terminate below the bedroll.
        for s in sides:
            x = 0.149 * s
            cyl((x, -0.063, -0.04), 0.014, 0.519, gun, n=11, b=0.002)
            box((x, -0.071, 0.126), (0.041, 0.064, 0.053), leather, 0.01)
            box((x, -0.078, -0.224), (0.041, 0.068, 0.039), leather, 0.009)
        box((0, -0.283, -0.181), (0.332, 0.135, 0.229), weave(dark), 0.054, k=3)
        gasket((0, -0.336, -0.184), 0.307, 0.213, 0.041, 0.0056, PARCHMENT)
        flat_panel((0, -0.34, -0.181), 0.293, 0.197, 0.027, 0.039, weave(c))
        box((0, -0.356, -0.117), (0.217, 0.016, 0.015), leather, 0.005)
        box(
            (0.072, -0.366, -0.128),
            (0.029, 0.014, 0.041),
            brass,
            0.004,
            rot=(0, -0.17, 0.0),
        )
        # Trail patch showing a pine, the pass, and the rising sun.
        with ticket("f9cb62", 192, 192) as a:
            a.disk("f8edd2", 50, 50, 47)
            a.disk("e8ad49", 50, 50, 43)
            a.disk("fff2b8", 59, 70, 13)
            a.fill(
                "415c62",
                [(8, 42), (38, 75), (79, 33), (91, 37), (82, 16), (54, 6), (28, 11)],
            )
            a.fill(
                "ffefcd", [(27, 62), (38, 75), (56, 56), (43, 62), (39, 55), (35, 62)]
            )
            a.fill(
                "509173",
                [(14, 29), (32, 38), (62, 29), (90, 43), (81, 18), (48, 6), (24, 14)],
            )
            for x, y in [(61, 17), (76, 26)]:
                for i in [0, 1, 2]:
                    v = y + 10 * i
                    a.fill(
                        "14393a",
                        [(x - 10 + i * 2, v), (x, v + 20 - i * 2), (x + 10 - i * 2, v)],
                    )
        plate((0, -0.355, -0.207), 0.124, 0.124, 0.006, 0.061, leather, bevel=0.001)
        box((0, -0.179, 0.073), (0.406, 0.272, 0.177), weave(c), 0.052, k=2)
        tube(
            bez(
                [
                    (-0.169, -0.305, 0.024),
                    (-0.122, -0.326, 0.012),
                    (0.119, -0.326, 0.009),
                    (0.171, -0.303, 0.02),
                ],
                11,
            ),
            0.006,
            weave(dark),
            n=6,
        )
        for s in sides:
            x = 0.119 * s
            strip(
                [
                    (x, -0.139, 0.144),
                    (x, -0.261, 0.159),
                    (x, -0.302, 0.139),
                    (x, -0.316, 0.101),
                    (x, -0.319, -0.014),
                    (x, -0.292, -0.081),
                ],
                0.038,
                0.013,
                leather,
            )
            catch((x, -0.324, 0.038), 0.033, brass, leather)
        enamel_flask((0.229, -0.176, -0.103), "22699c", gun)
        box((0.222, -0.169, -0.219), (0.152, 0.162, 0.192), weave(c), 0.044, k=2)
        box((-0.211, -0.169, -0.132), (0.108, 0.164, 0.284), weave(c), 0.03, k=2)
        for s in sides:
            box((s * 0.232, -0.172, -0.098), (0.102, 0.159, 0.028), leather, 0.009)
        box((-0.229, -0.181, -0.025), (0.094, 0.181, 0.077), weave(dark), 0.023)
        roll_bed((0, -0.19, 0.241), 0.573, 0.096, accent, leather)


def camping_pack():
    trail_pack()
    edit(
        "Hang a rolled sleeping mat, enamel flask and side pouch from a tubular frame. Sew a sunrise trail patch onto the canvas map pocket and thread two straps through the flap."
    )


def air_rig(col="f6bc30", case="304051", strap="262433"):
    """A twin-bottle breathing set. Separate valves travel in their yokes."""
    with kit(strap, 0.052):
        plate0 = 0.375
        box((0, -0.064, -0.047), (plate0, 0.063, 0.498), case, 0.024, k=2)
        for s in sides:
            box((s * 0.118, -0.077, -0.025), (0.084, 0.042, 0.538), iron, 0.019)
            for z in [0.05, -0.212]:
                box((s * 0.113, -0.107, z), (0.174, 0.071, 0.051), strap, 0.013)
        for i in range(6):
            box((0, -0.035, 0.088 - 0.055 * i), (0.342, 0.023, 0.034), gun, 0.011)
        for s in sides:
            x = s * 0.139
            with at((x, -0.211, -0.062)):
                turned(
                    O,
                    [
                        (0.046, -0.265),
                        (0.077, -0.259),
                        (0.103, -0.235),
                        (0.113, -0.202),
                        (0.114, -0.141),
                        (0.114, 0.163),
                        (0.109, 0.2),
                        (0.092, 0.226),
                        (0.067, 0.248),
                        (0.035, 0.256),
                    ],
                    gloss(col),
                    n=22,
                )
                turned(
                    O,
                    [
                        (0.072, -0.281),
                        (0.102, -0.279),
                        (0.113, -0.267),
                        (0.119, -0.244),
                        (0.119, -0.219),
                        (0.115, -0.212),
                    ],
                    "R" + strap,
                    n=20,
                )
                ring((0, 0, -0.225), 0.118, 0.004, steel, Z, n=20, k=6)
                cyl((0, 0, 0.254), 0.041, 0.031, chrome, b=0.004, n=14)
                box((0, 0, 0.283), (0.074, 0.072, 0.049), brass, 0.009)
                cyl((s * 0.043, 0, 0.285), 0.011, 0.062, steel, X, b=0.002, n=11)
                with limb("Valve" + sign(-s), (s * 0.069, 0, 0.285), "x", [-178, 178]):
                    with at((s * 0.086, 0, 0.285), axes(X)):
                        knurl(0.036, 0, 0.021, "a52b29", 11)
                        box(
                            (0.015, 0, 0.0118 * s),
                            (0.019, 0.008, 0.004),
                            PARCHMENT,
                            0.001,
                        )
                for z in (-0.15, 0.112):
                    cyl((0, 0, z), 0.12, 0.054, "R" + strap, n=22, b=0.003)
                    cyl((0, 0, z), 0.121, 0.013, "dddbc0", n=22, b=0.002)
                    box((s * 0.122, 0, z), (0.014, 0.079, 0.048), steel, 0.005)
                    box((s * 0.133, 0, z), (0.011, 0.056, 0.029), gun, 0.003)
                cyl((0, 0, 0.192), 0.113, 0.023, "e68c1d", n=22, b=0.003)
                # A small enamel tag on each cylinder. Keep the dial on
                # the outside face so a companion can see the pressure.
                disk((0, -0.113, -0.023), 0.066, 0.013, case, n=20, b=0.004)
                with ticket("f7eac6", 128, 128) as a:
                    a.text(case, "AIR", 50, 60, 68, 29, 1.128)
                    a.rect("ac2d20", 50, 33, 55, 6, 1)
                plate((0, -0.12, -0.023), 0.107, 0.107, 0.005, 0.053, case, bevel=0.001)
            hose = bez(
                [
                    (x, -0.193, 0.221),
                    (0.374 * s, -0.076, 0.274),
                    (0.339 * s, -0.138, -0.076),
                    (0.295 * s, -0.164, -0.183),
                ],
                12,
            )
            hose += bez(
                [
                    (0.295 * s, -0.164, -0.183),
                    (0.266 * s, -0.176, -0.283),
                    (0.251 * s, -0.166, -0.225),
                    (0.215 * s, -0.167, -0.203),
                ],
                6,
            )[1:]
            tube(hose, 0.013, strap, n=9)
            for p in [hose[1], hose[-3]]:
                ell(p, 0.016, brass, n=10, m=5)
        box((0, -0.211, 0.222), (0.267, 0.04, 0.034), gun, 0.006)
        disk((0, -0.234, 0.219), 0.052, 0.039, case, n=20, b=0.004)
        disk((0, -0.255, 0.219), 0.043, 0.009, PARCHMENT, n=20, b=0.003)
        arc((0, -0.26, 0.219), 0.034, 0.004, green, 0.21, 1.733, F, 9, 5)
        arc((0, -0.26, 0.219), 0.034, 0.004, "b62225", 1.914, 2.893, F, 7, 5)
        stick((0, -0.263, 0.219), (0.015, -0.263, 0.246), 0.0031, case, 0.0018, n=7)
        disk((0, -0.262, 0.219), 0.007, 0.007, brass, n=10)


def air_tanks():
    air_rig()
    note(clearance=["Valve_L", "Valve_R"])
    edit(
        "Nest two domed air bottles in rubber shoes and route the flex hoses around the frame. Put a pressure gauge on the manifold and give each valve a separate handwheel."
    )


def rescue_bag(c="c63324", edge="672339", light="f7e5bd"):
    with kit(edge, 0.067):
        press(
            (0, -0.164, -0.043),
            [
                (-0.248, 0.381, 0.147, 0.044),
                (-0.228, 0.452, 0.213, 0.06),
                (-0.192, 0.477, 0.237, 0.069),
                (0.167, 0.474, 0.234, 0.069),
                (0.201, 0.449, 0.207, 0.064),
                (0.219, 0.39, 0.152, 0.041),
            ],
            weave(c),
            n=6,
        )
        for s in sides:
            x = 0.185 * s
            strap = [
                (x, -0.081, 0.129),
                (x, -0.123, 0.17),
                (x, -0.216, 0.17),
                (x, -0.261, 0.146),
                (x, -0.276, 0.104),
                (x, -0.281, -0.192),
                (x, -0.264, -0.235),
                (x, -0.216, -0.276),
                (x, -0.123, -0.279),
                (x, -0.083, -0.243),
            ]
            strip(strap, 0.051, 0.016, weave(edge))
            strip(
                [
                    (x, y - 0.009, z + 0.006 if z > 0 else z - 0.005)
                    for x, y, z in strap
                ],
                0.026,
                0.004,
                weave("f4b324"),
            )
            box(
                (0.236 * s, -0.16, -0.075),
                (0.069, 0.14, 0.221),
                weave(edge),
                0.026,
                k=2,
            )
            box((0.259 * s, -0.163, -0.073), (0.029, 0.128, 0.041), light, 0.007)
            for j in range(2):
                x = s * 0.231
                pos = (x, -0.19 + 0.061 * j, 0.063)
                cyl(pos, 0.026, 0.117, weave(light), b=0.004, n=13)
                for z in [0.068, 0.12]:
                    cyl((x, pos[1], z), 0.0266, 0.009, edge, n=13, b=0.001)
        box((0, -0.283, -0.062), (0.334, 0.113, 0.337), weave(c), 0.041, k=3)
        gasket((0, -0.319, -0.062), 0.321, 0.327, 0.049, 0.006, weave(edge))
        gasket((0, -0.34, -0.062), 0.281, 0.275, 0.037, 0.004, weave(light))
        gasket((0, -0.331, 0.087), 0.047, 0.023, 0.011, 0.005, gun)
        box(
            (0.008, -0.345, 0.082),
            (0.03, 0.027, 0.039),
            steel,
            0.005,
            rot=(0.2, -0.35, 0.0),
        )
        # The rescue service uses a white heartbeat on a red heart.
        with ticket(c, 256, 256) as a:
            a.disk(light, 50, 50, 49)
            a.disk(c, 35, 58, 20)
            a.disk(c, 65, 58, 20)
            a.fill(
                c,
                [
                    (16, 51),
                    (24, 64),
                    (50, 65),
                    (76, 64),
                    (84, 51),
                    (77, 39),
                    (50, 17),
                    (23, 39),
                ],
            )
            a.line(
                light,
                4,
                (13, 50),
                (33, 50),
                (39, 57),
                (45, 41),
                (54, 65),
                (59, 50),
                (88, 50),
            )
        plate((0, -0.341, -0.062), 0.223, 0.223, 0.009, 0.11, edge, bevel=0.0016)
        for s in sides:
            box((s * 0.104, -0.165, 0.182), (0.039, 0.069, 0.049), edge, 0.01)
            cyl((s * 0.104, -0.165, 0.207), 0.026, 0.036, gun, X, b=0.005, n=14)
        cyl((0, -0.165, 0.208), 0.007, 0.267, chrome, X, n=11, b=0.001)
        with limb("Carry", (0, -0.165, 0.208), "x", [-88, 88]):
            for s in sides:
                with at((0.069 * s, -0.165, 0.208), axes(X)):
                    turned(
                        O,
                        [
                            (0.009, -0.012),
                            (0.021, -0.012),
                            (0.021, 0.012),
                            (0.009, 0.012),
                        ],
                        steel,
                        n=14,
                        closed=True,
                    )
                beam(
                    (0.07 * s, -0.165, 0.222),
                    (0.071 * s, -0.165, 0.297),
                    0.021,
                    steel,
                    0.005,
                )
            cyl((0, -0.165, 0.296), 0.021, 0.163, edge, X, b=0.006, n=15)
            for i in range(-3, 4):
                cyl(
                    (0.016 * i, -0.165, 0.296), 0.022, 0.009, "8d3031", X, b=0.002, n=13
                )


def rescue_bundle():
    rescue_bag()
    note(clearance=["Carry"])
    edit(
        "Stow rolled dressings in two side pockets and put the rescue service heartbeat on the front. Thread reflective strips over the top seam and let the handle fold to either side."
    )


def twin_jets(c="db4f22", top="M9fb9ca", edge=NIGHT):
    with kit(edge, 0.061):
        box((0, -0.085, -0.003), (0.422, 0.1, 0.392), edge, 0.033, k=2)
        for z in (-0.134, 0.126):
            box((0, -0.126, z), (0.497, 0.099, 0.062), steel, 0.013)
            for s in sides:
                disk((s * 0.144, -0.037, z), 0.02, 0.016, gun, n=9)
        for s in sides:
            key = sign(-s)
            with at((s * 0.147, -0.227, 0)):
                turned(
                    O,
                    [
                        (0.066, -0.209),
                        (0.093, -0.196),
                        (0.126, -0.156),
                        (0.133, -0.117),
                        (0.133, 0.127),
                        (0.128, 0.168),
                        (0.107, 0.213),
                        (0.081, 0.256),
                        (0.046, 0.303),
                        (0.015, 0.323),
                    ],
                    top,
                    26,
                )
                cyl((0, 0, 0.005), 0.135, 0.274, gloss(c), n=26, b=0.005)
                for z in [0.129, -0.12]:
                    cyl((0, 0, z), 0.137, 0.02, PARCHMENT, n=26, b=0.002)
                ring((0, 0, 0.176), 0.124, 0.006, gun, Z, n=26, k=7)
                ring((0, 0, -0.156), 0.124, 0.007, gun, Z, n=26, k=7)
                # Stamped fins sweep back towards the bells.
                with at((0.123 * s, 0, 0), scale=(s, 1, 1)):
                    loop = [
                        (-0.061, -0.165),
                        (0.018, 0.069),
                        (0.084, -0.014),
                        (0.142, -0.208),
                        (0.125, -0.222),
                        (0.039, -0.162),
                    ]
                    poly(round_loop(loop, 0.014), 0, 0.036, c, F)
                    tube(
                        [
                            (0.038, -0.001, 0.034),
                            (0.073, -0.001, -0.015),
                            (0.136, -0.001, -0.2),
                        ],
                        0.018,
                        "e56734",
                        n=8,
                    )
                    for q in sides:
                        poly(
                            [
                                (0.037, -0.096),
                                (0.055, -0.054),
                                (0.065, -0.082),
                                (0.048, -0.126),
                            ],
                            q * 0.019,
                            0.004,
                            PARCHMENT,
                            F,
                        )
                disk((0, -0.135, 0.011), 0.086, 0.012, edge, n=24, b=0.003)
                ring((0, -0.141, 0.011), 0.079, 0.006, brass, Y, n=22, k=6)
                with at((0, -0.144, 0.012), (0, 0, 0)):
                    poly(
                        [(-0.058, -0.029), (0, 0.058), (0.058, -0.029), (0, -0.006)],
                        0,
                        0.005,
                        "fff0cd",
                        F,
                    )
                    poly(
                        [(-0.029, -0.046), (0, -0.021), (0.029, -0.046), (0, -0.038)],
                        0,
                        0.005,
                        "f9af2f",
                        F,
                    )
                # Leave room for the flared lip at maximum thrust angle.
                cyl((0, 0, -0.215), 0.077, 0.039, edge, n=20, b=0.004)
                ell((0, 0, -0.239), 0.0532, gun, n=20)
                with limb("Bell" + key, (0, 0, -0.239), "x", [-19, 19]):
                    turned(
                        O,
                        [
                            (0.103, -0.399),
                            (0.117, -0.397),
                            (0.117, -0.373),
                            (0.103, -0.367),
                            (0.069, -0.304),
                            (0.07, -0.275),
                            (0.041, -0.274),
                            (0.047, -0.309),
                            (0.088, -0.37),
                        ],
                        iron,
                        n=22,
                        closed=True,
                    )
                    for j in range(3):
                        ring(
                            (0, 0, -0.301 - 0.019 * j),
                            0.071 + 0.01 * j,
                            0.009,
                            steel,
                            Z,
                            n=21,
                            k=7,
                        )
                    ring((0, 0, -0.385), 0.115, 0.007, copper, Z, n=22, k=6)
                    cyl((0, 0, -0.319), 0.053, 0.009, "Db7edff", n=20, b=0.003)
                    socket("Exhaust" + key, (0, 0, -0.404))
        box((0, -0.212, -0.006), (0.078, 0.079, 0.384), edge, 0.017)
        for i in range(7):
            box((0, -0.257, 0.062 - 0.02 * i), (0.047, 0.009, 0.008), steel, 0.002)
        tube(
            bez(
                [
                    (-0.093, -0.169, 0.163),
                    (-0.077, -0.11, 0.318),
                    (0.077, -0.11, 0.318),
                    (0.093, -0.169, 0.163),
                ],
                13,
            ),
            0.013,
            edge,
            n=9,
        )


def stunt_jetpack():
    twin_jets()
    note(clearance=["Bell_L", "Bell_R"])
    edit(
        "Sweep the fins back from a pair of enamel rocket shells. Set each bell on its own thrust joint, recess the blue burner and put a separate effects mount below the lip."
    )


def chute_kit(c="314571", strap="e4c994", red0="c9332a"):
    deep = tone(c, 0.756)
    with kit(deep, 0.059):
        sections(
            [
                (-0.391, 0.114, 0.069, -0.158),
                (-0.372, 0.174, 0.098, -0.154),
                (-0.301, 0.21, 0.121, -0.153),
                (-0.191, 0.213, 0.137, -0.157),
                (0.049, 0.218, 0.136, -0.163),
                (0.176, 0.206, 0.137, -0.171),
                (0.227, 0.15, 0.1, -0.182),
                (0.233, 0.096, 0.078, -0.184),
            ],
            weave(c),
            n=20,
            q=0.6,
        )
        box((0, -0.239, 0.078), (0.406, 0.159, 0.254), weave(deep), 0.063, k=3)
        flat_panel((0, -0.309, 0.037), 0.36, 0.214, 0.038, 0.056, weave(c))
        gasket((0, -0.329, 0.038), 0.324, 0.192, 0.039, 0.0041, weave(deep))
        loop_handle((0, -0.164, 0.203), 0.204, 0.09, weave(red0), 0.029)
        for s in sides:
            with at(scale=(s, 1, 1)):
                strip(
                    [
                        (0.133, -0.069, 0.121),
                        (0.141, -0.103, 0.229),
                        (0.141, -0.232, 0.237),
                        (0.137, -0.293, 0.206),
                        (0.131, -0.32, 0.18),
                        (0.12, -0.336, 0.132),
                        (0.11, -0.338, 0.061),
                        (0.063, -0.338, -0.032),
                        (0.014, -0.331, -0.084),
                        (0, -0.323, -0.109),
                        (-0.05, -0.308, -0.177),
                        (-0.119, -0.275, -0.259),
                        (-0.139, -0.255, -0.31),
                        (-0.14, -0.214, -0.357),
                        (-0.135, -0.157, -0.388),
                        (-0.124, -0.093, -0.373),
                        (-0.111, -0.057, -0.299),
                        (-0.118, -0.052, -0.201),
                        (-0.111, -0.081, -0.122),
                    ],
                    0.047,
                    0.016,
                    weave(strap),
                )
                box((0.134, -0.17, 0.237), (0.087, 0.116, 0.029), weave(red0), 0.009)
                box(
                    (0.135, -0.201, -0.352),
                    (0.084, 0.098, 0.031),
                    weave(deep),
                    0.012,
                    rot=(0.166, 0, 0),
                )
                with at((0.119, -0.348, 0.112), (0.07, 0.14, 0)):
                    catch(O, 0.046, steel, deep)
        disk((0, -0.311, -0.109), 0.071, 0.046, "202738", n=18, b=0.003)
        disk((0, -0.34, -0.109), 0.061, 0.018, steel, n=18, b=0.004)
        disk((0, -0.351, -0.109), 0.043, 0.011, deep, n=18, b=0.003)
        star((0, -0.357, -0.109), 0.033, "f6c65d", 0.006)
        with ticket(red0, 144, 64) as a:
            a.text(PARCHMENT, "PULL", 50, 50, 77, 48, 1.283)
        plate((-0.246, -0.247, -0.01), 0.089, 0.043, 0.015, 0.006, red0, bevel=0.003)
        box((-0.224, -0.204, -0.01), (0.065, 0.085, 0.099), deep, 0.016)
        for z in [-0.042, 0.022]:
            with at((-0.283, -0.195, z), axes(X)):
                turned(
                    O,
                    [(0.007, -0.021), (0.016, -0.021), (0.016, 0.039), (0.007, 0.039)],
                    steel,
                    n=12,
                    closed=True,
                )
        with limb("Ripcord", (-0.304, -0.195, -0.011), "x", [0, 0.046], "slide"):
            for z in [-0.042, 0.022]:
                cyl((-0.2926, -0.195, z), 0.005, 0.071, gun, X, n=8, b=0.001)
            path = [
                (-0.319, -0.195, 0.022),
                (-0.324, -0.195, 0.06),
                (-0.387, -0.195, 0.029),
                (-0.394, -0.195, -0.021),
                (-0.381, -0.195, -0.051),
                (-0.325, -0.195, -0.073),
                (-0.319, -0.195, -0.042),
            ]
            tube(bez(path, 14), 0.013, gloss(red0), n=8)
            capsule(path[0], path[-1], 0.012, red0, n=9)


def parachute_pack():
    chute_kit()
    note(clearance=["Ripcord"])
    edit(
        "Bring the two webbing straps over the crown of a soft chute pack to a star catch. Fit a red D-ring and run its pull along twin metal guides beside a printed tab."
    )


def wicker(c="ca863e", stem="53682a", ribbon="b13c42"):
    """Woven creel and a loose fan of oxeyes, buttercups and rosebuds."""
    with kit(BRIDLE, 0.135):
        box((0, -0.117, -0.038), (0.321, 0.057, 0.347), BRIDLE, 0.022, k=2)
        for s in sides:
            box((s * 0.107, -0.117, -0.079), (0.041, 0.07, 0.396), SADDLE, 0.011)
            disk((s * 0.107, -0.079, -0.22), 0.012, 0.009, brass, n=12)
        with at((0, -0.295, -0.056)):

            def warp(a, r, h, i=0):
                return (r * cos(a), 0.852 * r * sin(a) - 0.124 * h, h)

            turned(
                O,
                [
                    (0.142, -0.231),
                    (0.179, -0.203),
                    (0.221, 0.127),
                    (0.22, 0.149),
                    (0.204, 0.15),
                    (0.198, 0.127),
                    (0.156, -0.171),
                    (0.13, -0.206),
                ],
                tone(c, 0.725),
                30,
                warp=warp,
            )
            for j in range(16):
                a = T * j / 16
                pts = [
                    warp(a, r, h)
                    for r, h in [
                        (0.147, -0.23),
                        (0.178, -0.215),
                        (0.192, -0.114),
                        (0.223, 0.138),
                        (0.227, 0.16),
                    ]
                ]
                flute(
                    pts,
                    0.015,
                    weave(tint(c, CHAMOIS, 0.209)),
                    0.008,
                    right=(-sin(a), cos(a), 0),
                    n=6,
                    q=0.77,
                )
            for j in range(11):
                z = -0.207 + j * 0.033
                r = 0.182 + j * 0.0045
                turned(
                    O,
                    [
                        (r - 0.006, z - 0.013),
                        (r + 0.006, z - 0.012),
                        (r + 0.01, z),
                        (r + 0.006, z + 0.013),
                        (r - 0.006, z + 0.012),
                    ],
                    weave(tint(c, SADDLE, 0.201 * (j % 2))),
                    32,
                    closed=True,
                    warp=lambda a, t, h, i: warp(a, t + 0.0045 * cos(8 * a + P * j), h),
                )
            for z, r in [(-0.216, 0.182), (0.14, 0.226), (0.161, 0.223)]:
                tube(
                    [warp(j * T / 30, r, z) for j in range(30)],
                    0.013,
                    weave(tint(c, BRIDLE, 0.278)),
                    n=7,
                    loop=True,
                )
            # Each plant has a stalk down to the liner. Keep blooms away
            # from the back of the head even when the wearer turns.
            heads = [
                (-0.22, -0.061, 0.288, 0.079, "fff4d8", 0),
                (-0.135, -0.165, 0.234, 0.069, "ee9330", 0),
                (-0.026, -0.153, 0.308, 0.083, "e95756", 1),
                (0.077, -0.155, 0.223, 0.061, "ffefc9", 0),
                (0.193, -0.096, 0.31, 0.092, "df333b", 1),
                (0.199, 0.044, 0.262, 0.078, "e47526", 0),
                (0.079, 0.082, 0.335, 0.073, "f7b399", 1),
                (-0.063, 0.059, 0.422, 0.081, "ffecbf", 0),
                (-0.174, 0.113, 0.356, 0.062, "ec8322", 0),
                (0.088, -0.046, 0.425, 0.062, "ffad3b", 0),
            ]
            nodes = []
            for j, (x, y, z, r, b, f) in enumerate(heads):
                a = V((x * 0.26, y * 0.36, -0.209))
                p = V((x, y, z))
                d = p - a
                route = bez([a, (x * 0.21, y * 0.423, 0.169), p], 7)
                nodes.append(route[3])
                tube(route, 0.0075, stem, n=7)
                d = V((x, y - 0.039, 0.169 if j < 6 else 0.24))
                if f:
                    rosebud(p, b, axes(d), r)
                else:
                    blossom(
                        p,
                        r,
                        b,
                        "a34125" if b.startswith("e") else "d97814",
                        V(F).rotation_difference(d.normalized()).to_matrix(),
                        7,
                    )
            for j in range(13):
                a = j * T / 13
                x = 0.317 * cos(a)
                y = 0.219 * sin(a)
                p = min(nodes, key=lambda v: (v - V((x, y, 0.036))).length)
                q = V((x, y, 0.215 + 0.143 * (0.532 + 0.463 * cos(4.7 * a))))
                right = V((-sin(a), cos(a), 0.293))
                lock(
                    [p, p.lerp(q, 0.443) + V((0, 0, 0.114)), q],
                    0.043,
                    "32815b" if j % 2 else "759934",
                    0.363,
                    right=right,
                    steps=6,
                    n=7,
                )
            tube(
                [warp(j * T / 32, 0.231, 0.101) for j in range(32)],
                0.012,
                weave(ribbon),
                n=7,
                loop=True,
            )
            from jubilee import ribbons

            ribbons(
                (0.014, -0.219, 0.096),
                (-0.209, -0.004, 0),
                0.351,
                weave(ribbon),
                tail=0.349,
            )


def florist_hod():
    wicker()
    edit(
        "Plait an oval willow basket along a leather backboard. Spread ten buttercups, daisies and roses in a loose fan of leaves and tie a cherry ribbon around the rim."
    )


def mirror_bouts(half, fillet=0.033):
    """Continue a half-profile around the body and soften the waist."""
    line = half + [(-x, z) for x, z in reversed(half) if x != 0]
    return round_loop(line, fillet, 3)


def parlour_guitar(wood0="d28d45", edge="71351c"):
    shape = mirror_bouts(
        [
            (0, -0.408),
            (0.092, -0.395),
            (0.165, -0.351),
            (0.196, -0.292),
            (0.194, -0.217),
            (0.156, -0.148),
            (0.111, -0.082),
            (0.115, -0.045),
            (0.147, 0.01),
            (0.149, 0.074),
            (0.113, 0.122),
            (0.054, 0.149),
            (0, 0.154),
        ],
        0.047,
    )
    # Maple soundboard, actual through sound hole, dark rosewood back.
    poly(shape, 0.085, 0.012, board(edge), F)
    line = [(x, -0.086, z) for x, z in shape]
    skin([line, [(x, -0.166, z) for x, _, z in line]], board(edge), cap=False)
    with at((0, -0.169, 0), axes(F)):
        cutout(shape, [oval(0, -0.012, 0.049, 0.049, 26)], 0.009, board(wood0))
    for y in [-0.088, -0.166]:
        tube([(x, y, z) for x, z in shape], 0.0054, "f7d490", n=6, loop=True)
    for r, w, c in [
        (0.05, 0.0038, edge),
        (0.058, 0.0015, edge),
        (0.061, 0.0016, edge),
        (0.065, 0.0017, ivory),
    ]:
        ring((0, -0.173, -0.012), r, w, c, Y, n=26, k=5)
    poly(
        round_loop(
            [
                (0.049, -0.073),
                (0.074, -0.029),
                (0.079, 0.01),
                (0.114, -0.013),
                (0.087, -0.067),
                (0.11, -0.121),
                (0.072, -0.131),
            ],
            0.022,
            4,
        ),
        0.175,
        0.005,
        "793a23",
        F,
    )
    box((0, -0.179, -0.193), (0.168, 0.019, 0.038), board("5d2d22"), 0.007)
    box((0, -0.19, -0.186), (0.105, 0.006, 0.007), ivory, 0.002)
    box((0, -0.134, 0.271), (0.064, 0.059, 0.42), board("914629"), 0.018, k=2)
    box((0, -0.169, 0.266), (0.073, 0.021, 0.418), board("442528"), 0.006)
    for j in range(17):
        z = 0.475 - (1 - 0.5 ** ((j + 1) / 12)) * 0.661
        cyl((0, -0.18, z), 0.002, 0.069, steel, X, n=7)
        if j in (2, 4, 6, 8, 11):
            for x in ([-0.015, 0.015] if j == 11 else [0]):
                disk((x, -0.181, z + 0.009), 0.004, 0.003, ivory, n=8)
    # Three tuners each side in a splayed headstock.
    box((0, -0.18, 0.476), (0.073, 0.018, 0.008), "e7d8ab", 0.002)
    poly(
        round_loop(
            [
                (-0.034, 0.465),
                (0.034, 0.465),
                (0.045, 0.61),
                (0.0, 0.623),
                (-0.045, 0.61),
            ],
            0.008,
            3,
        ),
        0.143,
        0.041,
        board(edge),
        F,
    )
    for i in range(3):
        z = 0.506 + i * 0.037
        for s in sides:
            x = s * (0.022 + 0.002 * i)
            disk((x, -0.171, z), 0.009, 0.027, gilt, n=10)
            cyl((s * 0.043, -0.139, z), 0.0054, 0.037, steel, X, n=7)
            oval_form((s * 0.058, -0.139, z), (0.008, 0.008, 0.014), ivory, n=8)
            y0 = s * (0.006 + 0.011 * (2 - i))
            b = s * (0.0037 + 0.0078 * (2 - i))
            tube(
                [
                    (y0, -0.188, -0.201),
                    (y0, -0.194, -0.187),
                    (b, -0.19, 0.475),
                    (x, -0.182, z),
                ],
                0.00127,
                "Hf2db9c" if i > 0 else chrome,
                n=5,
            )
            disk((y0, -0.189, -0.201), 0.0044, 0.005, ivory, n=8)
    star((0, -0.164, 0.605), 0.012, brass, 0.005)


def touring_case(c="402c30", binding="a96532", lining="7d2432"):
    shell = mirror_bouts(
        [
            (0, -0.463),
            (0.094, -0.45),
            (0.173, -0.413),
            (0.23, -0.354),
            (0.25, -0.261),
            (0.247, -0.209),
            (0.219, -0.151),
            (0.177, -0.084),
            (0.181, -0.039),
            (0.2, 0.004),
            (0.197, 0.093),
            (0.167, 0.151),
            (0.099, 0.193),
            (0.095, 0.617),
            (0.081, 0.66),
            (0.0, 0.673),
        ],
        0.048,
    )

    def track(t):
        res = []
        for j, (x, z) in enumerate(shell):
            d = V(shell[(j + 1) % len(shell)]) - V(shell[j - 1])
            d.normalize()
            res.append((x - d.y * t, z + d.x * t))
        return res

    inner = track(0.021)
    with kit(c, 0.141), at((0, -0.071, -0.119), rot=(0.139, 0.145, 0)):
        box((0, -0.02, 0.104), (0.142, 0.077, 0.256), c, 0.021, k=2)
        # Separate tray, plush welt and lid. Tilt all three, including
        # the hinge and the path out of the lined recess.
        poly(shell, 0.059, 0.017, "R" + c, F)
        poly(inner, 0.069, 0.016, weave(lining), F)
        skin(
            [
                [(x, -d, z) for x, z in track(off)]
                for d, off in [
                    (0.062, 0),
                    (0.202, 0),
                    (0.21, 0.005),
                    (0.21, 0.018),
                    (0.204, 0.022),
                    (0.065, 0.022),
                ]
            ],
            "R" + c,
            closed=True,
        )
        for d in [0.064, 0.187, 0.206]:
            tube([(x, -d, z) for x, z in shell], 0.0058, binding, n=7, loop=True)
        tube([(x, -0.097, z) for x, z in inner], 0.0065, weave(lining), n=6, loop=True)
        box((0, -0.09, 0.346), (0.131, 0.028, 0.059), weave(lining), 0.011)
        pivot = (-0.274, -0.213, 0)
        for z, x in [(-0.261, -0.242), (0.044, -0.19)]:
            edge = pivot[0]
            for s in sides:
                beam(
                    (x, -0.173, z + 0.048 * s),
                    (edge, -0.212, z + 0.048 * s),
                    (0.032, 0.019),
                    brass,
                    0.004,
                )
                cyl((edge, -0.213, z + 0.048 * s), 0.016, 0.024, brass, n=13, b=0.002)
            cyl((edge, -0.213, z), 0.007, 0.136, steel, n=10, b=0.001)
        # Handle follows the waist, catches follow the seam.
        strap = [
            (0.184, -0.141, -0.075),
            (0.224, -0.141, -0.072),
            (0.267, -0.141, -0.052),
            (0.274, -0.141, 0.073),
            (0.26, -0.141, 0.116),
            (0.181, -0.141, 0.116),
        ]
        flute(strap, 0.014, binding, 0.021, right=Y, n=9)
        for x, z in [(0.24, -0.238), (0.187, 0.061), (0.091, 0.37), (0.095, 0.527)]:
            box((x, -0.176, z), (0.027, 0.063, 0.048), brass, 0.005)
            box((x + 0.009, -0.191, z), (0.018, 0.038, 0.029), gilt, 0.004)
        with part("Guitar", (0, -0.126, -0.102)):
            oblique("Guitar", F, [0, 0.242], "slide")
            parlour_guitar()
            socket("Soundhole", (0, -0.174, -0.012))
        with part("CaseLid", pivot):
            oblique("CaseLid", Z, [-142, 0])
            poly(shell, 0.236, 0.039, "R" + c, F)
            poly(inner, 0.219, 0.01, weave(lining), F)
            tube([(x, -0.231, z) for x, z in shell], 0.008, binding, n=7, loop=True)
            tube(
                [(x, -0.256, z) for x, z in track(0.012)],
                0.005,
                "d9a667",
                n=6,
                loop=True,
            )
            for z, x in [(-0.261, -0.242), (0.044, -0.19)]:
                box(
                    ((x - 0.274) * 0.5, -0.233, z),
                    (x + 0.288, 0.014, 0.042),
                    brass,
                    0.003,
                )
                turned(
                    (-0.274, -0.213, z),
                    [(0.008, -0.033), (0.016, -0.033), (0.016, 0.033), (0.008, 0.033)],
                    brass,
                    n=15,
                    closed=True,
                )
            for x, z in [(0.24, -0.238), (0.187, 0.061), (0.091, 0.37), (0.095, 0.527)]:
                box((x, -0.238, z), (0.027, 0.041, 0.043), brass, 0.005)
            for z in [0.041, 0.41]:
                box((0, -0.259, z), (0.108, 0.014, 0.049), binding, 0.006)
                for s in sides:
                    disk((s * 0.043, -0.266, z), 0.006, 0.004, gilt, n=9)
            with ticket("f0b645", 256, 256) as a:
                a.disk("2b253f", 50, 50, 48)
                a.disk("f0b645", 50, 50, 44)
                a.disk("db5c2e", 50, 50, 41)
                a.fill(
                    "513251",
                    [
                        (11, 39),
                        (26, 49),
                        (39, 34),
                        (66, 68),
                        (89, 31),
                        (79, 17),
                        (49, 8),
                        (23, 18),
                    ],
                )
                a.fill("ffdf78", [(58, 58), (66, 68), (76, 52), (67, 57), (65, 54)])
                a.fill(
                    "271e39",
                    [
                        (12, 35),
                        (26, 37),
                        (36, 39),
                        (57, 28),
                        (84, 31),
                        (73, 16),
                        (49, 9),
                        (29, 15),
                    ],
                )
                a.disk("ffedb4", 33, 62, 14)
                a.disk("db5c2e", 39, 67, 12)
                for x, z, r in [(44, 62, 6), (66, 79, 3.1), (49, 78, 2.71)]:
                    a.fill(
                        "fff1c5",
                        [
                            (
                                x + cos(j * P / 5) * r * (0.36 if j % 2 else 1),
                                z + sin(j * P / 5) * r * (0.36 if j % 2 else 1),
                            )
                            for j in range(10)
                        ],
                    )
            plate((0, -0.257, -0.249), 0.303, 0.303, 0.009, 0.151, brass, bevel=0.0019)
            # Five-point brass star in the neck echoes the original stamp.
            star((0, -0.257, 0.526), 0.054, brass, 0.008)


def guitar_case():
    touring_case()
    note(
        clearance=["Guitar", "CaseLid"],
        unpack={"open": "CaseLid", "angle": -128, "draw": "Guitar", "length": 0.242},
    )
    edit(
        "Form the case around a six-string parlour guitar. Cut a real sound hole and add a fretted neck and brass tuners. Open the star-stamped lid to lift the guitar from the velvet recess."
    )
