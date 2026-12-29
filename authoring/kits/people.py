"""Fifty residents plus thirty-five wearable models, all sharing mount conventions."""

from tailoring import *

GROUPS = []
group = group_into(GROUPS)


def reflective(w, c, a):
    for t in sides:
        tube(
            [
                (0.136 * t, -w * 0.619, 0.732),
                (0.118 * t, -w * 0.709, 1.081),
                (0.156 * t, -0.115, 1.173),
                (0.155 * t, 0, 1.217),
                (0.148 * t, w * 0.604, 1.127),
                (0.134 * t, w * 0.621, 0.733),
            ],
            0.026,
            a,
        )
    if detail("Reflective waist stripe and enamel zip pull"):
        belt((0, 0, 0.803), w * 1.068, 0.034, 0.812, white)
        disk((0, -w * 0.808, 1.017), 0.021, 0.043, brass)


def apron_badge(w, c, a):
    with at((-0.001, -w * 0.747 - 0.048, 0.969), scale=0.132):
        for t in sides:
            ell(
                (t * 0.269, 0, -0.083),
                (0.269, 0.127, 0.447),
                ivory,
                (0, t * 0.44, 0),
                n=10,
            )
        leafbud((0, 0, 0.109), 0.548, green, (0.716, -0.64, 0))


def utility_belt(w, c, a):
    belt((0, 0, 0.743), w * 1.072, 0.091, 0.774, nut)
    for t in sides:
        with at((t * w * 0.704, -0.12, 0.723), (0, 0, 0.811 * t)):
            box(O, (0.14, 0.099, 0.163), tone(c, 0.761), 0.021)
            if detail("Canvas belt pockets, pen slots and flaps"):
                box((0, -0.041, 0.053), (0.151, 0.046, 0.071), a)
                bolt((0, -0.076, 0.049), 0.017, F, brass)
    box((0, -0.829 * w, 0.741), (0.093, 0.03, 0.06), brass)


def epaulettes(w, c, a):
    for t in sides:
        box(
            (t * w * 0.789, 0, 1.216),
            (0.164, 0.131, 0.044),
            a,
            0.016,
            (0, 0.174 * t, 0),
        )
        if detail("Woven shoulder boards and rank bars"):
            for x in row(3, 0.028):
                box(
                    (t * w * 0.793 + x, 0, 1.239 - 0.166 * t * x),
                    (0.015, 0.127, 0.018),
                    brass,
                )


def rosette(w, c, a):
    with at((-0.151, -0.167, 1.107), (0, 0, -0.47)):
        disk(O, 0.063, 0.057, rose)
        disk((0, -0.034, 0), 0.044, 0.034, gold)
        star((0, -0.063, 0), 0.031, white, 0.011)
        for t in sides:
            box(
                (t * 0.027, 0.014, -0.079),
                (0.032, 0.021, 0.119),
                rose,
                0.006,
                (0, -t * 0.243, 0),
            )


