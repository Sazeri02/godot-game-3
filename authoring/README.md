# Working on the model library

## Layout and IDs

* `plan.py` assigns fixed ID ranges to books. A book is a top-level category. A family is a set of related models built by one recipe. The ordered `GROUPS` list in each kit assigns IDs in sequence. Never reorder, insert or reuse IDs. Add new IDs in a new range.
* `kits/<book>.py` contains Blender recipes. `clay.py` defines geometry, named parts and the common palette. `motors.py` provides rolling stock components. Work in metres with Blender Z up and -Y forward. All angle arguments are radians. Source files are grouped by family, up to ten assets per .blend. Each collection name is the full four-digit slug.
* `game/catalog` indexes GLBs, source groups, dimensions, bounds, attachment and motion nodes. Godot vectors use [x, y, z] in metres. The asset root is grounded unless the record represents a floating object or specifies a reference plane. The horizontal origin is the design datum.
* `game/art` contains standalone glTF 2.0 binary scenes. The compiler reads Blender mesh data, including split normals and vertex colors. Surface classes combine same-finish details. Color data uses the **Pigment** point attribute in Blender and linear COLOR_0 in glTF. Some finishes add explicit UVs and a packed enamel, woven fabric or timber image. Both formats carry those textures internally. Use Material Preview or Rendered mode for these pieces. Preserve vertex colors when editing.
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

Use `all` in place of a book key for build and sheets, and omit the select filter on proof. Use the full audit with no options after all books exist. Use `--only 0001` on the build to troubleshoot a model, then rebuild the entire book before committing it. A single-file proof does not update the shared source, guide or checksums. To update a few IDs in an existing, fully reviewed book, pass `--refresh 37,54` to the build command for that book. This rebuilds the complete Blender packs that contain those IDs, their GLBs and the associated rows in the catalog and revision history. Regenerate both render angles, plates, sheets and any dependent checks afterwards. Never regenerate the source packs over hand edits. First port the edits into the recipe or preserve them in a separate file.

## Original build and later review

1. V0 captures the assembled low-resolution forms. V1 shapes bevels and refines curved silhouettes.
2. V2 adds authored functional and decorative geometry. Each asset’s additions are described in `docs/revisions`.
3. V3 casts short local visibility rays against the mesh with Blender BVH, grades lower surfaces, and bakes the result to the colors. Moving parts use their own coordinate frames. This is a shading pass and generally has the same triangle count as V2.

4. V4 follows the completion of the entire first catalog. Files in `review/` contain the art direction and edits for each book. The builder reads the issued V0–V3 history, rebuilds the final design and records the revised hash, triangle count and changes. Every reviewed entry must supply an edit description. If a book has a review recipe, keep the corresponding ledger when rebuilding it.

