# Breakage and spills

The damaged scenes are separate models. Each one points to exactly one intact object. Read the integer `replaces` in [the catalog](../game/catalog/15_wreckage.json) to build a reverse lookup. The `damage` field describes the change.

Place the replacement root on the surface where the load landed. Its positive Z points forward in Godot. Match the yaw of the incoming object, then check the debris footprint. Offset the root to stay clear of walls or the truck. The table uses total width × depth in metres. Use `minimum` and `maximum` for the actual off-centre extent.

The scene represents a settled pose. For a dynamic break, drive the named pieces from the pivot transforms, or switch to the settled pose when your rigid bodies stop. Tiny chips share the surrounding mesh. The aquarium preserves all three `Goldfish_*` labels and the bowling set preserves all fourteen `Ball_*` labels. Parts with matching names can carry the same game ID across the swap.

## Sweets

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0210 wedding cake](../game/art/03_cargo/edible/0210_wedding_cake.glb) | [1390 cake landslide](../game/art/15_wreckage/sweets/1390_cake_landslide.glb) | Tier collapse | 2.70 × 2.02 |
| [0211 emmental wheel](../game/art/03_cargo/edible/0211_emmental_wheel.glb) | [1391 split emmental](../game/art/15_wreckage/sweets/1391_split_emmental.glb) | Rind split | 2.47 × 1.80 |
| [0212 watermelon crate](../game/art/03_cargo/edible/0212_watermelon_crate.glb) | [1392 burst melon crate](../game/art/15_wreckage/sweets/1392_burst_melon_crate.glb) | Broken crate | 2.42 × 2.07 |
| [0213 ice cream sundae](../game/art/03_cargo/edible/0213_ice_cream_sundae.glb) | [1393 sundae slide](../game/art/15_wreckage/sweets/1393_sundae_slide.glb) | Smashed sundae dish | 2.39 × 1.74 |
| [0214 wobble jelly](../game/art/03_cargo/edible/0214_wobble_jelly.glb) | [1394 splashed jelly](../game/art/15_wreckage/sweets/1394_splashed_jelly.glb) | Jelly slumped off the plate | 2.60 × 1.92 |
| [0215 popcorn cart](../game/art/03_cargo/edible/0215_popcorn_cart.glb) | [1395 popcorn collapse](../game/art/15_wreckage/sweets/1395_popcorn_collapse.glb) | Lost axle and canopy | 2.49 × 2.00 |
| [0216 pie stack](../game/art/03_cargo/edible/0216_pie_stack.glb) | [1396 jammed pies](../game/art/15_wreckage/sweets/1396_jammed_pies.glb) | Top two pies dropped | 2.64 × 2.02 |
| [0217 giant pear](../game/art/03_cargo/edible/0217_giant_pear.glb) | [1397 orchard pear halves](../game/art/15_wreckage/sweets/1397_orchard_pear_halves.glb) | Pear cleaved down core | 2.86 × 2.89 |
| [0218 market carrots](../game/art/03_cargo/edible/0218_market_carrots.glb) | [1398 carrot scatter](../game/art/15_wreckage/sweets/1398_carrot_scatter.glb) | Sheaf untied | 2.01 × 2.37 |
| [0219 birthday cupcake](../game/art/03_cargo/edible/0219_birthday_cupcake.glb) | [1399 candle out](../game/art/15_wreckage/sweets/1399_candle_out.glb) | Icing and candle knocked loose | 2.19 × 1.46 |

