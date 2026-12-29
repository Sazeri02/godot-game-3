# Working on the model library

## Layout and IDs

* `plan.py` assigns fixed ID ranges to books. A book is a top-level category. A family is a set of related models built by one recipe. The ordered `GROUPS` list in each kit assigns IDs in sequence. Never reorder, insert or reuse IDs. Add new IDs in a new range.
* `kits/<book>.py` contains Blender recipes. `clay.py` defines geometry, named parts and the common palette. `motors.py` provides rolling stock components. Work in metres with Blender Z up and -Y forward. All angle arguments are radians. Source files are grouped by family, up to ten assets per .blend. Each collection name is the full four-digit slug.
* `game/catalog` indexes GLBs, source groups, dimensions, bounds, attachment and motion nodes. Godot vectors use [x, y, z] in metres. The asset root is grounded unless the record represents a floating object or specifies a reference plane. The horizontal origin is the design datum.
* `game/art` contains standalone glTF 2.0 binary scenes. The compiler reads Blender mesh data, including split normals and vertex colors. Surface classes combine same-finish details. Color data uses the **Pigment** point attribute in Blender and linear COLOR_0 in glTF. There are no external textures or UV dependencies. Preserve vertex colors when editing. For painted textures add a UV map before unwrapping.
* In Blender use linked selection in Edit mode to select an individual welded shell. Moving subassemblies use separate objects. An empty whose local label starts with Mount_ is an attachment. Blender object names have a four-digit namespace that is stripped on GLB export. Left and right refer to local negative and positive X. The wheel axis is local X.
* Visual meshes can contain overlapping shells, internal faces and open trim. They are intended for display, not 3D printing or automatic rigid body collision. Build simple box, capsule and convex proxies appropriate for each task. Check center of mass independently of visual bounds.

## Rebuild

From the repository root on Linux with Blender 4.3.2, Godot 4 and Python with NumPy, Pillow and DejaVu Sans installed:

```sh
blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/build.py -- vehicles
blender -b -t 3 --factory-startup --python-exit-code 1 -P authoring/proof.py -- --select '01*' --size 388 --samples 18
python authoring/sheets.py vehicles
python authoring/index.py
python authoring/audit.py --only vehicles
godot --headless --path game -s check.gd -- 01_vehicles 24
```

Use `all` in place of a book key for build and sheets, and omit the select filter on proof. Use the full audit with no options after all books exist. Use `--only 0001` on the build to troubleshoot a model, then rebuild the entire book before committing it. A single-file proof does not update the shared source, guide or checksums. Never regenerate the source packs over hand edits. First port the edits into the recipe or preserve them in a separate file.

## Three refinements after the initial build

1. V0 captures the assembled low-resolution forms. V1 shapes bevels and refines curved silhouettes.
2. V2 adds authored functional and decorative geometry. Each asset’s additions are described in `docs/revisions`.
3. V3 casts short local visibility rays against the mesh with Blender BVH, grades lower surfaces, and bakes the result to the colors. Moving parts use their own coordinate frames. This is a shading pass and generally has the same triangle count as V2.

The builder saves intermediate GLBs under ignored `.scratch/v0`, `v1`, `v2`, plus a final GLB in the Godot project. It rejects unchanged revisions. The JSONL logs record all four SHA-256 checksums and triangle counts. They document passes on the current asset, not a Git history of intermediate binaries. Recipes use local seeded randomness. Floating-point output and native file serialization can vary with Blender and platform.

## Release checks

```sh
npm install --prefix .scratch gltf-validator
NODE_PATH=.scratch/node_modules node authoring/check-glb.cjs game/art
godot --headless --path game --import
godot --headless --path game -s check.gd -- --packed
```

Validate the raw GLBs as well as imported scenes. Review the rendered plates for scale, silhouette and alignment. The point-set audit ignores color, node names, translation and scaling. Geometry uniqueness alone does not establish design quality. Use each assembly at its intended scale. No animation, physics behavior or game scripts are embedded in these models.
