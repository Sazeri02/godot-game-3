# Matching the Blender palette in Godot

![The Bluebell pickup on a gravel lane, in Godot Compatibility](gallery/cake-in-godot.jpg)

The GLBs store linear vertex RGB as required by glTF, plus sRGB albedo textures for paint, fabric, timber and road surfaces. On Godot 4.8's Compatibility renderer, standard vertex color materials read those vertex values directly into the display-space albedo. Midtones come out too dark. The inspection scenes use [DeliveryLibrary](../game/inspection/library.gd) to correct this when a model is instanced.

![An unlit section of road in three color states](gallery/palette.jpg)

From left to right the samples are raw Compatibility output, the display correction and the same aggregate texture multiplied by a solid reference swatch. The corrected model retains its shaded edges, sealed cracks, paint and roadside details. The reference deliberately ignores all vertex paint.

## Using a model

For this project's Godot scenes, load the model by ID. The loader handles the check and shares the corrected mesh while it is in use.

```gdscript
var library := DeliveryLibrary.new()
var truck := library.instance(1)
add_child(truck)
```

For a standalone GLB instantiated separately, copy [pigment.gd](../game/inspection/pigment.gd) to your project. Keep a single helper for repeated scenery. Call it on the newly instantiated model before changing its materials.

```gdscript
var pigment := DeliveryPigment.new()

func show_model(scene: PackedScene) -> void:
    var instance := scene.instantiate() as Node3D
    if DeliveryPigment.needed():
        pigment.apply(instance)
    add_child(instance)
```

* The correction targets standard vertex-color materials in this library. Forward+, Mobile, Blender and external glTF viewers use the original assets. Setting `library.match_colors = false` disables the display adjustment.
* The source material and on-disk GLB stay unchanged. A raw GLB dragged into the Compatibility editor still shows unadjusted colors until the helper runs. A corrected mesh is for display only. Export from the original.
* Keep color correction out of custom shaders that already decode the original linear vertex values. Headless geometry checks skip the display copy.
* The helper updates RGB using the format's attribute offset and stride. It preserves opacity, texture coordinates, shape and mesh LODs. The cache holds weak references. First instantiation has a CPU cost, so pre-load large groups outside time-critical frames.

## Test

After import, run the following with a graphics display or a virtual one such as Xvfb. The test reads the updated graphics buffers. Godot's dummy headless driver cannot verify those writes.

```sh
godot4.8 --path game --rendering-method gl_compatibility --audio-driver Dummy -s inspection/check_pigment.gd -- --all
```