## Picnic

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0220 bread basket](../game/art/03_cargo/edible/0220_bread_basket.glb) | [1400 basket roll](../game/art/15_wreckage/picnic/1400_basket_roll.glb) | Bread tumbled out | 2.53 × 1.81 |
| [0221 giant burger](../game/art/03_cargo/edible/0221_giant_burger.glb) | [1401 deconstructed burger](../game/art/15_wreckage/picnic/1401_deconstructed_burger.glb) | Stack fell apart | 2.68 × 2.11 |
| [0222 syrup pancakes](../game/art/03_cargo/edible/0222_syrup_pancakes.glb) | [1402 maple slide](../game/art/15_wreckage/picnic/1402_maple_slide.glb) | Syrup spill | 2.90 × 1.95 |
| [0223 noodle pot](../game/art/03_cargo/edible/0223_noodle_pot.glb) | [1403 noodles to go](../game/art/15_wreckage/picnic/1403_noodles_to_go.glb) | Cup overturned | 2.04 × 1.77 |
| [0224 chocolate fountain](../game/art/03_cargo/edible/0224_chocolate_fountain.glb) | [1404 wonky fondue](../game/art/15_wreckage/picnic/1404_wonky_fondue.glb) | Bent fountain | 2.81 × 2.11 |
| [0225 preserves case](../game/art/03_cargo/edible/0225_preserves_case.glb) | [1405 pavement preserves](../game/art/15_wreckage/picnic/1405_pavement_preserves.glb) | Broken jam crate | 2.76 × 1.84 |
| [0226 pizza tower](../game/art/03_cargo/edible/0226_pizza_tower.glb) | [1406 pizza avalanche](../game/art/15_wreckage/picnic/1406_pizza_avalanche.glb) | Pile scattered | 3.25 × 2.03 |
| [0228 strawberry tart](../game/art/03_cargo/edible/0228_strawberry_tart.glb) | [1407 tart wedges](../game/art/15_wreckage/picnic/1407_tart_wedges.glb) | Tart cracked into wedges | 2.47 × 1.75 |

## Furniture

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0230 grand piano](../game/art/03_cargo/furniture/0230_grand_piano.glb) | [1408 concert crash](../game/art/15_wreckage/furniture/1408_concert_crash.glb) | Front leg sheared | 2.29 × 2.68 |
| [0231 oak wardrobe](../game/art/03_cargo/furniture/0231_oak_wardrobe.glb) | [1409 loose wardrobe doors](../game/art/15_wreckage/furniture/1409_loose_wardrobe_doors.glb) | Right door pulled from hinge | 2.44 × 1.86 |
| [0232 velvet sofa](../game/art/03_cargo/furniture/0232_velvet_sofa.glb) | [1410 ripped sofa](../game/art/15_wreckage/furniture/1410_ripped_sofa.glb) | Sagging frame and torn fabric | 2.33 × 1.78 |
| [0233 rocking chair](../game/art/03_cargo/furniture/0233_rocking_chair.glb) | [1411 rocker collapse](../game/art/15_wreckage/furniture/1411_rocker_collapse.glb) | Snapped rocker rail | 1.55 × 1.48 |
| [0234 drawers longcase](../game/art/03_cargo/furniture/0234_drawers_longcase.glb) | [1412 runaway drawers](../game/art/15_wreckage/furniture/1412_runaway_drawers.glb) | Jammed and ejected drawers | 2.21 × 2.32 |
| [0235 grandfather clock](../game/art/03_cargo/furniture/0235_grandfather_clock.glb) | [1413 clockwork spill](../game/art/15_wreckage/furniture/1413_clockwork_spill.glb) | Pendulum housing lost | 2.86 × 1.80 |
| [0236 bunk bed](../game/art/03_cargo/furniture/0236_bunk_bed.glb) | [1414 collapsed bunk](../game/art/15_wreckage/furniture/1414_collapsed_bunk.glb) | Upper berth collapsed | 2.52 × 2.16 |
| [0238 billiards table](../game/art/03_cargo/furniture/0238_billiards_table.glb) | [1415 broken break](../game/art/15_wreckage/furniture/1415_broken_break.glb) | Corner rail split | 3.19 × 1.78 |
| [0239 oak bookcase](../game/art/03_cargo/furniture/0239_oak_bookcase.glb) | [1416 library tumble](../game/art/15_wreckage/furniture/1416_library_tumble.glb) | Shelf failure | 2.01 × 2.05 |
| [0240 cafe table](../game/art/03_cargo/furniture/0240_cafe_table.glb) | [1417 table top crack](../game/art/15_wreckage/furniture/1417_table_top_crack.glb) | Cracked bistro top | 1.74 × 1.52 |
| [0242 vanity mirror](../game/art/03_cargo/furniture/0242_vanity_mirror.glb) | [1418 vanity fracture](../game/art/15_wreckage/furniture/1418_vanity_fracture.glb) | Mirror shattered | 1.79 × 1.63 |
| [0244 upright piano](../game/art/03_cargo/furniture/0244_upright_piano.glb) | [1419 piano key spill](../game/art/15_wreckage/furniture/1419_piano_key_spill.glb) | Keys and soundboard ejected | 2.00 × 1.56 |