@group(
    "depot",
    "bluebell_courier chief_mechanic dispatcher recovery_driver route_scout fleet_manager moped_rider garage_apprentice champion_driver depot_owner",
)
def depot(i, name):
    if i == 0:
        citizen(
            hair=coffee,
            cut="crop",
            mood="grin",
            hat_type="cap",
            hat_color=blue,
            hat_band=ivory,
            jacket=denim,
            trim=sky,
            pants=dungaree,
            coat="shirt",
            sole="trainer",
            collar="kerchief",
            tie=orange,
            sleeve="rolled",
            left="waist",
            right="wave",
            bag="satchel",
        )
    if i == 1:
        citizen(
            skin=umberkin,
            hair=coffee,
            cut="side_tail",
            mood="wink",
            jacket=gold,
            trim=ivory,
            pants=ocean,
            coat="coveralls",
            sleeve="rolled",
            tool="spanner",
            right="high",
            left="waist",
            shoes=nut,
            gloves=choc,
            w=0.246,
            scale=1.024,
            custom=utility_belt,
        )
    if i == 2:
        citizen(
            skin=porcelain,
            hair=russet,
            cut="bun",
            specs="round",
            jacket=mint,
            trim=ocean,
            pants=navy,
            coat="vest",
            tool="clipboard",
            other="radio",
            left="high",
            right="hold",
            scale=0.949,
            collar="tie",
            sole="formal",
        )
    if i == 3:
        citizen(
            skin=suntan,
            hair=pecan,
            facial="full",
            cut="short",
            mood="stern",
            hat_type="trucker",
            hat_color=navy,
            hat_band=red,
            trim=lemon,
            jacket=orange,
            coat="uniform",
            tool="baton",
            w=0.27,
            scale=1.074,
            shoes=ink,
            sole="high",
            left="point",
            gloves=ink,
            custom=reflective,
        )
    if i == 4:
        citizen(
            skin=sepia,
            hair=charcoal,
            cut="braid",
            mood="smile",
            hat_type="slouch",
            hat_color=sage,
            hat_band=nut,
            jacket=fern,
            trim=cream,
            pants=nut,
            coat="shirt",
            shorts=True,
            sleeve="short",
            bag="trail_pack",
            tool="map_roll",
            walk=True,
            collar="kerchief",
            tie=gold,
            scale=0.985,
        )
    if i == 5:
        citizen(
            skin=suntan,
            hair=snowhair,
            cut="bald",
            facial="stache",
            specs="square",
            mood="stern",
            jacket=charcoal,
            trim=navy,
            pants=coal,
            coat="tux",
            collar="tie",
            tie=rose,
            tool="letter",
            left="rest",
            sole="formal",
            shoes=ink,
            w=0.244,
            scale=1.013,
            nose=0.042,
        )
    if i == 6:
        citizen(
            skin=porcelain,
            hair=flaxen,
            cut="bob",
            hat_type="pilot",
            hat_color=red,
            hat_band=brass,
            mood="joy",
            jacket=cherry,
            trim=ivory,
            pants=coal,
            coat="coat",
            gloves=nut,
            sole="high",
            collar="scarf",
            tie=teal,
            left="wave",
            right="waist",
            w=0.208,
            scale=0.917,
        )
    if i == 7:
        citizen(
            skin=mahogany,
            hair=coffee,
            cut="puffs",
            mood="wow",
            jacket=rose,
            trim=peach,
            pants=denim,
            coat="dungarees",
            sleeve="short",
            tool="hammer",
            other="spanner",
            left="down",
            shoes=red,
            sole="trainer",
            scale=0.943,
            w=0.193,
            walk=True,
        )
    if i == 8:
        citizen(
            skin=apricot,
            hair=russet,
            cut="spikes",
            mood="laugh",
            jacket=white,
            trim=red,
            coat="uniform",
            pants=white,
            gloves=red,
            shoes=red,
            sole="trainer",
            tool="race_flag",
            right="high",
            left="cheer",
            scale=1.066,
            collar="medal",
        )
    if i == 9:
        citizen(
            skin=umberkin,
            hair=snowhair,
            cut="quiff",
            facial="handlebar",
            mood="grin",
            jacket=teal,
            trim=navy,
            pants=navy,
            coat="vest",
            collar="bow",
            tie=gold,
            sole="formal",
            w=0.273,
            scale=0.969,
            left="show",
            right="waist",
            sleeve="rolled",
            custom=rosette,
            nose=0.051,
        )


def bridal(w, c, a):
    belt((0, 0, 0.883), w * 1.072, 0.103, 0.773, blush)
    for t in sides:
        ell((t * 0.074, 0.18, 0.88), (0.092, 0.051, 0.068), a, (0, -0.269 * t, 0))
    if detail("Pearl choker, waist flower and ribbon train"):
        for j in range(11):
            u = P * j / 10
            ell(
                (0.141 * cos(u), -0.14 * sin(u), 1.227 - 0.046 * sin(u)),
                0.019,
                white,
                n=8,
            )
        flower((-0.111, -0.186, 0.876), 0.076, pink, rot=(1.393, 0, -0.282))
        for j in range(11):
            a = T * j / 11
            with at((0.369 * cos(a), 0.326 * sin(a), 0.337), (0, -0.193, 0)):
                ell(
                    O,
                    (0.067, 0.083, 0.153),
                    cream if j % 2 else white,
                    (0, -0.07, 0),
                    n=10,
                )
        for t in sides:
            beam(
                (0.04 * t, 0.214, 0.875),
                (0.223 * t, 0.409, 0.281),
                (0.054, 0.038),
                blush,
            )


def painter(w, c, a):
    if detail("Paint spatters and palette resting in the apron"):
        for j in range(9):
            x = 0.124 * sin(j * 5.49)
            disk(
                (x, -0.807 * w - 0.032, 0.671 + 0.043 * j),
                0.011 + 0.005 * (j % 4),
                0.018,
                [red, teal, lemon][j % 3],
            )
        for j in range(3):
            stick(
                (-0.071 + 0.039 * j, -0.879 * w, 0.713),
                (-0.106 + 0.049 * j, -0.952 * w, 0.982),
                0.008,
                wood,
            )
            ell(
                (-0.106 + 0.049 * j, -0.952 * w, 0.985),
                (0.021, 0.016, 0.041),
                [coral, gold, sky][j],
            )


