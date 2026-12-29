"""Assembly and hinged entry tests for the buildings book."""

from forms import *
from valley_houses import *
from farmsteads import *
from highstreet import *
from forecourts import *
from riverside import *
from freight import *
from terraces import *
from quayside import *
from mountains import *
from science import *
from civic import *
from architecture import *


def build(ident, family, index, name, fn):
    if ident == 485:
        buttercup_house()
    elif 486 <= ident <= 487:
        [geranium, farmhouse_gables][ident - 486]()
    elif 488 <= ident <= 490:
        [villa_torre, orchard_keepers, forester][ident - 488]()
    elif 491 <= ident <= 493:
        [north_light, twin_house, botanical][ident - 491]()
    elif 494 <= ident <= 496:
        [terra_roof, manor_east, apiary_roof][ident - 494]()
    elif 497 <= ident <= 499:
        [weathervane, potsdam, climbing_rose][ident - 497]()
    elif 500 <= ident <= 502:
        [stream_house, finca, grange][ident - 500]()
    elif 503 <= ident <= 504:
        [old_mails, gingerbread][ident - 503]()
    elif 505 <= ident <= 507:
        [loft_barn, valley_dairy, tractor_shed][ident - 505]()
    elif 508 <= ident <= 511:
        [lambing_shed, bin_tower, malt_house, ciderhouse][ident - 508]()
    elif 512 <= ident <= 513:
        [cold_frame, coop][ident - 512]()
    elif 514 <= ident <= 516:
        [parlor, ventilated_crib, bee_room][ident - 514]()
    elif ident == 517:
        patisserie()
    elif 518 <= ident <= 519:
        [sundae, pizzeria][ident - 518]()
    elif ident == 520:
        florist_corner()
    elif ident == 521:
        hillside_diner()
    elif ident == 522:
        bookshop()
    elif ident == 523:
        fishmonger()
    elif ident == 524:
        barber()
    elif ident == 525:
        greengrocer()
    elif ident == 526:
        toyshop()
    elif ident == 527:
        old_filling()
    elif 528 <= ident <= 529:
        [services, rest_point][ident - 528]()
    elif ident == 530:
        transmission()
    elif 531 <= ident <= 532:
        [tire_service, carwash][ident - 531]()
    elif 533 <= ident <= 534:
        [ranger_depot, impound_office][ident - 533]()
    elif ident == 535:
        foundry()
    elif 536 <= ident <= 537:
        [bottler, batch_works][ident - 536]()
    elif ident == 538:
        sawmill()
    elif 539 <= ident <= 540:
        [cottonmill, hydroplant][ident - 539]()
    elif ident == 541:
        saltworks()
    elif ident == 542:
        crusher()
    elif ident == 543:
        feedmill()
    elif ident == 544:
        glassworks()
    elif ident == 545:
        brickworks()
    elif ident == 546:
        creamery_works()
    elif ident == 547:
        sorting_office()
    elif ident == 548:
        cold_store()
    elif ident == 549:
        cooperative()
    elif ident == 550:
        railhall()
    elif ident == 551:
        air_hangar()
    elif ident == 552:
        lockups()
    elif ident == 553:
        antique_store()
    elif ident == 554:
        rescue_cache()
    elif 555 <= ident <= 556:
        [canary, garden_flats][ident - 555]()
    elif 557 <= ident <= 558:
        [duplex, walk_up][ident - 557]()
    elif 559 <= ident <= 560:
        [sunshine, waterfront_steps][ident - 559]()
    elif 561 <= ident <= 562:
        [neighbors, factory_flats][ident - 561]()
    elif 563 <= ident <= 564:
        [sky_homes, atrium][ident - 563]()
    elif ident == 565:
        fishing_lodge()
    elif 566 <= ident <= 567:
        [pilot_station, customs][ident - 566]()
    elif 568 <= ident <= 569:
        [beach_villa, cabana][ident - 568]()
    elif 570 <= ident <= 571:
        [boat_shed, surf_school][ident - 570]()
    elif 572 <= ident <= 573:
        [pier_hotel, lighthouse_keeper][ident - 572]()
    elif ident == 574:
        net_loft()
    elif 575 <= ident <= 576:
        [bear_house, ski_refuge][ident - 575]()
    elif 577 <= ident <= 578:
        [watch_tower, a_frame][ident - 577]()
    elif 579 <= ident <= 580:
        [rest_shelter, cider_cabin][ident - 579]()
    elif 581 <= ident <= 582:
        [snow_chalet, river_sauna][ident - 581]()
    elif ident == 583:
        observatory_house()
    elif ident == 584:
        relay_station()
    elif 585 <= ident <= 586:
        [operations, weather_station][ident - 585]()
    elif ident == 587:
        test_chamber()
    elif ident == 588:
        specimen_store()
    elif ident == 589:
        schoolhouse()
    elif ident == 590:
        fire_hall()
    elif ident == 591:
        clinic()
    elif ident == 592:
        court()
    elif 593 <= ident <= 594:
        [postal_branch, reading_room][ident - 593]()
    elif 595 <= ident <= 598:
        [roof_terracotta, slate_hip, roof_works, turbine_cap][ident - 595]()
    elif 599 <= ident <= 602:
        [dormer_pair, triple_stack, storm_flue, tower_bell][ident - 599]()
    elif 603 <= ident <= 604:
        [condenser, receiver_array][ident - 603]()
    elif 605 <= ident <= 607:
        [double_front, arched_front, bay_oriel][ident - 605]()
    elif 608 <= ident <= 610:
        [window_shutters, porthole, cafe_blind][ident - 608]()
    elif 611 <= ident <= 614:
        [arcade_front, shutter_module, theater_canopy, french_pair][ident - 611]()
    elif 615 <= ident <= 617:
        [balcony_module, cast_gallery, porch_module][ident - 615]()
    elif 618 <= ident <= 621:
        [wood_steps, stone_flight, escape_link, open_freight][ident - 618]()
    elif 622 <= ident <= 624:
        [quoin, rose_lattice, window_herbs][ident - 622]()
    else:
        raise ValueError(name)


def finish(ident, family, index, name):
    info = source.model.info
    info.setdefault("ground", 0)
    # Early farm openings predate the generic drive-through helper.
    yards = {
        502: {"Garage": 3.441},
        505: {"Entry": 7.5, "Exit": 7.5},
        506: {"Entry": 5.18},
        507: {"Service_" + str(j): 3.52 for j in range(3)},
        511: {"Entry": 3.68},
        514: {key: 3.78 for key in ("Entry", "Gate_1", "Gate_3")},
    }
    for label, depth in yards.get(ident, {}).items():
        drive_specs(label, depth)
    for key in info.get("motion", {}):
        if key not in info.get("clearance", []) and key not in info.get(
            "linked_only", []
        ):
            info.setdefault("clearance", []).append(key)