## Glassware

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0246 crystal chandelier](../game/art/03_cargo/fragile/0246_crystal_chandelier.glb) | [1420 tangled crystal](../game/art/15_wreckage/glassware/1420_tangled_crystal.glb) | Bent chandelier arms | 2.23 × 2.09 |
| [0247 cut glass vase](../game/art/03_cargo/fragile/0247_cut_glass_vase.glb) | [1421 decanter neck](../game/art/15_wreckage/glassware/1421_decanter_neck.glb) | Snapped diamond-cut neck | 2.00 × 1.50 |
| [0248 porcelain stack](../game/art/03_cargo/fragile/0248_porcelain_stack.glb) | [1422 porcelain fan](../game/art/15_wreckage/glassware/1422_porcelain_fan.glb) | Shattered stack | 2.31 × 1.93 |
| [0249 gilded mirror](../game/art/03_cargo/fragile/0249_gilded_mirror.glb) | [1423 cracked looking glass](../game/art/15_wreckage/glassware/1423_cracked_looking_glass.glb) | Frame and silvering failed | 2.95 × 1.70 |
| [0250 stained glass](../game/art/03_cargo/fragile/0250_stained_glass.glb) | [1424 petal panes](../game/art/15_wreckage/glassware/1424_petal_panes.glb) | Broken leaded panels | 2.06 × 1.47 |
| [0251 lamp shade](../game/art/03_cargo/fragile/0251_lamp_shade.glb) | [1425 crushed pleats](../game/art/15_wreckage/glassware/1425_crushed_pleats.glb) | Shade crushed | 1.83 × 1.07 |
| [0252 tea service](../game/art/03_cargo/fragile/0252_tea_service.glb) | [1426 afternoon tea](../game/art/15_wreckage/glassware/1426_afternoon_tea.glb) | Tray upset | 1.72 × 1.39 |
| [0253 gallery bust](../game/art/03_cargo/fragile/0253_gallery_bust.glb) | [1427 marble chips](../game/art/15_wreckage/glassware/1427_marble_chips.glb) | Display sculpture split | 2.15 × 1.66 |
| [0255 ceramic amphora](../game/art/03_cargo/fragile/0255_ceramic_amphora.glb) | [1428 fallen amphora](../game/art/15_wreckage/glassware/1428_fallen_amphora.glb) | Broken redware handles | 2.13 × 1.54 |
| [0256 lightbulb box](../game/art/03_cargo/fragile/0256_lightbulb_box.glb) | [1429 filament box](../game/art/15_wreckage/glassware/1429_filament_box.glb) | Crunched load of bulbs | 1.80 × 1.52 |
| [0258 snow globe](../game/art/03_cargo/fragile/0258_snow_globe.glb) | [1430 snowglobe thaw](../game/art/15_wreckage/glassware/1430_snowglobe_thaw.glb) | Leaking dome | 2.02 × 1.62 |
| [0303 goldfish aquarium](../game/art/03_cargo/liquids/0303_goldfish_aquarium.glb) | [1431 aquarium leak](../game/art/15_wreckage/glassware/1431_aquarium_leak.glb) | Tank front chipped; water retained below break | 2.54 × 1.81 |

