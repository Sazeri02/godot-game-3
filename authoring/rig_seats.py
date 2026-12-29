"""Backing plates and mechanical seats found in the second, inboard inspection.
Positions refer to the named members in the book recipes, in Blender coordinates.
"""

from refit import *


def truck_seats(i):
    if i in (3, 5):
        w = 1.557 if i == 3 else 1.88
        end = 1.954 if i == 3 else 2.563
        for s in sides:
            x = s * (w * 0.5 - 0.144)
            for y, h in ((end - 1.192, 0.494), (end - 0.309, 0.469)):
                box((x * 0.842, y + 0.024, h), (0.327, 0.052, 0.046), gun, 0.008)
                for t in sides:
                    bolt((x + t * 0.065, y + 0.052, h), 0.012, Y, steel)
        if i == 5:
            for s in sides:
                for y in row(4, 0.626):
                    box((s * 0.672, 1.201 + y, 2.559), (0.12, 0.087, 0.129), iron, 0.01)
                box((s * 0.71, 1.201, 2.593), (0.041, 2.08, 0.032), gun)
                disk((s * 1.003, 1.224, 1.578), 0.313, 0.044, teal, X, n=22)
        edit(
            "Clamped both mud flaps at the top"
            + (
                " and seated the roof rack on eight feet"
                if i == 5
                else " on a crossbar"
            )
        )
    if i == 4:
        with reopen("Tailgate"):
            box((0, 2.094, 1.231), (0.326, 0.079, 0.149), board("98411d"), 0.018)
        for s in sides:
            cyl((s * 0.734, 2.064, 0.858), 0.028, 0.068, steel, X, n=12)
            box((s * 0.758, 2.067, 0.826), (0.051, 0.061, 0.086), gun, 0.008)
        edit(
            "Bridged the fruit badge to its center slat and mounted hinge cheeks beside the folding panel"
        )
    if i == 8:
        box((0, 0.479, 1.014), (0.408, 0.351, 0.142), iron, 0.014)
        for s in sides:
            for y in (0.667, 0.834):
                beam((s * 0.317, y, 1.454), (s * 0.441, y, 1.588), (0.047, 0.046), gun)
                beam((s * 0.429, y, 1.588), (s * 0.717, y, 1.59), 0.048, gun)
        edit(
            "Seated the driver's cushion on the transmission cover and gusseted both rear mudguards"
        )
    if 9 <= i <= 14:
        for s in sides:
            for y in (-1.057, -0.711):
                box((s * 0.938, y, 1.116), (0.167, 0.077, 0.144), iron, 0.013)
        edit("Hung the steps on four steel tabs under the cab")
    if i == 10:
        for s in sides:
            box((s * 0.901, 2.467, 1.421), (0.459, 0.051, 0.231), gun, 0.011)
        p = hull("Tow_Yoke").pos
        cyl(p, 0.138, 0.614, steel, X, 0.014, n=16)
        edit("Backed both reflective plates and bored the tow yoke over a captive pin")
    if i == 15:
        for s in sides:
            cyl((0.61 * s, -0.637, 2.392), 0.048, 0.185, gun, n=10)
            cyl((0.61 * s, -0.637, 2.334), 0.087, 0.044, iron, n=12)
        cyl((-0.488, -0.393, 2.369), 0.046, 0.141, gun, n=12)
        edit("Gave the antenna and navigation lights their own roof sockets")
    if i == 16:
        for s in sides:
            box((s * 0.433, -2.089, 0.56), (0.123, 0.089, 0.108), gun, 0.016)
            box((s * 0.664, -1.451, 2.624), (0.121, 0.212, 0.188), iron, 0.019)
            with reopen("Snowblade"):
                cyl((s * 0.436, -2.18, 0.563), 0.041, 0.146, steel, X, n=12)
                box((s * 1.247, -3.091, 1.095), (0.591, 0.144, 0.15), iron, 0.018)
        cyl((0, -0.661, 2.666), 0.081, 0.183, gun, n=14)
        edit(
            "Seated the jack lights and strobe on steel plinths and backed the blade reflectors"
        )
    if i == 19:
        with at((-0.434, -0.086, 1.894), axes((0, 0.91, 0.442))):
            cyl(O, 0.041, 0.071, copper, n=12)
            for j in range(3):
                with at(rot=(0, 0, T * j / 3)):
                    beam((0, 0, 0), (0.158, 0, 0), 0.023, gun)
        edit("Connected the steering rim with a copper center boss and three spokes")
    if i == 20:
        box((0, 1.307, 0.523), (0.426, 0.073, 0.136), iron, 0.013)
        for s in sides:
            for y in (-0.249, 0.114):
                box((s * 0.614, y, 0.585), (0.065, 0.048, 0.152), iron)
            with reopen("Lift"):
                for z in (0.339, 0.812):
                    box((s * 0.236, -1.174, z), (0.079, 0.034, 0.094), steel, 0.008)
        edit(
            "Seated both entry steps and rear number board. Set sliding shoes against the two lifting chains"
        )
    if i == 23:
        for key in list(source.model.parts):
            if key.startswith("Wheel_"):
                s = 1 if hull(key).pos.x > 0 else -1
                tune(
                    lambda p, d, c: c == iron and abs(p.x - s * 2.137) < 0.006,
                    node=key,
                    move=(-s * 0.028, 0, 0),
                    scale=(1.67, 1, 1),
                    expected=6,
                )
        edit("Extended the 24 lug shanks into the four wheel faces")


