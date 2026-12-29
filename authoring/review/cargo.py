"""Cargo designs with moving contents and physical contact features."""

from forms import *
from icing import cake
from pantry import *
from joinery import *
from vitreous import *
from fieldwork import *

from sitecargo import *
from plant import *
from waterworks import *
from volatile import *
from harbour import *
from cottages import *
from fossils import *
from pageant import *
from vault import *
from expedition import *
from nocturne import *
from procession import *
from alpine import *
from milestones import *


def build(ident, family, index, name, fn):
    if ident == 210:
        cake()
    elif ident == 211:
        emmental()
    elif ident == 212:
        harvest()
    elif 213 <= ident <= 215:
        [ice_cream, pudding, popcorn_cart][ident - 213]()
    elif 216 <= ident <= 219:
        [cherry_pies, pear, bunch, cupcake][ident - 216]()
    elif 220 <= ident <= 222:
        [loaves, snack, pancakes][ident - 220]()
    elif 223 <= ident <= 224:
        [noodles, fountain][ident - 223]()
    elif 225 <= ident <= 226:
        [preserves, pizza][ident - 225]()
    elif 227 <= ident <= 229:
        [picnic, tart, candy][ident - 227]()
    elif ident == 230:
        concert()
    elif ident == 244:
        upright()
    elif ident in (231, 234, 235):
        {231: armoire, 234: longcase, 235: pendulum_clock}[ident]()
    elif ident in (232, 237):
        upholstery(ident == 232)
    elif ident == 233:
        rocker()
    elif ident in (236, 239, 241):
        {236: bunks, 239: library_case, 241: bedding_stack}[ident]()
    elif ident == 245:
        escritoire()
    elif ident == 238:
        billiards()
    elif ident in (240, 242, 243):
        {240: cafe, 242: vanity, 243: stand}[ident]()
    elif 246 <= ident <= 248:
        [chandelier, crystal_vase, porcelain][ident - 246]()
    elif 249 <= ident <= 250:
        [mirror, stained_glass][ident - 249]()
    elif 251 <= ident <= 253:
        [lamp_shade, service, bust][ident - 251]()
    elif 254 <= ident <= 255:
        [orrery, amphora][ident - 254]()
    elif 256 <= ident <= 257:
        [bulbs, sheets][ident - 256]()
    elif 258 <= ident <= 260:
        [snow_globe, stoneware, arrow_sign][ident - 258]()
    elif 261 <= ident <= 263:
        [rolled_hay, rectangular_bales, milk][ident - 261]()
    elif 264 <= ident <= 266:
        [egg_case, hive, pumpkin][ident - 264]()
    elif 267 <= ident <= 268:
        [bushels, seeds][ident - 267]()
    elif 269 <= ident <= 270:
        [cheese_press, rails][ident - 269]()
    elif 271 <= ident <= 272:
        [coop, wool][ident - 271]()
    elif 273 <= ident <= 275:
        [fired_bricks, storm_pipe, scaffold][ident - 273]()
    elif 276 <= ident <= 278:
        [sandbags, timber, steelwork][ident - 276]()
    elif 279 <= ident <= 281:
        [site_tub, barrows, tar_rolls][ident - 279]()
    elif 282 <= ident <= 284:
        [pantiles, insulation, bars][ident - 282]()
    elif 285 <= ident <= 287:
        [civil_barriers, plywood, drum][ident - 285]()
    elif 288 <= ident <= 289:
        [power_unit, compressor][ident - 288]()
    elif 290 <= ident <= 291:
        [turning_center, drill_press][ident - 290]()
    elif 292 <= ident <= 294:
        [mortar_mixer, gate_valves, furnace][ident - 292]()
    elif 295 <= ident <= 297:
        [steam_receiver, outdoor_transformer, turbine_rotor][ident - 295]()
    elif 298 <= ident <= 300:
        [pump_skid, fork_drive, workshop_saw][ident - 298]()
    elif 301 <= ident <= 302:
        [stamp_press, shop_fan][ident - 301]()
    elif ident == 303:
        glass_tank()
    elif 304 <= ident <= 306:
        [cistern, lemonade, water_cube][ident - 304]()
    elif 307 <= ident <= 309:
        [wine_barrel, soup_pot, sample_pots][ident - 307]()
    elif 310 <= ident <= 312:
        [prize_bowl, wax_lamp, roll_top][ident - 310]()
    elif 313 <= ident <= 315:
        [rockets, magnet, bottles][ident - 313]()
    elif 316 <= ident <= 318:
        [hot_drum, charge_pack, saw_set][ident - 316]()
    elif 319 <= ident <= 321:
        [brazier, fair_wheel, glassware][ident - 319]()
    elif 322 <= ident <= 324:
        [relay, whistler, desert_pot][ident - 322]()
    elif ident == 325:
        punt()
    elif ident == 326:
        shed()
    elif 327 <= ident <= 329:
        [ionian, carp_fountain, sails][ident - 327]()
    elif 330 <= ident <= 332:
        [lantern_room, whale, tower_tank][ident - 330]()
    elif ident == 333:
        sky_dome()
    elif ident == 334:
        dinosaur()
    elif ident == 335:
        carousel()
    elif ident == 336:
        tramcar()
    elif 337 <= ident <= 338:
        [swan, deep_space][ident - 337]()
    elif ident == 339:
        temple_lion()
    elif 340 <= ident <= 342:
        [bullion, royal_harp, gallery][ident - 340]()
    elif 343 <= ident <= 345:
        [pirate, pearls, sapphire][ident - 343]()
    elif 346 <= ident <= 347:
        [cello, ceremonial][ident - 346]()
    elif 348 <= ident <= 349:
        [slipper, silks][ident - 348]()
    elif 350 <= ident <= 351:
        [refractor, luna][ident - 350]()
    elif 352 <= ident <= 353:
        [parcel_bot, spinner][ident - 352]()
    elif 354 <= ident <= 355:
        [microscope, cryostat][ident - 354]()
    elif 356 <= ident <= 357:
        [radiosonde, gravity][ident - 356]()
    elif 358 <= ident <= 359:
        [quake, vacuum][ident - 358]()
    elif 360 <= ident <= 361:
        [haunted, hatchling][ident - 360]()
    elif 362 <= ident <= 364:
        [cast_lantern, grimoire, shard][ident - 362]()
    elif 365 <= ident <= 367:
        [mimic, thunder, omen][ident - 365]()
    elif 368 <= ident <= 369:
        [brew, timepiece][ident - 368]()
    elif 370 <= ident <= 372:
        [admiral, throne, flying_hen][ident - 370]()
    elif 373 <= ident <= 374:
        [toast, bowling][ident - 373]()
    elif ident == 375:
        high_top()
    elif 376 <= ident <= 377:
        [buckaroo, bounce][ident - 376]()
    elif 378 <= ident <= 379:
        [tower_stack, paper_cannon][ident - 378]()
    elif ident == 380:
        farmhouse()
    elif ident == 381:
        belfry()
    elif ident == 382:
        trawler()
    elif ident == 383:
        tyrannosaur()
    elif ident == 384:
        saucer()
    elif ident == 385:
        mammoth()
    elif ident == 386:
        space_stage()
    elif ident == 387:
        aerofoil()
    elif ident == 388:
        loop_rail()
    elif ident == 389:
        pipe_organ()
    else:
        fn(index, name)


def finish(ident, family, index, name):
    pass
