# Cargo fit guide

Checked 19 player vehicles with a cargo deck against all 180 loads. The table lists 1,933 combinations that pass at full size in the closed, parked pose.

Use [fit.json](../game/inspection/data/fit.json) to drive an asset picker. It maps a vehicle ID to load IDs and pairs of values `[yaw_degrees, offset_z_metres]` relative to the deck. Rotate around Godot Y after centering the footprint. Both ID keys are decimal strings without leading zeros. Use [loadout.gd](../game/inspection/loadout.gd) to place the asset at its tested location. A raised dot after the ID means a 90° turn. An asterisk marks a small fore or aft shift.

The [check](../authoring/loadout.py) allows a 4 mm margin at each edge of the declared footprint. It checks an upright rectangular box around the load against the model’s triangles, looks for support in both halves and allows 4 mm for surface details. This is conservative. Curved shapes sometimes fit even when their boxes would clip. Overhangs, open doors and manually offset loads require separate checks. Test the actual loading path, weight, tie-downs and center of mass for each job.

## Decks

| ID | Vehicle | Usable width × length | Loads |
|---|---|---|---:|
| 0001 | [Bluebell Pickup](../game/art/01_vehicles/light_duty/0001_bluebell_pickup.glb) | 1.545 × 1.725 m | 116 |
| 0002 | [Three Wheel Post](../game/art/01_vehicles/light_duty/0002_three_wheel_post.glb) | 1.214 × 1.493 m | 68 |
| 0003 | [Kei Flatdeck](../game/art/01_vehicles/light_duty/0003_kei_flatdeck.glb) | 1.343 × 1.897 m | 99 |
| 0004 | [Orchard Stake Truck](../game/art/01_vehicles/light_duty/0004_orchard_stake_truck.glb) | 1.501 × 1.796 m | 120 |
| 0005 | [Parcel Van](../game/art/01_vehicles/light_duty/0005_parcel_van.glb) | 1.460 × 2.526 m | 67 |
| 0006 | [Long Flatbed](../game/art/01_vehicles/light_duty/0006_long_flatbed.glb) | 1.824 × 2.424 m | 145 |
| 0007 | [Bog Monster](../game/art/01_vehicles/light_duty/0007_bog_monster.glb) | 1.674 × 1.792 m | 123 |
| 0009 | [Expedition Six](../game/art/01_vehicles/heavy_duty/0009_expedition_six.glb) | 2.036 × 3.211 m | 78 |
| 0012 | [Logging Rig](../game/art/01_vehicles/heavy_duty/0012_logging_rig.glb) | 1.940 × 3.680 m | 151 |
| 0014 | [Frozen Freight](../game/art/01_vehicles/heavy_duty/0014_frozen_freight.glb) | 2.088 × 3.592 m | 140 |
| 0015 | [Pontoon Amphibian](../game/art/01_vehicles/specialist/0015_pontoon_amphibian.glb) | 1.552 × 2.002 m | 130 |
| 0016 | [Alpine Snowcat](../game/art/01_vehicles/specialist/0016_alpine_snowcat.glb) | 1.941 × 1.917 m | 130 |
| 0017 | [Dune Buggy](../game/art/01_vehicles/specialist/0017_dune_buggy.glb) | 1.060 × 0.881 m | 8 |
| 0018 | [Electric Courier](../game/art/01_vehicles/specialist/0018_electric_courier.glb) | 1.466 × 1.709 m | 27 |
| 0019 | [Steam Lorry](../game/art/01_vehicles/specialist/0019_steam_lorry.glb) | 1.611 × 1.244 m | 79 |
| 0021 | [Clubhouse Cart](../game/art/01_vehicles/specialist/0021_clubhouse_cart.glb) | 0.978 × 0.711 m | 1 |
| 0022 | [Lowboy Transporter](../game/art/01_vehicles/specialist/0022_lowboy_transporter.glb) | 2.361 × 5.829 m | 163 |
| 0023 | [Quarry Tipper](../game/art/01_vehicles/specialist/0023_quarry_tipper.glb) | 3.536 × 4.863 m | 170 |
| 0024 | [Vector Hover](../game/art/01_vehicles/specialist/0024_vector_hover.glb) | 1.472 × 1.868 m | 118 |

