"""The barn is a measured scene kit. Keep its assembly anchors in sync with the props."""

from forms import *
from loft import *
from handtools import *
from benches import *
from service import *
from luminaires import *
from breakroom import *
from jobboard import *
from spares import *
from barn_props import *


def build(ident, family, index, name, fn):
    if ident == 390:
        buttercup()
    elif 391 <= ident <= 393:
        [roofpair, service_module, shop_module][ident - 391]()
    elif 394 <= ident <= 396:
        [bifold, brace_post, heavy_truss][ident - 394]()
    elif 397 <= ident <= 399:
        [mezzanine, staircase, dwarf_wall][ident - 397]()
    elif 400 <= ident <= 404:
        [service_pit, rollup, marked_floor, ridge_light, shade_awning][ident - 400]()
    elif 417 <= ident <= 420:
        [double_open, claw_hammer, flat_driver, bench_vice][ident - 417]()
    elif 405 <= ident <= 407:
        [red_bench, pegboard, mobile_chest][ident - 405]()
    elif 408 <= ident <= 410:
        [tire_rack, oil_shelf, fastener_bin][ident - 408]()
    elif 411 <= ident <= 413:
        [steel_lockers, green_cart, drawer_island][ident - 411]()
    elif 414 <= ident <= 416:
        [paint_cabinet, travelling_case, plan_bucket][ident - 414]()
    elif 421 <= ident <= 424:
        [crescent, ratchet_handle, combination_pliers, stillson][ident - 421]()
    elif 425 <= ident <= 429:
        [hack_saw, mallet, drill, tape_rule, torque_bar][ident - 425]()
    elif 430 <= ident <= 432:
        [gas_torch, seal_gun, oil_pump][ident - 430]()
    elif 433 <= ident <= 436:
        [cord_reel, welding_mask, spirit_level, clamp][ident - 433]()
    elif ident == 437:
        two_post()
    elif ident == 438:
        cradle()
    elif ident == 439:
        engine_crane()
    elif 440 <= ident <= 441:
        [floor_jack, tire_changer][ident - 440]()
    elif 442 <= ident <= 444:
        [compressor, pillar_drill, grinder][ident - 442]()
    elif 445 <= ident <= 447:
        [pendant, angle_lamp, daylight][ident - 445]()
    elif 448 <= ident <= 450:
        [hurricane, wall_light, caged_light][ident - 448]()
    elif 451 <= ident <= 454:
        [shop_stool, foreman_chair, parts_desk, lodge_sofa][ident - 451]()
    elif 455 <= ident <= 456:
        [utility_sink, coffee][ident - 455]()
    elif 457 <= ident <= 458:
        [bay_rug, change_bench][ident - 457]()
    elif 459 <= ident <= 464:
        [job_board, fish_ticket, bear_ticket, magnet_ticket, job_list, ledger][
            ident - 459
        ]()
    elif 465 <= ident <= 468:
        [service_tires, head_gasket, service_pistons, alternator][ident - 465]()
    elif 469 <= ident <= 472:
        [coolant_core, rotor_spare, starter_battery, viscous_fan][ident - 469]()
    elif 473 <= ident <= 474:
        [suspension_stock, fastener_tray][ident - 473]()
    elif 475 <= ident <= 477:
        [wall_rope, portable_radio, basket_ivy][ident - 475]()
    elif 478 <= ident <= 480:
        [clock_chalet, rag, stay_clear][ident - 478]()
    elif 481 <= ident <= 483:
        [daisies, coffee_mug, wall_calendar][ident - 481]()
    elif ident == 484:
        swept_up()
    else:
        raise KeyError(name)


def finish(ident, family, index, name):
    pass