def camera_strap(w, c, a):
    tube(
        [
            (-0.087, 0, 1.226),
            (-0.15, -0.123, 1.156),
            (-0.077, -w * 0.816, 0.921),
            (0.077, -w * 0.816, 0.921),
            (0.15, -0.127, 1.157),
            (0.088, 0, 1.228),
        ],
        0.014,
        choc,
    )
    if detail("Press badge and stitched strap"):
        box((0, -w * 0.856, 0.889), (0.176, 0.04, 0.112), choc)
        box((0, -w * 0.856 - 0.017, 0.889), (0.152, 0.017, 0.092), ivory)
        box((-0.041, -w * 0.856 - 0.031, 0.891), (0.041, 0.014, 0.053), teal)


@group(
    "recipients",
    "bride groom florist wedding_photographer cake_artist cafe_chef gelato_vendor portrait_painter antiques_dealer bell_ringer",
)
def recipients(i, name):
    if i == 0:
        citizen(
            skin=suntan,
            hair=pecan,
            cut="long",
            mood="joy",
            hat_type="veil",
            jacket=white,
            trim=blush,
            pants=ivory,
            coat="gown",
            sleeve="short",
            tool="posy",
            left="wave",
            w=0.194,
            scale=0.979,
            custom=bridal,
            sole="formal",
            shoes=blush,
        )
    if i == 1:
        citizen(
            hair=choc,
            skin=umberkin,
            cut="curls",
            mood="grin",
            jacket=navy,
            trim=charcoal,
            pants=navy,
            coat="formal",
            collar="bow",
            tie=cherry,
            scale=1.03,
            custom=rosette,
            right="wave",
            left="touch",
            sole="formal",
            shoes=ink,
        )
    if i == 2:
        citizen(
            skin=porcelain,
            hair=russet,
            cut="braid",
            mood="wink",
            jacket=sage,
            trim=lemon,
            pants=nut,
            hat_type="straw",
            hat_band=red,
            coat="apron",
            sleeve="rolled",
            bag="flower_basket",
            tool="posy",
            right="show",
            left="waist",
            scale=0.915,
            sole="high",
            shoes=pine,
        )
    if i == 3:
        citizen(
            skin=sepia,
            hair=charcoal,
            cut="twists",
            specs="square",
            mood="smile",
            jacket=sand,
            trim=bark,
            pants=charcoal,
            coat="vest",
            tool="lens",
            right="high",
            left="point",
            sleeve="rolled",
            walk=True,
            custom=camera_strap,
            scale=0.998,
        )
    if i == 4:
        citizen(
            skin=suntan,
            hair=coffee,
            cut="bob",
            hat_type="toque",
            hat_band=pink,
            jacket=ivory,
            trim=blush,
            pants=cherry,
            mood="grin",
            sleeve="rolled",
            coat="apron",
            tool="whisk",
            other="pie",
            right="high",
            left="show",
            scale=0.949,
            w=0.235,
            custom=apron_badge,
        )
    if i == 5:
        citizen(
            skin=apricot,
            hair=nut,
            cut="buzz",
            facial="handlebar",
            hat_type="toque",
            hat_band=red,
            jacket=white,
            trim=red,
            pants=charcoal,
            coat="uniform",
            collar="kerchief",
            tie=red,
            tool="kettle",
            left="waist",
            w=0.267,
            scale=1.031,
            sole="formal",
            nose=0.048,
        )
    if i == 6:
        citizen(
            skin=mahogany,
            hair=charcoal,
            cut="short",
            hat_type="cap",
            hat_color=white,
            hat_band=rose,
            jacket=mint,
            trim=white,
            pants=ocean,
            coat="marine",
            sleeve="short",
            collar="bow",
            tie=rose,
            mood="laugh",
            tool="treat",
            right="show",
            left="wave",
            w=0.193,
            scale=0.987,
            sole="trainer",
            shoes=rose,
        )
    if i == 7:
        citizen(
            skin=porcelain,
            hair=flaxen,
            cut="side_tail",
            hat_type="beret",
            mood="smile",
            hat_color=red,
            jacket=sky,
            trim=ivory,
            coat="apron",
            custom=painter,
            pants=denim,
            left="waist",
            right="point",
            scale=1.019,
            shoes=teal,
            sole="trainer",
            sleeve="rolled",
        )
    if i == 8:
        citizen(
            skin=umberkin,
            hair=snowhair,
            cut="bun",
            specs="round",
            hat_type="",
            jacket=purple,
            trim=lilac,
            coat="dress",
            collar="scarf",
            tie=rose,
            pants=ink,
            tool="map_roll",
            right="hold",
            left="show",
            scale=0.941,
            w=0.253,
            shoes=choc,
            sole="formal",
        )
    if i == 9:
        citizen(
            skin=apricot,
            hair="a99482",
            cut="short",
            facial="round",
            jacket=pine,
            trim=gold,
            coat="tunic",
            pants=choc,
            mood="wow",
            hat_type="silk",
            hat_color=coal,
            left="point",
            tool="bell",
            right="high",
            shoes=nut,
            sole="high",
            w=0.227,
            scale=1.044,
        )