## Loads

All numbers on the right are vehicle IDs. Use the flatbed or a transport station for oversized jobs where appropriate.

| ID | Load | Compatible vehicles |
|---|---|---|
| 0210 | [Wedding Cake](../game/art/03_cargo/edible/0210_wedding_cake.glb) | 0001, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0211 | [Emmental Wheel](../game/art/03_cargo/edible/0211_emmental_wheel.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0022, 0023, 0024 |
| 0212 | [Watermelon Crate](../game/art/03_cargo/edible/0212_watermelon_crate.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0213 | [Ice Cream Sundae](../game/art/03_cargo/edible/0213_ice_cream_sundae.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0214 | [Wobble Jelly](../game/art/03_cargo/edible/0214_wobble_jelly.glb) | 0001, 0004, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023 |
| 0215 | [Popcorn Cart](../game/art/03_cargo/edible/0215_popcorn_cart.glb) | 0001, 0002·, 0003·, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0216 | [Pie Stack](../game/art/03_cargo/edible/0216_pie_stack.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0217 | [Giant Pear](../game/art/03_cargo/edible/0217_giant_pear.glb) | 0001, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0218 | [Market Carrots](../game/art/03_cargo/edible/0218_market_carrots.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0219 | [Birthday Cupcake](../game/art/03_cargo/edible/0219_birthday_cupcake.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0220 | [Bread Basket](../game/art/03_cargo/edible/0220_bread_basket.glb) | 0001, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0221 | [Giant Burger](../game/art/03_cargo/edible/0221_giant_burger.glb) | 0001, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023 |
| 0222 | [Syrup Pancakes](../game/art/03_cargo/edible/0222_syrup_pancakes.glb) | 0001, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0022, 0023, 0024 |
| 0223 | [Noodle Pot](../game/art/03_cargo/edible/0223_noodle_pot.glb) | 0001, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0224 | [Chocolate Fountain](../game/art/03_cargo/edible/0224_chocolate_fountain.glb) | 0001, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0225 | [Preserves Case](../game/art/03_cargo/edible/0225_preserves_case.glb) | 0001, 0002·, 0003·, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0226 | [Pizza Tower](../game/art/03_cargo/edible/0226_pizza_tower.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0227 | [Picnic Hamper](../game/art/03_cargo/edible/0227_picnic_hamper.glb) | 0001, 0002·, 0003·, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0228 | [Strawberry Tart](../game/art/03_cargo/edible/0228_strawberry_tart.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0022, 0023, 0024 |
| 0229 | [Cotton Candy](../game/art/03_cargo/edible/0229_cotton_candy.glb) | 0006·, 0012·∗, 0014, 0015·, 0022, 0023 |
| 0230 | [Grand Piano](../game/art/03_cargo/furniture/0230_grand_piano.glb) | 0014, 0022, 0023 |
| 0231 | [Oak Wardrobe](../game/art/03_cargo/furniture/0231_oak_wardrobe.glb) | 0001, 0002·, 0003·, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0232 | [Velvet Sofa](../game/art/03_cargo/furniture/0232_velvet_sofa.glb) | 0005·, 0006·, 0009·, 0012·∗, 0014·, 0022, 0023 |
| 0233 | [Rocking Chair](../game/art/03_cargo/furniture/0233_rocking_chair.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012·, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0234 | [Drawers Longcase](../game/art/03_cargo/furniture/0234_drawers_longcase.glb) | 0003·, 0004·, 0005·, 0006, 0007·, 0009, 0012, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0235 | [Grandfather Clock](../game/art/03_cargo/furniture/0235_grandfather_clock.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0015, 0016, 0017, 0019, 0022, 0023, 0024 |
| 0236 | [Bunk Bed](../game/art/03_cargo/furniture/0236_bunk_bed.glb) | 0006·, 0012·∗, 0014·, 0022, 0023 |
| 0237 | [Reading Chair](../game/art/03_cargo/furniture/0237_reading_chair.glb) | 0001, 0002·, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0238 | [Billiards Table](../game/art/03_cargo/furniture/0238_billiards_table.glb) | 0009·, 0014·, 0022·, 0023 |
| 0239 | [Oak Bookcase](../game/art/03_cargo/furniture/0239_oak_bookcase.glb) | 0001, 0002·, 0003·, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0240 | [Cafe Table](../game/art/03_cargo/furniture/0240_cafe_table.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0241 | [Mattress Stack](../game/art/03_cargo/furniture/0241_mattress_stack.glb) | 0006, 0009, 0012∗, 0014, 0022, 0023 |
| 0242 | [Vanity Mirror](../game/art/03_cargo/furniture/0242_vanity_mirror.glb) | 0001, 0002·, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0243 | [Coat Tree](../game/art/03_cargo/furniture/0243_coat_tree.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0244 | [Upright Piano](../game/art/03_cargo/furniture/0244_upright_piano.glb) | 0001·, 0003·, 0004·, 0005·, 0006, 0007, 0009, 0012, 0014, 0015·, 0016, 0019, 0022, 0023, 0024· |
| 0245 | [Rolltop Desk](../game/art/03_cargo/furniture/0245_rolltop_desk.glb) | 0001·, 0003·, 0004·, 0005·, 0006, 0007, 0009, 0012∗, 0014, 0015·, 0016, 0019, 0022, 0023, 0024· |
| 0246 | [Crystal Chandelier](../game/art/03_cargo/fragile/0246_crystal_chandelier.glb) | 0006, 0007, 0009, 0012∗, 0014, 0016, 0022, 0023 |
| 0247 | [Cut Glass Vase](../game/art/03_cargo/fragile/0247_cut_glass_vase.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0017, 0019, 0022, 0023, 0024 |
| 0248 | [Porcelain Stack](../game/art/03_cargo/fragile/0248_porcelain_stack.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0017·, 0018, 0019, 0022, 0023, 0024 |
| 0249 | [Gilded Mirror](../game/art/03_cargo/fragile/0249_gilded_mirror.glb) | 0001, 0002·, 0003, 0004, 0006, 0007, 0012, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0250 | [Stained Glass](../game/art/03_cargo/fragile/0250_stained_glass.glb) | 0001, 0002·, 0003·, 0004, 0006, 0007, 0012, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0251 | [Lamp Shade](../game/art/03_cargo/fragile/0251_lamp_shade.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0252 | [Tea Service](../game/art/03_cargo/fragile/0252_tea_service.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0253 | [Gallery Bust](../game/art/03_cargo/fragile/0253_gallery_bust.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0254 | [Crystal Ball](../game/art/03_cargo/fragile/0254_crystal_ball.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0255 | [Ceramic Amphora](../game/art/03_cargo/fragile/0255_ceramic_amphora.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0256 | [Lightbulb Box](../game/art/03_cargo/fragile/0256_lightbulb_box.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0257 | [Glass Sheets](../game/art/03_cargo/fragile/0257_glass_sheets.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012∗, 0015, 0016, 0019·, 0022, 0023, 0024 |
| 0258 | [Snow Globe](../game/art/03_cargo/fragile/0258_snow_globe.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0259 | [Stoneware Set](../game/art/03_cargo/fragile/0259_stoneware_set.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0260 | [Neon Arrow](../game/art/03_cargo/fragile/0260_neon_arrow.glb) | 0001·, 0003·, 0004·, 0005·, 0006, 0007, 0009, 0012, 0014, 0015·, 0016, 0018·, 0022, 0023, 0024· |
| 0261 | [Hay Round](../game/art/03_cargo/farm/0261_hay_round.glb) | 0001, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0262 | [Straw Bales](../game/art/03_cargo/farm/0262_straw_bales.glb) | 0001, 0002·, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0263 | [Milk Churns](../game/art/03_cargo/farm/0263_milk_churns.glb) | 0001, 0003·, 0004·, 0005·, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018·, 0019, 0022, 0023, 0024· |
| 0264 | [Egg Trays](../game/art/03_cargo/farm/0264_egg_trays.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0265 | [Honey Hive](../game/art/03_cargo/farm/0265_honey_hive.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0266 | [Prize Pumpkin](../game/art/03_cargo/farm/0266_prize_pumpkin.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0267 | [Apple Bushels](../game/art/03_cargo/farm/0267_apple_bushels.glb) | 0001·, 0004·, 0006, 0007, 0009, 0012∗, 0014, 0015·, 0016, 0022, 0023 |
| 0268 | [Seed Sacks](../game/art/03_cargo/farm/0268_seed_sacks.glb) | 0001, 0002·, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0269 | [Cheese Press](../game/art/03_cargo/farm/0269_cheese_press.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0270 | [Fence Posts](../game/art/03_cargo/farm/0270_fence_posts.glb) | 0009, 0014, 0022, 0023 |
| 0271 | [Chicken Coop](../game/art/03_cargo/farm/0271_chicken_coop.glb) | 0014, 0022, 0023 |
| 0272 | [Wool Bundles](../game/art/03_cargo/farm/0272_wool_bundles.glb) | 0001, 0002·, 0003·, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0273 | [Brick Pallet](../game/art/03_cargo/construction/0273_brick_pallet.glb) | 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0274 | [Sewer Pipe](../game/art/03_cargo/construction/0274_sewer_pipe.glb) | 0006, 0012∗, 0014, 0022, 0023 |
| 0275 | [Scaffold Set](../game/art/03_cargo/construction/0275_scaffold_set.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012·, 0014, 0015, 0016, 0019·, 0022, 0023, 0024 |
| 0276 | [Sandbag Stack](../game/art/03_cargo/construction/0276_sandbag_stack.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0277 | [Timber Bundle](../game/art/03_cargo/construction/0277_timber_bundle.glb) | 0009, 0012∗, 0014, 0022, 0023 |
| 0278 | [Girder Pack](../game/art/03_cargo/construction/0278_girder_pack.glb) | 0009, 0012∗, 0014, 0022, 0023 |
| 0279 | [Ready Mix](../game/art/03_cargo/construction/0279_ready_mix.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0022, 0023, 0024 |
| 0280 | [Wheelbarrows](../game/art/03_cargo/construction/0280_wheelbarrows.glb) | 0005, 0006, 0009, 0012∗, 0014, 0022, 0023 |
| 0281 | [Road Roll](../game/art/03_cargo/construction/0281_road_roll.glb) | 0006, 0009, 0012∗, 0014, 0016, 0022, 0023 |
| 0282 | [Tile Pallet](../game/art/03_cargo/construction/0282_tile_pallet.glb) | 0001, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023 |
| 0283 | [Insulation Rolls](../game/art/03_cargo/construction/0283_insulation_rolls.glb) | 0001·, 0004·, 0006, 0007, 0012∗, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0284 | [Steel Rebar](../game/art/03_cargo/construction/0284_steel_rebar.glb) | 0009, 0012∗, 0014, 0022, 0023 |
| 0285 | [Concrete Barriers](../game/art/03_cargo/construction/0285_concrete_barriers.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0286 | [Lumber Sheet](../game/art/03_cargo/construction/0286_lumber_sheet.glb) | 0005, 0006, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0287 | [Cable Reel](../game/art/03_cargo/construction/0287_cable_reel.glb) | 0006, 0012∗, 0014, 0015, 0016, 0022, 0023 |
| 0288 | [Field Generator](../game/art/03_cargo/industrial/0288_field_generator.glb) | 0001, 0002·, 0003·, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0289 | [Compressor](../game/art/03_cargo/industrial/0289_compressor.glb) | 0001·, 0003·, 0004·, 0005·, 0006, 0007, 0009, 0012, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0290 | [Lathe Machine](../game/art/03_cargo/industrial/0290_lathe_machine.glb) | 0005·, 0006·, 0009·, 0014·, 0022, 0023 |
| 0291 | [Upright Drill](../game/art/03_cargo/industrial/0291_upright_drill.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0017, 0019, 0022, 0023, 0024 |
| 0292 | [Cement Mixer](../game/art/03_cargo/industrial/0292_cement_mixer.glb) | 0001, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023 |
| 0293 | [Valve Block](../game/art/03_cargo/industrial/0293_valve_block.glb) | 0001, 0002·, 0003·, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0294 | [Furnace](../game/art/03_cargo/industrial/0294_furnace.glb) | 0001, 0003·, 0004, 0006, 0007, 0012∗, 0015, 0016, 0022, 0023, 0024 |
| 0295 | [Boiler Chest](../game/art/03_cargo/industrial/0295_boiler_chest.glb) | 0001·, 0004·, 0006, 0007·, 0012∗, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0296 | [Transformer](../game/art/03_cargo/industrial/0296_transformer.glb) | 0001·, 0003·, 0004·, 0006, 0007, 0012∗, 0014, 0015·, 0016, 0019, 0022, 0023, 0024· |
| 0297 | [Turbine Rotor](../game/art/03_cargo/industrial/0297_turbine_rotor.glb) | 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0298 | [Pump Skid](../game/art/03_cargo/industrial/0298_pump_skid.glb) | 0006·, 0012·∗, 0014, 0022, 0023 |
| 0299 | [Forklift Motor](../game/art/03_cargo/industrial/0299_forklift_motor.glb) | 0001, 0003·, 0004·, 0005·, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024· |
| 0300 | [Rotary Saw](../game/art/03_cargo/industrial/0300_rotary_saw.glb) | 0001, 0003·, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024· |
| 0301 | [Press Station](../game/art/03_cargo/industrial/0301_press_station.glb) | 0001, 0002·, 0003·, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0302 | [Industrial Fan](../game/art/03_cargo/industrial/0302_industrial_fan.glb) | 0001·, 0003·, 0004·, 0006, 0007, 0012, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0303 | [Goldfish Aquarium](../game/art/03_cargo/liquids/0303_goldfish_aquarium.glb) | 0001, 0002·, 0003·, 0004, 0005·, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024· |
| 0304 | [Open Cistern](../game/art/03_cargo/liquids/0304_open_cistern.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0305 | [Lemonade Jug](../game/art/03_cargo/liquids/0305_lemonade_jug.glb) | 0001, 0002·, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0306 | [Water Tote](../game/art/03_cargo/liquids/0306_water_tote.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0307 | [Wine Cask](../game/art/03_cargo/liquids/0307_wine_cask.glb) | 0003, 0005, 0006, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0308 | [Hot Soup Cauldron](../game/art/03_cargo/liquids/0308_hot_soup_cauldron.glb) | 0001·, 0004·, 0006, 0007, 0012∗, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0309 | [Paint Buckets](../game/art/03_cargo/liquids/0309_paint_buckets.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0310 | [Fishbowl](../game/art/03_cargo/liquids/0310_fishbowl.glb) | 0001, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0311 | [Lava Lamp](../game/art/03_cargo/liquids/0311_lava_lamp.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0017, 0019, 0022, 0023, 0024 |
| 0312 | [Bath Tub](../game/art/03_cargo/liquids/0312_bath_tub.glb) | 0005·, 0006·, 0009·, 0012·∗, 0014·, 0022, 0023 |
| 0313 | [Festival Rockets](../game/art/03_cargo/hazardous/0313_festival_rockets.glb) | 0001, 0002·, 0003·, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0314 | [Giant Magnet](../game/art/03_cargo/hazardous/0314_giant_magnet.glb) | 0001, 0003·, 0004·, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024· |
| 0315 | [Pressure Bottles](../game/art/03_cargo/hazardous/0315_pressure_bottles.glb) | 0001, 0002·, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0316 | [Glowing Drum](../game/art/03_cargo/hazardous/0316_glowing_drum.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012·, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0317 | [Battery Rack](../game/art/03_cargo/hazardous/0317_battery_rack.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0318 | [Buzz Saw Case](../game/art/03_cargo/hazardous/0318_buzz_saw_case.glb) | 0001, 0002·, 0003·, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0319 | [Hot Coals](../game/art/03_cargo/hazardous/0319_hot_coals.glb) | 0001·, 0004·, 0005·, 0006, 0007, 0009, 0012∗, 0014, 0015·, 0016, 0018·, 0022, 0023, 0024· |
| 0320 | [Fireworks Wheel](../game/art/03_cargo/hazardous/0320_fireworks_wheel.glb) | 0001, 0002·, 0003·, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0321 | [Laboratory Flasks](../game/art/03_cargo/hazardous/0321_laboratory_flasks.glb) | 0001, 0002·, 0003·, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0322 | [Unstable Core](../game/art/03_cargo/hazardous/0322_unstable_core.glb) | 0001, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0323 | [Steam Geyser](../game/art/03_cargo/hazardous/0323_steam_geyser.glb) | 0001, 0003·, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0324 | [Cactus Cluster](../game/art/03_cargo/hazardous/0324_cactus_cluster.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0325 | [Fishing Boat](../game/art/03_cargo/oversized/0325_fishing_boat.glb) | 0022 |
| 0326 | [Garden Shed](../game/art/03_cargo/oversized/0326_garden_shed.glb) | 0023 |
| 0327 | [Marble Column](../game/art/03_cargo/oversized/0327_marble_column.glb) | 0001, 0004, 0006, 0007, 0012∗, 0015, 0016, 0022, 0023, 0024 |
| 0328 | [Park Fountain](../game/art/03_cargo/oversized/0328_park_fountain.glb) | 0023 |
| 0329 | [Windmill Sails](../game/art/03_cargo/oversized/0329_windmill_sails.glb) | Check manually |
| 0330 | [Lighthouse Cap](../game/art/03_cargo/oversized/0330_lighthouse_cap.glb) | 0022, 0023 |
| 0331 | [Whale Sculpture](../game/art/03_cargo/oversized/0331_whale_sculpture.glb) | 0023 |
| 0332 | [Water Tower](../game/art/03_cargo/oversized/0332_water_tower.glb) | 0023 |
| 0333 | [Observatory Dome](../game/art/03_cargo/oversized/0333_observatory_dome.glb) | 0023 |
| 0334 | [Dinosaur Skull](../game/art/03_cargo/oversized/0334_dinosaur_skull.glb) | 0012, 0022, 0023 |
| 0335 | [Fairground Horse](../game/art/03_cargo/oversized/0335_fairground_horse.glb) | 0012∗, 0022, 0023 |
| 0336 | [Rail Car](../game/art/03_cargo/oversized/0336_rail_car.glb) | 0022 |
| 0337 | [Ice Statue](../game/art/03_cargo/oversized/0337_ice_statue.glb) | 0012∗, 0022, 0023 |
| 0338 | [Radio Dish](../game/art/03_cargo/oversized/0338_radio_dish.glb) | 0023 |
| 0339 | [Stone Lion](../game/art/03_cargo/oversized/0339_stone_lion.glb) | 0006, 0012∗, 0022, 0023 |
| 0340 | [Bullion Stack](../game/art/03_cargo/valuables/0340_bullion_stack.glb) | 0001, 0002·, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0341 | [Royal Harp](../game/art/03_cargo/valuables/0341_royal_harp.glb) | 0001, 0002·, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0342 | [Gallery Canvas](../game/art/03_cargo/valuables/0342_gallery_canvas.glb) | 0006·, 0012·∗, 0014·, 0022, 0023 |
| 0343 | [Treasure Chest](../game/art/03_cargo/valuables/0343_treasure_chest.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0344 | [Pearl Necklace](../game/art/03_cargo/valuables/0344_pearl_necklace.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0345 | [Sapphire Ring](../game/art/03_cargo/valuables/0345_sapphire_ring.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0017, 0018, 0019, 0022, 0023, 0024 |
| 0346 | [Vintage Cello](../game/art/03_cargo/valuables/0346_vintage_cello.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0017, 0019, 0021∗, 0022, 0023, 0024 |
| 0347 | [Ceremonial Gong](../game/art/03_cargo/valuables/0347_ceremonial_gong.glb) | 0006·, 0012, 0014, 0015·, 0016, 0022, 0023 |
| 0348 | [Glass Slipper](../game/art/03_cargo/valuables/0348_glass_slipper.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012·, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0349 | [Silk Bolts](../game/art/03_cargo/valuables/0349_silk_bolts.glb) | 0001·, 0003·, 0004·, 0005·, 0006, 0007, 0009, 0012∗, 0014, 0015·, 0016, 0018·, 0019, 0022, 0023, 0024· |
| 0350 | [Telescope](../game/art/03_cargo/science/0350_telescope.glb) | 0006, 0012∗, 0022, 0023 |
| 0351 | [Research Rover](../game/art/03_cargo/science/0351_research_rover.glb) | 0012·∗, 0014·, 0022, 0023 |
| 0352 | [Robot Helper](../game/art/03_cargo/science/0352_robot_helper.glb) | 0001, 0002·, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0353 | [Lab Centrifuge](../game/art/03_cargo/science/0353_lab_centrifuge.glb) | 0001, 0002, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0019, 0022, 0023, 0024 |
| 0354 | [Microscope](../game/art/03_cargo/science/0354_microscope.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012·, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0355 | [Cryo Pod](../game/art/03_cargo/science/0355_cryo_pod.glb) | 0001·, 0003·, 0004·, 0006, 0007, 0012∗, 0015·, 0016, 0022, 0023, 0024· |
| 0356 | [Weather Balloon](../game/art/03_cargo/science/0356_weather_balloon.glb) | 0022, 0023 |
| 0357 | [Gravity Coil](../game/art/03_cargo/science/0357_gravity_coil.glb) | 0001, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023 |
| 0358 | [Seismic Array](../game/art/03_cargo/science/0358_seismic_array.glb) | 0001, 0002·, 0003, 0004, 0005, 0006, 0007, 0009, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0359 | [Vacuum Chamber](../game/art/03_cargo/science/0359_vacuum_chamber.glb) | 0001, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023 |
| 0360 | [Haunted Wardrobe](../game/art/03_cargo/strange/0360_haunted_wardrobe.glb) | 0003·, 0006·, 0012∗, 0015·, 0016, 0022, 0023 |
| 0361 | [Alien Egg](../game/art/03_cargo/strange/0361_alien_egg.glb) | 0001, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0362 | [Ghost Lantern](../game/art/03_cargo/strange/0362_ghost_lantern.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0017, 0019, 0022, 0023, 0024 |
| 0363 | [Spellbook](../game/art/03_cargo/strange/0363_spellbook.glb) | 0004·, 0005·, 0006, 0007·, 0009, 0012∗, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0364 | [Floating Crystal](../game/art/03_cargo/strange/0364_floating_crystal.glb) | 0001, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0365 | [Mimic Chest](../game/art/03_cargo/strange/0365_mimic_chest.glb) | 0001, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0366 | [Bottled Storm](../game/art/03_cargo/strange/0366_bottled_storm.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0367 | [Cursed Mirror](../game/art/03_cargo/strange/0367_cursed_mirror.glb) | 0001, 0002·, 0003, 0004, 0006, 0007, 0012, 0014, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0368 | [Levitating Cauldron](../game/art/03_cargo/strange/0368_levitating_cauldron.glb) | 0001·, 0003·, 0004·, 0006, 0007, 0012∗, 0014, 0015·, 0016, 0019, 0022, 0023, 0024· |
| 0369 | [Time Machine](../game/art/03_cargo/strange/0369_time_machine.glb) | 0003·, 0006·, 0012∗, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0370 | [Rubber Duck](../game/art/03_cargo/oddities/0370_rubber_duck.glb) | 0022, 0023 |
| 0371 | [Toilet Throne](../game/art/03_cargo/oddities/0371_toilet_throne.glb) | 0006, 0012∗, 0015, 0022, 0023 |
| 0372 | [Chicken Balloon](../game/art/03_cargo/oddities/0372_chicken_balloon.glb) | 0023 |
| 0373 | [Giant Toaster](../game/art/03_cargo/oddities/0373_giant_toaster.glb) | 0003·, 0004·, 0006, 0007·, 0012∗, 0014, 0015·, 0016, 0022, 0023, 0024· |
| 0374 | [Runaway Bowling](../game/art/03_cargo/oddities/0374_runaway_bowling.glb) | 0001, 0003, 0004, 0005, 0006, 0007, 0009, 0012∗, 0014, 0015, 0016, 0018, 0022, 0023, 0024 |
| 0375 | [Giant Shoe](../game/art/03_cargo/oddities/0375_giant_shoe.glb) | 0005, 0006, 0009, 0014, 0022, 0023 |
| 0376 | [Mechanical Bull](../game/art/03_cargo/oddities/0376_mechanical_bull.glb) | 0006, 0012∗, 0014, 0022, 0023 |
| 0377 | [Trampoline](../game/art/03_cargo/oddities/0377_trampoline.glb) | 0023 |
| 0378 | [Chair Tower](../game/art/03_cargo/oddities/0378_chair_tower.glb) | 0001, 0002, 0003, 0004, 0006, 0007, 0012·, 0015, 0016, 0019, 0022, 0023, 0024 |
| 0379 | [Party Cannon](../game/art/03_cargo/oddities/0379_party_cannon.glb) | 0003, 0004, 0006, 0007, 0012∗, 0014, 0015, 0016, 0022, 0023, 0024 |
| 0380 | [Farmhouse Move](../game/art/03_cargo/milestones/0380_farmhouse_move.glb) | Check manually |
| 0381 | [Cathedral Bell](../game/art/03_cargo/milestones/0381_cathedral_bell.glb) | 0023 |
| 0382 | [Stranded Trawler](../game/art/03_cargo/milestones/0382_stranded_trawler.glb) | Check manually |
| 0383 | [Fossil Skeleton](../game/art/03_cargo/milestones/0383_fossil_skeleton.glb) | Check manually |
| 0384 | [Crashed Saucer](../game/art/03_cargo/milestones/0384_crashed_saucer.glb) | Check manually |
| 0385 | [Frozen Mammoth](../game/art/03_cargo/milestones/0385_frozen_mammoth.glb) | Check manually |
| 0386 | [Rocket Stage](../game/art/03_cargo/milestones/0386_rocket_stage.glb) | Check manually |
| 0387 | [Turbine Blade](../game/art/03_cargo/milestones/0387_turbine_blade.glb) | Check manually |
| 0388 | [Coaster Loop](../game/art/03_cargo/milestones/0388_coaster_loop.glb) | 0022·, 0023· |
| 0389 | [Concert Organ](../game/art/03_cargo/milestones/0389_concert_organ.glb) | 0012·, 0022·, 0023 |