## Farm

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0261 hay round](../game/art/03_cargo/farm/0261_hay_round.glb) | [1432 hay unbound](../game/art/15_wreckage/farm/1432_hay_unbound.glb) | Cut hay string | 1.88 × 2.71 |
| [0263 milk churns](../game/art/03_cargo/farm/0263_milk_churns.glb) | [1433 milk trail](../game/art/15_wreckage/farm/1433_milk_trail.glb) | Milk spilled from churn | 2.63 × 1.93 |
| [0264 egg trays](../game/art/03_cargo/farm/0264_egg_trays.glb) | [1434 omelette cartons](../game/art/15_wreckage/farm/1434_omelette_cartons.glb) | Carton crushed | 2.05 × 1.52 |
| [0265 honey hive](../game/art/03_cargo/farm/0265_honey_hive.glb) | [1435 honeycomb slide](../game/art/15_wreckage/farm/1435_honeycomb_slide.glb) | Hive roof fell off | 2.70 × 1.72 |
| [0266 prize pumpkin](../game/art/03_cargo/farm/0266_prize_pumpkin.glb) | [1436 burst prize gourd](../game/art/15_wreckage/farm/1436_burst_prize_gourd.glb) | Blue ribbon pumpkin split | 2.23 × 2.05 |
| [0267 apple bushels](../game/art/03_cargo/farm/0267_apple_bushels.glb) | [1437 orchard runaways](../game/art/15_wreckage/farm/1437_orchard_runaways.glb) | Apple bushels toppled | 1.90 × 1.78 |
| [0268 seed sacks](../game/art/03_cargo/farm/0268_seed_sacks.glb) | [1438 torn seed sacks](../game/art/15_wreckage/farm/1438_torn_seed_sacks.glb) | Split seam and grain spill | 2.05 × 1.88 |

## Freight

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0273 brick pallet](../game/art/03_cargo/construction/0273_brick_pallet.glb) | [1439 brick fall](../game/art/15_wreckage/freight/1439_brick_fall.glb) | Band gave way | 2.83 × 2.55 |
| [0274 sewer pipe](../game/art/03_cargo/construction/0274_sewer_pipe.glb) | [1440 coupler split](../game/art/15_wreckage/freight/1440_coupler_split.glb) | Coupler broken through | 2.59 × 3.56 |
| [0277 timber bundle](../game/art/03_cargo/construction/0277_timber_bundle.glb) | [1441 logs loose](../game/art/15_wreckage/freight/1441_logs_loose.glb) | Log bale unstrapped | 3.49 × 4.04 |
| [0287 cable reel](../game/art/03_cargo/construction/0287_cable_reel.glb) | [1442 cable snarl](../game/art/15_wreckage/freight/1442_cable_snarl.glb) | Reel flange broken | 2.77 × 2.13 |
| [0309 paint buckets](../game/art/03_cargo/liquids/0309_paint_buckets.glb) | [1443 paint accident](../game/art/15_wreckage/freight/1443_paint_accident.glb) | Paint tins fell open | 2.84 × 1.93 |