def badge_sheep(w, c, a):
    with at((0, -0.828 * w, 0.984), scale=0.078):
        ell(O, (1, 0.222, 0.712), white, n=12)
        ell((0.836, -0.03, 0.149), (0.399, 0.213, 0.393), soot)
        for t in sides:
            box((0.54 * t, -0.011, -0.779), (0.149, 0.141, 0.471), soot)
            if detail("Wool curls and glass bead eye"):
                ell((0.521 * t, 0, 0.448), (0.374, 0.223, 0.389), ivory, n=8)
        peeper((0.87, -0.241, 0.237), 0.091)


def stethoscope(w, c, a):
    tube(
        [
            (-0.088, 0.033, 1.243),
            (-0.198, -0.109, 1.161),
            (-0.133, -0.241, 0.971),
            (-0.096, -0.239, 0.933),
            (-0.073, -0.231, 0.979),
        ],
        0.013,
        teal,
    )
    tube(
        [(0.108, 0.019, 1.228), (0.179, -0.111, 1.12), (0.161, -0.221, 0.994)],
        0.013,
        teal,
    )
    disk((-0.06, -0.241, 0.989), 0.043, 0.024, steel)
    for t in sides:
        stick((0.161, -0.22, 0.994), (0.138 + t * 0.061, -0.221, 0.898), 0.01, gun)
    if detail("Rubber bell, enamel name badge and earpieces"):
        disk((-0.06, -0.26, 0.989), 0.031, 0.016, gun)
        patch((0.126, -0.212, 1.047), 0.093, 0.078, white, "medic")
        for s in sides:
            ell((0.141 + 0.064 * s, -0.221, 0.898), (0.019, 0.021, 0.029), rubber)


def produce_tray(w, c, a):
    case((0, -0.451, 0.982), (0.628, 0.374, 0.219), oak, False, False)
    for j, x in enumerate(row(4, 0.133)):
        for t in sides:
            ell(
                (x, -0.454 + t * 0.081, 1.078),
                (0.073, 0.072, 0.08),
                red if t > 0 else lime,
                n=12,
            )
            if detail("Produce stems and curled leaves"):
                stick(
                    (x, -0.454 + 0.081 * t, 1.133),
                    (x + 0.018, -0.458 + 0.081 * t, 1.189),
                    0.009,
                    bark,
                )
                leafbud(
                    (x, -0.454 + 0.081 * t, 1.161), 0.058, leaf, (0.153, 0, t * 1.144)
                )


def checkered(w, c, a):
    for s in sides:
        for j in range(5):
            a1 = 0.773 + j * 0.091
            for k in range(2):
                x = 0.101 * s + k * 0.04 * s
                box(
                    (x, -w * 0.702 + x * x * 0.911, a1),
                    (0.046, 0.032, 0.089),
                    red if (j + k) % 2 else wine,
                    0.008,
                    (0, 0, x * 1.298),
                )
    if detail("Shearling vest edging, patch and snaps"):
        belt((0, 0, 0.772), w * 1.121, 0.036, 0.725, cream)
        patch((0.127, -w * 0.652, 1.061), 0.113, 0.073, denim)


