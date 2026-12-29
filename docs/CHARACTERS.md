# Residents and equipment

[Browse the renders](books/10_people.md) · [Model records](../game/catalog/10_people.json) · [Fitting helper](../game/inspection/wardrobe.gd)

IDs 1065 through 1114 are residents. Each is a complete, posed figure with rigid joints, built-in clothing and selected equipment. They suit a miniature-style crowd or a close delivery handoff. They have no skin weights or animation clips. Pose parts individually or author transform tracks on the named pivots. Reset the transforms to the imported pose before changing animation sets. Arms and head turns in the resting pose vary by character.

The positive X arm is labeled `_R` across the set. Names refer to the library axes. A character looking at the camera can therefore have a different anatomical right.

| Chain | Nodes in order |
|---|---|
| Core | Hips → Chest → Head |
| Legs | Thigh_L → Shin_L → Foot_L and their _R counterparts |
| Arms | Shoulder_L → Elbow_L → Hand_L and their _R counterparts |
| Landmarks | Mount_Belt, Mount_Face, Mount_Sole_L, Mount_Sole_R |

## Change a prop in Godot 4

An attachment model has its origin at the fastening point. Its loose mesh can extend beneath the local origin. Load the corresponding JSON records in addition to the scenes. The helper accepts two instantiated scene roots and two records. It uses the resident’s scale and head angle to line up the prop at the joint. The project does not require a plugin.

| IDs | Category | Attachment | Hidden when equipped |
|---|---|---|---|
| 1115–1129 | Headwear | Mount_Hat | Headwear |
| 1130–1141 | Handheld item | Mount_Grip_R or Mount_Grip_L | Tool_R or Tool_L |
| 1142–1149 | Back equipment | Mount_Back | Backpack |

```gdscript
extends Node3D

const Wardrobe = preload("res://inspection/wardrobe.gd")

func _ready() -> void:
    var records: Array = JSON.parse_string(FileAccess.get_file_as_string(
        "res://catalog/10_people.json"))
    var by_id := {}
    for entry in records:
        by_id[int(entry.id)] = entry
    var actor_data: Dictionary = by_id[1065]
    var gear_data: Dictionary = by_id[1116]
    var actor: Node3D = load(actor_data.file.replace("game/", "res://")).instantiate()
    var hat: Node3D = load(gear_data.file.replace("game/", "res://")).instantiate()
    add_child(actor)
    if not Wardrobe.equip(actor, actor_data, hat, gear_data):
        hat.free()
    # Wardrobe.clear_slot(actor, "Hat") restores the original.
```

The helper owns a fitted instance. Pass a new unparented instance when replacing gear. A failed call leaves the item in the caller’s care. For a handheld item the optional fifth argument can be `"Grip_L"`. An item follows its mounting joint when the figure moves. Large hairstyles, beards, a helmet, a tucked arm, a long tool or a full backpack can intersect. Check your specific outfit and pose. Use the attached item’s local transform for costume-specific offsets.

## Regression test

```sh
godot --headless --path game -s inspection/check_wardrobe.gd
godot --headless --path game --import
godot --headless --path game -s inspection/check_wardrobe.gd -- --packed
```

The test moves each character, rotates its chest and tries 47 slot combinations on it. It checks mount alignment, character scale, removal and restoration of the original item. This is a transform and hierarchy check. It does not measure mesh penetration.