The [first release](https://github.com/Sazeri02/godot-game-3/tree/b7e82f671636b042d6e9c2636b583b2e5a1591d1) contains the original recipes, the logs for the first four versions and the V3 GLBs. Earlier temporary builds live under ignored scratch folders. Each log line identifies one model, including the SHA-256 checksum and triangle count of each version. Recipes use seeded randomness. Floating-point output and native file serialization can vary with Blender and platform.

### V4 tools

* `refit.py` provides section lofts, rim and inset profiles, material tools and selection of whole shapes within one rigid part. Each review recipe can rebuild a design or edit the existing recipe. Start with `review/<book>.py` and its imports. Avoid moving a bare mesh away from a socket that should follow it.
* `paintshop.py` builds packed albedo maps. Prefix a color with B for timber, F for woven fabric or P for a vehicle paint scheme defined in the coat table. In the V4 recipes use `board(swatch)` to reuse a palette color on timber. `economy.py` removes same-winding duplicates and triangles completely enclosed by a single opaque volume of the same rigid part in the runtime mesh. Source geometry stays editable in Blender.
* `layers.py` trims overlaps between coincident front faces at export. The last coat in one opaque rigid part takes precedence. UV coordinates, normals and paint are interpolated at each cut. Moving pieces and transparent surfaces are kept separate. The signed triangle count change is `surface_delta` in the catalog. The runtime total equals the Blender count minus `culled` plus `surface_delta`, treating missing counts as zero.
* `python authoring/depth_check.py game/art/05_buildings --size 244` rasterises the opaque GLB faces from eight directions and reports visible depth ties. It needs NumPy and a C++17 compiler on Linux. Coordinates in the report use Blender XYZ. Check high counts against the source and rerun a single file at `--size 944` to look for recurring thin edges. This is a sampled diagnostic.
* See [the building guide](../docs/BUILDINGS.md) for architecture attachments, wall openings, parking positions and tests with delivery loads.
* Run `blender -b -t 2 --factory-startup --python-exit-code 1 -P authoring/contacts.py -- 1-24 --where` to find disconnected detail clusters in the authored rest pose. Change the range or pass several ranges. A large gap can expose a missing bracket or hub. Check the render and the intended movement before joining parts. A floor grouping, a hidden insert, or a deliberate clearance around a hinge can also appear here.
* To reproduce a book comparison, place the original GLBs under `.scratch/v3/game/art`. Use `proof.py --input .scratch/v3/game/art --out .scratch/v3/stills` as the arguments after Blender's script separator, then add `--angle 143 --elevation 15` for `.scratch/v3/back`. Render the revised files into `.scratch/stills` and `.scratch/v4back` with the corresponding cameras. Run `python authoring/plates.py vehicles` to regenerate the four-view prints and change lists. Substitute another book key when needed.
* See [the garage guide](../docs/GARAGE.md) for frame, wheel, bed, coupling, lifting and accessory checks. The reverse proof of wheels 0025–0044 uses `--angle -128 --elevation 15` on both versions to show the brake side.
* Read [the vehicle guide](../docs/VEHICLES.md) before changing the deck, axles, lift, sliding door or rigged equipment. Run the cargo fit generator after changing a deck or payload.

## Release checks

```sh
npm install --prefix .scratch gltf-validator
NODE_PATH=.scratch/node_modules node authoring/check-glb.cjs game/art
godot --headless --path game --import
godot --headless --path game -s check.gd -- --packed
```

Validate the raw GLBs as well as imported scenes. Review the rendered plates for scale, silhouette and alignment. The point-set audit ignores color, node names, translation and scaling. Geometry uniqueness alone does not establish design quality. Use each assembly at its intended scale. No animation, physics behavior or game scripts are embedded in these models.

## Later cargo passes

Start with [the cargo guide](../docs/CARGO.md) for example combinations and the complete checks. `forms.py` adds continuous profiles, extrusions with holes, guided straps, inclined shafts and a surface probe. `review/cargo.py` dispatches by fixed ID. Changes to `fossils.py` affect both the display skull and the mounted skeleton. The same applies to `harbour.py` for the lobster boat and trawler. Regenerate all affected packs and retest both models.

For [nature](../docs/NATURE.md), `K` is riven bark, `U` is canopy and `Q` is fractured stone. All three use packed seamless albedo maps. `growth.py` carries a frame along a branch and wraps the bark around it. `outcrop.py` builds convex solids by intersecting cut planes and splits the faces along mineral veins. Coordinates in `solids`, `relief` and `limbs` are already in Godot space. Preserve a zero ground datum when adding these fields. Use `authoring/botany_check.py` and `game/inspection/check_nature.gd` after editing them.

The additional `J` finish is glossy paint. `H` is a polished metal. `E`, `A`, `D` and `V` add warm, green, cyan or violet emission. The source palette and GLB definitions are in `clay.py` and `compile_asset.py`. Export replaces changed GLBs atomically and keeps byte-identical files intact.

Validate the editable Blender sources independently with the following command. Omit the book names to check all source files. This reads the saved collections, verifies asset IDs, node parenting and local offsets against the corresponding GLBs, checks vertex paint and confirms the included images are packed.

```sh
blender -b -t 1 --factory-startup --python-exit-code 1 -P authoring/check_native.py -- vehicles parts cargo
```

### Studio views

```sh
mkdir -p .scratch
blender -b -t 3 --factory-startup --python-exit-code 1 -P authoring/showroom.py -- --vehicle 1 --load 210 --yaw 180 --angle 165 --elevation 10 --ratio .974 --size 1172 --samples 32 --pose 210,Tier_2,-3 --pose 210,Tier_3,-4 --pose 210,Topper,-6 --out .scratch/cake.png
blender -b -t 3 --factory-startup --python-exit-code 1 -P authoring/showroom.py -- --vehicle 13 --trailer 90 --turn -14 --load 380 --angle 58 --samples 36 --size 1392 --out .scratch/moving.png
```

The standard proof scripts use CPU Cycles. The optional `DDI_DENOISE` environment variable points to an external directory containing the Linux `oidn` 0.2.1 Python package with its OIDN 1.4.3 library. It enables the separate-process denoiser in `denoise.py` for builds compiled without an integrated denoiser. The system Python interpreter needs NumPy. Leave the variable unset to render without this external dependency.

## Godot imports

The inspection project turns off both scene name suffix conventions so the importer preserves literal node names. Godot 4.8 can interpret `Mount_Vehicle` as a request for a physics body. If you imported the first release with the default options, disable **Use Name Suffixes** and **Use Node Type Suffixes** under **Nodes** in the Import dock for 0437, 0438, 1493 and 1495. Reimport those four GLBs. This also applies if you move a file with that marker to another project. Fresh imports in this project use the project defaults. Run both modes of `check.gd` to check every anchor and pivot against the catalog within 0.1 mm.

For [street props](../docs/STREET.md), start with `review/street.py`. The `I` material uses a single colour illustration drawn by `screenprint.py` and the outlines in `signwriting.py`. UV coordinates and the embedded image stay with the mesh in Blender and Godot. Place artwork on a plate or a custom surface. Coordinates on the artwork run from 0 to 100 on each axis, measured from the lower left. The `O` material is cut straw. `streetscape.py` stores boxes, bars, seat directions and lights in asset space with the parent part name. Edit their dimensions when changing a post, seat or lamp. Test with `street_check.py` in Blender and `inspection/check_street.gd` in Godot. The lamp colour test needs an actual Compatibility renderer.


For [wildlife](../docs/ANIMALS.md), begin with `review/animals.py`. The modules `flock.py`, `stable.py`, `thicket.py`, `plumage.py`, `savanna.py`, `tidepool.py` and `companions.py` contain the actual shapes and gestures. The common geometry in `pelt.py` uses Z-up metres and faces Blender −Y. The tag `a` carries the undercoat texture. For markings on the skin use `Print` with a UV callback, which shares the illustration between parts. Use `resthead` and `limb` for nested rigid pivots and `bounds_body` for contact proxies. Keep foot sockets on the ground at rest. The solver uses the actual bend of the limb as a reference. Include a stable bearing joint on the hull when adding a moving limb. The animal tests sample standalone gestures, representative assemblies and shared motion ranges. Check both `animal_check.py` and the Godot tests in the wildlife guide before changing these relationships.


For [residents and equipment](../docs/CHARACTERS.md), start with `review/people.py`. Each casting choice and costume is in `townsfolk.py`. The common body and face use `residents.py`, `portrait.py`, `apparel.py` and `gestures.py`. Wearable meshes live in `milliner.py`, `handprops.py` and `packs.py`. Preserve the local grip quaternion, the seat mark, the head's rest angles and the hierarchy when editing a character. Check the finger bore, head clearances and stride as well as static mounts. Run the four Blender checks and the Godot commands in the guide. Use the Godot dump for the actual seated transforms in `cab_check.py`.


For [traffic](../docs/TRAFFIC.md), start with `review/traffic.py` and `wheels11.py`. Check turning points, ground and water planes, hitch offsets and working equipment in `traffic_check.py` and `inspection/check_traffic.gd`. Keep traffic sockets separate from the workshop specifications for the player fleet.

For [machinery](../docs/HAZARDS.md), start with `review/hazards.py` and `common12.py`. Check the entry and exit anchors, the motion at both limits and the deck samples in `hazards_check.py` and `inspection/check_hazards.gd`. The installation test exercises the Godot solids as well as the rendered mechanisms.

For [landmarks](../docs/LANDMARKS.md), start with `review/landmarks.py` and `sights13.py`. Preserve the lane, arrival and receiving transforms when adjusting architecture. Use `landmark_check.py` and `inspection/check_landmarks.gd` to exercise drive-through clearances and check the handoff of the actual cargo.

For [keepsakes](../docs/KEEPSAKES.md), start with `review/keepsakes.py` and `craft14.py`. The floor, hook, wall and dashboard anchors have different contact planes. After changes, use `keepsake_check.py` for the attachments, then `inspection/check_keepsakes.gd` and `inspection/check_keepsake_views.gd` in Godot.

For [damage states](../docs/DAMAGE.md), start with `review/wreckage.py` and `fracture15.py`. Keep the original ID in `replaces` when changing a break. Pivots in the matching intact prop and damaged scene serve different purposes. Check the `debris` roles and ground contact with `wreckage_check.py` and `inspection/check_wreckage.gd`.

For [loading stations](../docs/STATIONS.md), start with `review/logistics.py` and `dock16.py`. Keep the vehicle marker, deck height, origins of moving parts and handoff path in agreement. Test clearance during movement with `logistics_check.py` and the actual transfer of a loaded truck with `inspection/check_logistics.gd`.