def trailer_seats(i):
    if i == 82:
        for s in sides:
            box((s * 0.659, 0.69, 0.661), (0.049, 0.126, 0.087), gun, 0.009)
            cyl((s * 0.66, 0.732, 0.663), 0.038, 0.046, steel, X, n=10)
            with reopen("Gate"):
                cyl((s * 0.566, 0.732, 0.663), 0.022, 0.129, steel, X, n=10)
        edit("Mounted the tailgate barrels between two cheeks on the garden wagon")
    if i == 86:
        for s in sides:
            box((s * 0.931, 1.507, 0.664), (0.052, 0.212, 0.131), gun, 0.016)
            cyl((s * 0.929, 1.594, 0.664), 0.041, 0.045, steel, X, n=12)
        edit("Supported the ramp pivots on return brackets at the two rear corners")
    if i == 85:
        for s in sides:
            for a in (0, T / 3, 2 * T / 3):
                stick(
                    (s * 0.346, -1.946, 1.124),
                    (s * 0.346 + 0.123 * cos(a), -1.946 + 0.123 * sin(a), 1.172),
                    0.011,
                    steel,
                    n=6,
                )
            disk((s * 0.691, 1.73, 0.976), 0.096, 0.057, gun, n=16)
        edit(
            "Welded stands for the bottle guards and bedded the tail lamps in metal cups"
        )
    if i == 87:
        for y in (-0.944, 0.328, 1.6):
            box((0, y, 0.474), (1.671, 0.106, 0.104), gun, 0.011)
            for s in sides:
                bolt((s * 0.608, y, 0.53), 0.019, Z, steel)
        for y in (-0.568, 0.568):
            box((0, y, 0.478), (1.671, 0.096, 0.103), gun, 0.011)
        edit(
            "Tied the side guide posts and intermediate keel rollers into the trailer rails with dropped crossmembers"
        )
    if i == 92:
        with reopen("Tilt"):
            for s in sides:
                for k in range(3):
                    box(
                        (s * 1.066, k * 0.657 - 0.967, 1.231),
                        (0.064, 0.245, 0.124),
                        gun,
                        0.007,
                    )
        edit("Seated the six side reflectors in brackets on the tipper")
    if i == 104:
        for s in sides:
            box((s * 0.617, -0.116, 0.9), (0.137, 0.045, 0.071), gun, 0.018)
        edit("Mounted the bucket ears on paired reinforcement pads")

    if i == 193:
        with reopen("Rotor"):
            disk((0, -0.104, 0.866), 0.068, 0.032, gun, n=14)
        edit("Fitted a stub shaft between the pusher propeller and its guard bearing")
    if i == 165:
        for s in sides:
            box((s * 0.39, -0.396, -0.039), (0.104, 0.005, 0.462), gun, 0.001)
        edit("Lined both plow slides with thin runner plates")