## Salvage

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0025 road radial](../game/art/02_parts/wheels/0025_road_radial.glb) | [1444 punctured radial](../game/art/15_wreckage/salvage/1444_punctured_radial.glb) | Flat on one sidewall | 0.70 × 0.72 |
| [0035 antique cart](../game/art/02_parts/wheels/0035_antique_cart.glb) | [1445 snapped spokes](../game/art/15_wreckage/salvage/1445_snapped_spokes.glb) | Rim cracked and spindles missing | 1.70 × 1.22 |
| [0045 coilover standard](../game/art/02_parts/suspension/0045_coilover_standard.glb) | [1446 damper failure](../game/art/15_wreckage/salvage/1446_damper_failure.glb) | Split shock and bowed spring | 0.87 × 0.48 |
| [0049 leaf pack](../game/art/02_parts/suspension/0049_leaf_pack.glb) | [1447 loose leaf pack](../game/art/15_wreckage/salvage/1447_loose_leaf_pack.glb) | Spring clamp off | 1.40 × 0.77 |
| [0060 v8 blower](../game/art/02_parts/power/0060_v8_blower.glb) | [1448 oil leak](../game/art/15_wreckage/salvage/1448_oil_leak.glb) | Oil pan breached | 2.16 × 1.27 |
| [0067 pine deck](../game/art/02_parts/beds/0067_pine_deck.glb) | [1449 splintered flatbed](../game/art/15_wreckage/salvage/1449_splintered_flatbed.glb) | Three broken boards | 2.05 × 2.16 |
| [0082 garden cart](../game/art/02_parts/trailers/0082_garden_cart.glb) | [1450 cart axle break](../game/art/15_wreckage/salvage/1450_cart_axle_break.glb) | Right axle lost | 2.35 × 2.66 |
| [0108 electric winch](../game/art/02_parts/rigging/0108_electric_winch.glb) | [1451 winch overrun](../game/art/15_wreckage/salvage/1451_winch_overrun.glb) | Wire rope birdnest | 1.78 × 1.16 |
| [0162 vintage bumper](../game/art/02_parts/armor/0162_vintage_bumper.glb) | [1452 folded bumper](../game/art/15_wreckage/salvage/1452_folded_bumper.glb) | Bent corner impact | 1.87 × 0.87 |
| [0166 radiator mesh](../game/art/02_parts/armor/0166_radiator_mesh.glb) | [1453 buckled radiator](../game/art/15_wreckage/salvage/1453_buckled_radiator.glb) | Grille pushed in | 1.96 × 0.81 |
| [0173 light bar](../game/art/02_parts/electrical/0173_light_bar.glb) | [1454 light bar out](../game/art/15_wreckage/salvage/1454_light_bar_out.glb) | Shattered lens bar | 1.54 × 0.48 |
| [0193 pusher prop](../game/art/02_parts/experimental/0193_pusher_prop.glb) | [1455 prop strike](../game/art/15_wreckage/salvage/1455_prop_strike.glb) | Damaged propeller | 1.75 × 1.90 |

## Roadside

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0860 stop](../game/art/08_street/signs/0860_stop.glb) | [1456 stop sign kink](../game/art/15_wreckage/roadside/1456_stop_sign_kink.glb) | Post bent | 2.81 × 0.89 |
| [0880 village lantern](../game/art/08_street/lights/0880_village_lantern.glb) | [1457 lantern snap](../game/art/15_wreckage/roadside/1457_lantern_snap.glb) | Lantern snapped at collar | 4.04 × 1.88 |
| [0890 telephone pole](../game/art/08_street/utilities/0890_telephone_pole.glb) | [1458 telephone pole down](../game/art/15_wreckage/roadside/1458_telephone_pole_down.glb) | Pole broken at foot | 7.95 × 5.23 |
| [0894 hydrant](../game/art/08_street/utilities/0894_hydrant.glb) | [1459 hydrant jet](../game/art/15_wreckage/roadside/1459_hydrant_jet.glb) | Cap knocked off | 3.66 × 1.86 |
| [0900 park bench](../game/art/08_street/town/0900_park_bench.glb) | [1460 bench splinters](../game/art/15_wreckage/roadside/1460_bench_splinters.glb) | Slats snapped | 2.52 × 1.31 |
| [0902 bus shelter](../game/art/08_street/town/0902_bus_shelter.glb) | [1461 shelter shock](../game/art/15_wreckage/roadside/1461_shelter_shock.glb) | Right pillars pushed inward | 5.79 × 2.79 |
| [0912 rural mailbox](../game/art/08_street/mail/0912_rural_mailbox.glb) | [1462 mailbox scatter](../game/art/15_wreckage/roadside/1462_mailbox_scatter.glb) | Post broken and letters dropped | 1.76 × 1.78 |
| [0917 wheelie bin](../game/art/08_street/mail/0917_wheelie_bin.glb) | [1463 bin upset](../game/art/15_wreckage/roadside/1463_bin_upset.glb) | Bin toppled | 2.18 × 2.32 |
| [0932 vegetable stand](../game/art/08_street/market/0932_vegetable_stand.glb) | [1464 stall collapse](../game/art/15_wreckage/roadside/1464_stall_collapse.glb) | Front counter crushed | 3.86 × 3.30 |
| [0946 split rail fence](../game/art/08_street/farm/0946_split_rail_fence.glb) | [1465 broken fence rail](../game/art/15_wreckage/roadside/1465_broken_fence_rail.glb) | Both rails split | 3.65 × 1.79 |
| [0974 snowman](../game/art/08_street/alpine/0974_snowman.glb) | [1466 snowman spill](../game/art/15_wreckage/roadside/1466_snowman_spill.glb) | Head and hat displaced | 2.97 × 1.77 |
| [1008 wedding arch](../game/art/08_street/celebration/1008_wedding_arch.glb) | [1467 arch afterparty](../game/art/15_wreckage/roadside/1467_arch_afterparty.glb) | Wedding arch collapsed | 4.84 × 2.37 |

