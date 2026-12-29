"""Fitting the garage components to their attachment points."""

from running_gear import *
from rig_seats import trailer_seats
from engines import block, alternate
from decks import make_bed
from towing import towable
from lifting import equipment
from tackle import tackle, hold
from frame_shop import structure
from pods import container
from balance import support
from stunts import experiment
from coach_trim import ornament
from body_shop import protection, electrics


def build(ident, family, index, name, fn):
    if family == "wheels":
        wheel_shop(index)
    elif family == "power" and index < 5:
        block(index)
    elif family == "power":
        alternate(index)
    elif family == "beds":
        make_bed(index)
    elif family == "trailers":
        towable(index)
    elif family == "lifting":
        equipment(index)
    elif family == "rigging":
        tackle(index)
    elif family == "restraints":
        hold(index)
    elif family == "structure":
        structure(index)
    elif family == "containers":
        container(index)
    elif family == "stabilizers":
        support(index)
    elif family == "armor":
        protection(index)
    elif family == "experimental":
        experiment(index)
    elif family == "trim":
        ornament(index)
    elif family == "electrical":
        electrics(index)
    elif family == "suspension":
        suspension_shop(index)
    else:
        fn(index, name)


def finish(ident, family, index, name):
    trailer_seats(ident)
    if family == "wheels":
        if index == 3:
            focus("Brake", "Fixed red caliper. Spin the rim and rotor together.")
        return
