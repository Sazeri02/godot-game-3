"""All reviewed impact models are rebuilt from their V4 counterpart in Blender.

The issued V0–3 recipes in kits/wreckage.py are preserved for reference.
"""

import importlib
from fracture15 import tidy

MODULES = {
    "sweets": "patisserie15",
    "picnic": "picnic15",
    "furniture": "furnishings15",
    "glassware": "crystal15",
    "farm": "farm15",
    "freight": "freight15",
    "salvage": "salvage15",
    "roadside": "roadside15",
    "oddities": "curios15",
}


def build(ident, family, index, name, fn):
    recipe = getattr(importlib.import_module(MODULES[family]), name)
    recipe()


def finish(ident, family, index, name):
    tidy()