@group(
    "valley",
    "farm_hand shepherd orchard_seller post_carrier crossing_guard librarian valley_doctor fire_captain site_foreman skate_courier",
)
def valley(i, name):
    if i == 0:
        citizen(
            skin=suntan,
            hair=pecan,
            cut="short",
            facial="chin",
            hat_type="straw",
            hat_color=honey,
            hat_band=green,
            mood="grin",
            jacket=wine,
            trim=red,
            coat="coveralls",
            pants=denim,
            sleeve="rolled",
            gloves=cream,
            scale=1.074,
            w=0.241,
            left="waist",
            tool="hammer",
            right="down",
            sole="high",
            shoes=bark,
        )
    if i == 1:
        citizen(
            skin=apricot,
            hair=snowhair,
            cut="curls",
            facial="braided",
            hat_type="beanie",
            hat_color=green,
            mood="joy",
            jacket=red,
            trim=cream,
            coat="tee",
            custom=badge_sheep,
            pants=umber,
            other="bell",
            left="down",
            right="wave",
            w=0.247,
            scale=0.927,
            sole="high",
            shoes=umber,
            nose=0.051,
        )
    if i == 2:
        citizen(
            skin=umberkin,
            hair=coffee,
            cut="puffs",
            mood="grin",
            jacket=gold,
            trim=leaf,
            pants=teal,
            coat="apron",
            sleeve="rolled",
            custom=produce_tray,
            left="front",
            right="front",
            scale=0.906,
            w=0.238,
            shoes=red,
            sole="trainer",
        )
    if i == 3:
        citizen(
            skin=porcelain,
            hair=russet,
            cut="side_tail",
            hat_type="peak",
            jacket=blue,
            trim=navy,
            coat="uniform",
            shorts=True,
            pants=navy,
            tool="letter",
            right="show",
            walk=True,
            shoes=choc,
            bag="satchel",
            w=0.188,
            scale=0.958,
            collar="tie",
            tie=red,
        )
    if i == 4:
        citizen(
            skin=mahogany,
            hair="afa097",
            cut="crop",
            specs="sun",
            jacket=lime,
            trim=ivory,
            pants=dungaree,
            coat="slicker",
            gloves=white,
            left="wave",
            right="hold",
            tool="signal_paddle",
            custom=reflective,
            sole="high",
            shoes=coal,
            w=0.247,
            scale=0.983,
        )
    if i == 5:
        citizen(
            skin=suntan,
            hair=charcoal,
            cut="page",
            specs="square",
            jacket=wine,
            trim=honey,
            coat="frock",
            pants=ink,
            sole="formal",
            shoes=choc,
            tool="parcel",
            left="touch",
            scale=0.953,
            w=0.2,
            collar="bow",
            tie=cream,
        )
    if i == 6:
        citizen(
            skin=sepia,
            hair=coffee,
            cut="bun",
            jacket=white,
            trim=ice,
            pants=teal,
            coat="lab",
            custom=stethoscope,
            mood="smile",
            sole="trainer",
            bag="medkit",
            right="wave",
            left="waist",
            scale=1.029,
            shoes=pine,
        )
    if i == 7:
        citizen(
            skin=porcelain,
            hair=russet,
            cut="bob",
            hat_type="fire",
            hat_color=red,
            jacket=navy,
            trim=lemon,
            coat="coat",
            custom=reflective,
            gloves=coal,
            pants=ink,
            mood="stern",
            tool="radio",
            right="high",
            left="point",
            bag="air_rig",
            sole="high",
            shoes=ink,
            w=0.241,
            scale=1.019,
        )
    if i == 8:
        citizen(
            skin=suntan,
            hair=soot,
            cut="buzz",
            facial="stache",
            hat_type="hardhat",
            hat_color=gold,
            hat_band=white,
            jacket=orange,
            trim=cream,
            coat="vest",
            custom=utility_belt,
            sleeve="short",
            pants=nut,
            tool="map_roll",
            other="clipboard",
            left="down",
            scale=1.026,
            w=0.268,
            shoes=wood,
            sole="high",
        )
    if i == 9:
        citizen(
            skin=apricot,
            hair=charcoal,
            cut="spikes",
            jacket=heather,
            trim=lime,
            pants=dungaree,
            coat="jersey",
            mood="wink",
            bag="satchel",
            shorts=True,
            sleeve="short",
            sole="skate",
            shoes=teal,
            scale=0.868,
            walk=True,
            right="point",
            left="rest",
            w=0.189,
        )


def buoyancy(w, c, a):
    for t in sides:
        box(
            (t * w * 0.512, -w * 0.717, 0.971),
            (0.247, 0.117, 0.431),
            orange,
            0.052,
            k=2,
        )
        box((t * w * 0.578, -w * 0.769, 1.081), (0.094, 0.109, 0.052), white)
    for z in (0.878, 1.05):
        box((0, -w * 0.978, z), (w * 1.911, 0.036, 0.041), navy)
        if detail("Buoyancy vest clips and retaining loops"):
            box((0, -w * 1.055, z), (0.096, 0.019, 0.072), iron)
            box((0, -w * 1.079, z), (0.071, 0.021, 0.038), steel)


def ski_goggles(w, c, a):
    belt((0, -0.012, 1.22), 0.177, 0.061, 1.143, coal)
    for t in sides:
        with at((t * 0.089, -0.201, 1.18), (0, 0, 0.31 * t)):
            box(O, (0.181, 0.061, 0.113), coal, 0.029, k=2)
            box((0, -0.028, 0), (0.151, 0.037, 0.092), aqua, 0.018)
            if detail("Lens glints, straps and zipper pull"):
                box(
                    (-0.016, -0.049, 0.008),
                    (0.064, 0.013, 0.014),
                    ice,
                    0.006,
                    (0, -0.441, 0),
                )


