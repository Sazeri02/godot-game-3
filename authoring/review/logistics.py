"""V4 loading points, freight lifts and roadside services."""

from dock16 import prepare, review_dock
import collect16
import transfer16
import recovery16


def build(ident, family, index, name, fn):
    group, slot = divmod(ident - 1480, 7)
    prepare(ident)
    (collect16, transfer16, recovery16)[group].STATIONS[slot]()


def finish(ident, family, index, name):
    review_dock(ident)
