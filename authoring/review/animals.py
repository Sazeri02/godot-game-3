"""Rebuild the wildlife at the original IDs and routes."""

from forms import *

from flock import *
from plumage import *
from stable import *
from thicket import *
from savanna import *
from tidepool import *
from companions import *


def build(ident, family, index, name, fn):
    if ident == 1020:
        buttercup()
    elif ident == 1021:
        sleeping_bear()
    elif 1022 <= ident <= 1023:
        [daisy, piglet][ident - 1022]()
    elif 1024 <= ident <= 1025:
        [golden_hen, cliff_goat][ident - 1024]()
    elif 1026 <= ident <= 1027:
        [pony, donkey][ident - 1026]()
    elif 1028 <= ident <= 1030:
        [mallard, goose, rabbit][ident - 1028]()
    elif ident == 1031:
        deer()
    elif 1032 <= ident <= 1033:
        [fox, raccoon][ident - 1032]()
    elif 1034 <= ident <= 1035:
        [squirrel, timber][ident - 1034]()
    elif 1036 <= ident <= 1037:
        [moose, badger][ident - 1036]()
    elif 1038 <= ident <= 1039:
        [hedgehog, beaver][ident - 1038]()
    elif ident == 1040:
        elephant()
    elif ident == 1041:
        giraffe()
    elif 1042 <= ident <= 1043:
        [penguin, panda][ident - 1042]()
    elif ident == 1044:
        kangaroo()
    elif 1045 <= ident <= 1046:
        [crocodile, zebra][ident - 1045]()
    elif ident == 1047:
        llama()
    elif ident == 1048:
        camel()
    elif ident == 1049:
        ostrich()
    elif ident == 1050:
        comet()
    elif ident == 1051:
        reef_shark()
    elif ident == 1052:
        octopus()
    elif ident == 1053:
        sea_turtle()
    elif ident == 1054:
        sand_crab()
    elif ident == 1055:
        lobster()
    elif ident == 1056:
        dolphin()
    elif ident == 1057:
        seal()
    elif ident == 1058:
        delivery_dog()
    elif ident == 1059:
        marmalade()
    elif ident == 1060:
        pigeon()
    elif ident == 1061:
        herring_gull()
    elif ident == 1062:
        tawny_owl()
    elif ident == 1063:
        macaw()
    elif ident == 1064:
        cave_bat()
    else:
        raise ValueError(name)


def finish(ident, family, index, name):
    # Reference the rubber deck in the horse trailer. Keep the carrier's
    # own offset, then allow for the different nose and tail clearances.
    stall = {1020: 0, 1022: -0.181, 1023: 0, 1025: 0, 1026: -0.071, 1027: -0.038}
    if ident in stall:
        socket("Stall", (0, stall[ident], 0))
        note(transport={"86": dict(carrier="Deck", cargo="Stall", stow=[])})
    if ident == 1027:
        note(clearance=["Freight_L", "Freight_R"])
    # The compiler places the lowest vertex at the origin unless the asset
    # specifies a swimming/flight datum. Match this shift for physics data.
    data = source.model.info
    if "ground" not in data:
        base = min(v.z for piece in source.model.parts.values() for v in piece.v)
        if "stride" in data and abs(base) > 0.00001:
            raise ValueError((name, "stance", base))
        for shape in data["bodies"]:
            shape["p"][1] = round(shape["p"][1] - base, 6)