def instrument(w, c, a):
    box((0, -w * 0.816, 0.966), (0.276, 0.094, 0.207), ivory, 0.041)
    gauge((-0.051, -w * 0.816 - 0.049, 0.98), 0.071)
    if detail("Indicator lamps and suit hose"):
        for j in range(3):
            disk(
                (0.077, -w * 0.816 - 0.046, 0.924 + 0.046 * j),
                0.017,
                0.027,
                [red, lime, lamp][j],
            )
        curl(
            [
                (-0.106, -0.223, 0.899),
                (-0.249, -0.381, 0.423),
                (-0.28, 0.203, 0.862),
                (-0.203, 0.26, 0.96),
            ],
            0.031,
            slate,
        )
    if c == white:
        with at((0, 0, 1.489)):
            ell(O, (0.342, 0.33, 0.349), glass, n=26)
            ring((0, -0.109, -0.007), 0.326, 0.033, ivory, Y, n=24)
            belt((0, 0, -0.246), 0.231, 0.069, 1, gun)


@group(
    "routes",
    "trawler_skipper lobster_fisher ferry_operator beach_rescue alpine_guide piste_patroller lumberjack canyon_rancher tunnel_miner balloon_pilot",
)
def route_workers(i, name):
    if i == 0:
        citizen(
            skin=apricot,
            hair=snowhair,
            cut="short",
            facial="full",
            hat_type="peak",
            hat_color=ivory,
            hat_band=brass,
            jacket=navy,
            trim=gold,
            coat="uniform",
            pants=dungaree,
            custom=epaulettes,
            scale=1.045,
            w=0.251,
            sole="formal",
            shoes=ink,
            tool="map_roll",
            left="point",
            nose=0.042,
        )
    if i == 1:
        citizen(
            skin=mahogany,
            hair=coffee,
            cut="crop",
            mood="grin",
            hat_type="rain",
            jacket=gold,
            trim=orange,
            coat="slicker",
            pants=green,
            sole="high",
            shoes=pine,
            tool="fish",
            left="waist",
            right="show",
            scale=0.991,
            gloves=pine,
        )
    if i == 2:
        citizen(
            skin=suntan,
            hair=ink,
            cut="twists",
            hat_type="beanie",
            hat_color=red,
            jacket=white,
            trim=navy,
            coat="marine",
            pants=denim,
            custom=buoyancy,
            tool="radio",
            left="wave",
            walk=True,
            shoes=ink,
            scale=1.013,
        )
    if i == 3:
        citizen(
            skin=umberkin,
            hair=flaxen,
            cut="bun",
            specs="sun",
            jacket=red,
            trim=white,
            pants=gold,
            coat="jersey",
            shorts=True,
            sleeve="short",
            insignia="medic",
            mood="grin",
            tool="megaphone",
            right="high",
            left="point",
            shoes=ivory,
            sole="trainer",
            scale=1.07,
            w=0.213,
        )
    if i == 4:
        citizen(
            skin=porcelain,
            hair=russet,
            cut="side_tail",
            hat_type="earflap",
            hat_color=heather,
            hat_band=pink,
            jacket=teal,
            trim=ice,
            coat="puffer",
            custom=ski_goggles,
            pants=navy,
            bag="trail_pack",
            gloves=heather,
            tool="hand_lamp",
            walk=True,
            sole="high",
            shoes=coal,
            scale=0.946,
            w=0.228,
        )
    if i == 5:
        citizen(
            skin=umberkin,
            hair=choc,
            cut="buzz",
            facial="round",
            hat_type="beanie",
            hat_color=blue,
            jacket=red,
            trim=white,
            coat="parka",
            pants=coal,
            gloves=ink,
            tool="radio",
            right="high",
            left="waist",
            insignia="medic",
            bag="medkit",
            sole="high",
            shoes=ink,
            w=0.251,
            scale=1.022,
        )
    if i == 6:
        citizen(
            skin=suntan,
            hair=cider,
            cut="short",
            facial="braided",
            hat_type="beanie",
            hat_color=red,
            hat_band=ink,
            jacket=red,
            trim=wine,
            coat="shirt",
            custom=checkered,
            sleeve="rolled",
            pants=denim,
            gloves=nut,
            tool="hammer",
            left="waist",
            mood="laugh",
            w=0.284,
            scale=1.117,
            shoes=bark,
            sole="high",
        )
    if i == 7:
        citizen(
            skin=sepia,
            hair=coffee,
            cut="braid",
            hat_type="cowboy",
            hat_color=honey,
            hat_band=bark,
            jacket=mint,
            trim=cream,
            coat="shirt",
            pants=denim,
            sleeve="rolled",
            custom=utility_belt,
            collar="kerchief",
            tie=red,
            shoes=nut,
            sole="high",
            mood="wink",
            left="wave",
            right="waist",
            scale=1.041,
        )
    if i == 8:
        citizen(
            skin=porcelain,
            hair=choc,
            cut="short",
            facial="stache",
            hat_type="miner",
            hat_color=orange,
            jacket=dungaree,
            trim=gold,
            pants=slate,
            coat="coveralls",
            custom=utility_belt,
            other="hand_lamp",
            left="show",
            right="touch",
            walk=True,
            sleeve="short",
            w=0.254,
            scale=0.936,
        )
    if i == 9:
        citizen(
            skin=apricot,
            hair=russet,
            cut="page",
            hat_type="pilot",
            hat_color=bark,
            hat_band=brass,
            mood="wow",
            jacket=nut,
            trim=cream,
            coat="coat",
            pants=wood,
            collar="scarf",
            tie=red,
            bag="chute",
            gloves=slate,
            shoes=soot,
            sole="high",
            right="point",
            left="rest",
            scale=0.982,
        )


