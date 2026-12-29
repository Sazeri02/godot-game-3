## Reparent an authored piece without changing its world pose. Both scene nodes
## must be in the tree. Saving weak references lets the application consume it.
class_name DeliveryTransfer
extends RefCounted

static func take(model: Node3D, label: String, container: Node3D) -> Node3D:
    if not model or not container or not model.is_inside_tree() or not container.is_inside_tree() or model.has_meta("taken"):
        return null
    var piece := model.find_child(label, true, false) as Node3D
    if not piece or piece == container or piece.is_ancestor_of(container) or container == model:
        return null
    model.set_meta("taken", [weakref(piece), weakref(piece.get_parent()), piece.transform, piece.name])
    piece.reparent(container, true)
    return piece

static func restore(model: Node3D) -> bool:
    if not model or not model.has_meta("taken"):
        return false
    var cache: Array = model.get_meta("taken")
    var piece := cache[0].get_ref() as Node3D
    var parent := cache[1].get_ref() as Node3D
    if not piece or not parent:
        return false
    piece.reparent(parent, false)
    piece.name = cache[3]
    piece.transform = cache[2]
    model.remove_meta("taken")
    return true