## Oddities

| Intact | After impact | Change | Footprint (m) |
|---|---|---|---:|
| [0314 giant magnet](../game/art/03_cargo/hazardous/0314_giant_magnet.glb) | [1468 junk magnet](../game/art/15_wreckage/oddities/1468_junk_magnet.glb) | Magnet dislodged from cradle | 2.13 × 2.69 |
| [0321 laboratory flasks](../game/art/03_cargo/hazardous/0321_laboratory_flasks.glb) | [1469 potion puddle](../game/art/15_wreckage/oddities/1469_potion_puddle.glb) | Two vessels broken | 2.06 × 1.69 |
| [0322 unstable core](../game/art/03_cargo/hazardous/0322_unstable_core.glb) | [1470 cracked core](../game/art/15_wreckage/oddities/1470_cracked_core.glb) | Containment ring broken | 2.05 × 1.75 |
| [0327 marble column](../game/art/03_cargo/oversized/0327_marble_column.glb) | [1471 fluted column fall](../game/art/15_wreckage/oddities/1471_fluted_column_fall.glb) | Column cracked | 4.61 × 3.14 |
| [0329 windmill sails](../game/art/03_cargo/oversized/0329_windmill_sails.glb) | [1472 windmill tangle](../game/art/15_wreckage/oddities/1472_windmill_tangle.glb) | Windmill blade snapped | 6.24 × 5.28 |
| [0341 royal harp](../game/art/03_cargo/valuables/0341_royal_harp.glb) | [1473 broken harp](../game/art/15_wreckage/oddities/1473_broken_harp.glb) | Dropped soundboard | 2.18 × 1.92 |
| [0343 treasure chest](../game/art/03_cargo/valuables/0343_treasure_chest.glb) | [1474 payday](../game/art/15_wreckage/oddities/1474_payday.glb) | Chest opened on impact | 2.08 × 1.83 |
| [0352 robot helper](../game/art/03_cargo/science/0352_robot_helper.glb) | [1475 loose head helper](../game/art/15_wreckage/oddities/1475_loose_head_helper.glb) | Head pulled off mount | 1.85 × 1.22 |
| [0361 alien egg](../game/art/03_cargo/strange/0361_alien_egg.glb) | [1476 egg escape](../game/art/15_wreckage/oddities/1476_egg_escape.glb) | Hatchling emerged | 2.50 × 1.74 |
| [0370 rubber duck](../game/art/03_cargo/oddities/0370_rubber_duck.glb) | [1477 duck deflated](../game/art/15_wreckage/oddities/1477_duck_deflated.glb) | Losing air | 3.02 × 3.53 |
| [0374 runaway bowling](../game/art/03_cargo/oddities/0374_runaway_bowling.glb) | [1478 bowling runaway](../game/art/15_wreckage/oddities/1478_bowling_runaway.glb) | Blue case split | 2.69 × 2.43 |
| [0386 rocket stage](../game/art/03_cargo/milestones/0386_rocket_stage.glb) | [1479 grounded rocket](../game/art/15_wreckage/oddities/1479_grounded_rocket.glb) | Cargo stage off cradle | 5.31 × 7.34 |