def carnival(w, c, a):
    belt((0, 0, 1.226), 0.239, 0.066, 0.878, white)
    for j in range(10):
        ell(
            (0.219 * cos(j * T / 10), 0.184 * sin(j * T / 10), 1.212),
            (0.08, 0.069, 0.047),
            white,
            n=10,
        )
    if detail("Juggling pom-poms and patchwork buttons"):
        for j in range(3):
            ell((0, -w * 0.851, 0.846 + 0.121 * j), 0.049, [red, gold, aqua][j])
        for j in range(5):
            p = (0.541 - 0.27 * j, -0.176, 1.219 + 0.841 * sin(j * P / 4))
            with part("Ball_" + str(j + 1), p):
                ell(p, 0.068, [cherry, gold, aqua][j % 3])


def cloak(w, c, a):
    # Rounded mantle tapering into a lower hem behind the actor.
    with at((0, 0.104, 0.904), (0.195, 0, 0)):
        cloth(
            O,
            [
                (0.367, -0.532),
                (0.373, -0.501),
                (0.301, 0.154),
                (0.246, 0.289),
                (0.116, 0.341),
            ],
            0.426,
            c,
        )
        if detail("Cape hem piping and decorative clasp"):
            belt((0, 0, -0.459), 0.364, 0.051, 0.442, a)
            star((0, 0.145, -0.281), 0.114, lemon, 0.027)
    star((0, -w * 0.811, 1.147), 0.067, gilt, 0.042)


def band(w, c, a):
    tube(
        [
            (-0.179, 0.027, 1.202),
            (-0.22, -0.134, 1.147),
            (0.211, -0.131, 0.767),
            (0.19, 0.081, 0.653),
        ],
        0.036,
        lemon,
    )
    disk((0, -0.331, 0.689), 0.243, 0.34, red, Z)
    for t in sides:
        cyl((0, -0.331, 0.688 + 0.156 * t), 0.251, 0.041, cream)
    if detail("Brass snare lugs, webbing and clasp"):
        for x, y in circle(10):
            cyl((x * 0.238, y * 0.239 - 0.33, 0.683), 0.019, 0.344, gold)
        for t in sides:
            stick((t * 0.174, -0.386, 1.077), (0.073 * t, -0.327, 0.916), 0.015, honey)
            ell((0.071 * t, -0.334, 0.924), 0.029, ivory)


@group(
    "events",
    "launch_engineer rocket_pilot field_researcher stunt_rider festival_announcer parade_drummer fair_juggler stage_magician harvest_monarch mountain_wizard",
)
def events(i, name):
    if i == 0:
        citizen(
            skin=mahogany,
            hair=snowhair,
            cut="short",
            facial="stache",
            specs="round",
            jacket=ivory,
            trim=teal,
            coat="lab",
            tool="clipboard",
            left="point",
            insignia="star",
            pants=slate,
            shoes=ink,
            sole="formal",
            collar="tie",
            tie=orange,
            scale=1.046,
        )
    if i == 1:
        citizen(
            skin=apricot,
            hair=russet,
            cut="short",
            jacket=white,
            trim=orange,
            coat="parka",
            custom=instrument,
            pants=white,
            gloves=gray,
            shoes=white,
            sole="high",
            bag="jetpack",
            mood="grin",
            right="wave",
            left="rest",
            w=0.237,
            scale=1.046,
        )
    if i == 2:
        citizen(
            skin=porcelain,
            hair=coffee,
            cut="side_tail",
            specs="square",
            hat_type="slouch",
            hat_color=sand,
            jacket=sage,
            trim=cream,
            pants=wood,
            sleeve="short",
            coat="dungarees",
            bag="trail_pack",
            other="radio",
            tool="lens",
            right="high",
            walk=True,
            scale=0.975,
            w=0.203,
        )
    if i == 3:
        citizen(
            skin=sepia,
            hair=soot,
            cut="buzz",
            hat_type="biker",
            hat_color=gold,
            jacket=red,
            trim=ivory,
            pants=red,
            gloves=cream,
            sole="high",
            shoes=red,
            coat="uniform",
            custom=epaulettes,
            insignia="star",
            tool="race_flag",
            right="show",
            left="waist",
            scale=1.012,
        )
    if i == 4:
        citizen(
            skin=umberkin,
            hair=charcoal,
            cut="quiff",
            facial="handlebar",
            mood="laugh",
            hat_type="silk",
            hat_color=ink,
            jacket=cherry,
            trim=gold,
            pants=dungaree,
            coat="formal",
            other="megaphone",
            left="high",
            right="show",
            gloves=white,
            custom=epaulettes,
            collar="bow",
            tie=navy,
            sole="formal",
            w=0.254,
            scale=1.061,
        )
    if i == 5:
        citizen(
            skin=suntan,
            hair=coffee,
            cut="page",
            hat_type="peak",
            hat_color=white,
            jacket=teal,
            trim=gold,
            coat="uniform",
            custom=band,
            gloves=white,
            shoes=ink,
            sole="high",
            pants=ivory,
            mood="grin",
            right="front",
            left="front",
            scale=0.924,
        )
    if i == 6:
        citizen(
            skin=porcelain,
            hair=russet,
            cut="puffs",
            jacket=lilac,
            trim=lemon,
            pants=teal,
            coat="tunic",
            custom=carnival,
            mood="wow",
            right="show",
            left="high",
            shoes=red,
            sole="trainer",
            w=0.213,
            scale=0.927,
        )
    if i == 7:
        citizen(
            skin=suntan,
            hair=charcoal,
            cut="long",
            mood="wink",
            jacket=indigo,
            trim=wine,
            pants=ink,
            hat_type="silk",
            hat_color=indigo,
            coat="tux",
            custom=cloak,
            gloves=white,
            other="letter",
            right="show",
            left="high",
            sole="formal",
            shoes=ink,
            scale=0.997,
        )
    if i == 8:
        citizen(
            skin=sepia,
            hair=snowhair,
            cut="curls",
            hat_type="crown",
            mood="joy",
            jacket=wine,
            trim=gold,
            pants=choc,
            coat="gown",
            custom=cloak,
            collar="medal",
            tool="posy",
            right="hold",
            left="wave",
            w=0.242,
            sole="formal",
            shoes=cream,
        )
    if i == 9:
        citizen(
            skin=suntan,
            hair=snowhair,
            cut="long",
            facial="braided",
            hat_type="wizard",
            hat_color=indigo,
            hat_band=gold,
            jacket=indigo,
            trim=gold,
            pants=ink,
            coat="tunic",
            custom=cloak,
            specs="round",
            tool="map_roll",
            other="hand_lamp",
            left="high",
            w=0.26,
            scale=1.036,
        )


@group(
    "hats",
    "courier_cap knitted_beanie hard_hat sun_hat pastry_toque captain_peak artists_beret aviator_goggles ranch_stetson silk_top wizard_hat carnival_crown slouch_hat wool_earflaps yellow_souwester",
)
def headwear(i, name):
    choices = [
        ("cap", blue, white),
        ("beanie", red, cream),
        ("hardhat", gold, white),
        ("straw", honey, teal),
        ("toque", white, cherry),
        ("peak", white, brass),
        ("beret", wine, ink),
        ("pilot", bark, brass),
        ("cowboy", oak, nut),
        ("silk", ink, cherry),
        ("wizard", indigo, gold),
        ("crown", gold, ivory),
        ("slouch", sage, wood),
        ("earflap", sky, wool),
        ("rain", gold, orange),
    ]
    note(ground=0, mount="Hat")
    hat(*choices[i])


@group(
    "handheld",
    "delivery_manifest field_radio wedding_posy crossing_paddle checkered_flag press_camera megaphone handheld_beacon route_map baking_whisk enamel_kettle marshal_baton",
)
def equipment(i, name):
    note(ground=0, mount="Grip_R", alternative="Grip_L")
    carried(
        HANDHELD[i],
        [ocean, ink, rose, red, ink, coal, red, gold, teal, red, aqua, ink][i],
        ivory,
    )


@group(
    "packs",
    "postal_satchel camping_pack air_tanks rescue_bundle stunt_jetpack parachute_pack florist_hod guitar_case",
)
def packs(i, name):
    note(ground=0, mount="Back")
    pack(
        BAGS[i],
        [wood, teal, lemon, red, orange, indigo, leaf, stone][i],
        [honey, orange, red, white, white, red, gold, choc][i],
    )
