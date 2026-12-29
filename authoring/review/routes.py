"""Road, rail and water connections keep the original numeric IDs."""

from forms import *
from roadbed import *
from spans import *
from junctions import *
from bores import *
from wayside import *
from ironroad import *
from rises import *
from retaining import *
from quays import *
from works import *


def build(ident, family, index, name, fn):
    if 625 <= ident <= 627:
        [fresh_tarmac, valley_lane, town_setts][ident - 625]()
    elif 628 <= ident <= 631:
        [mud_track, ice_lane, beach_run, board_walk][ident - 628]()
    elif 632 <= ident <= 637:
        [high_meadow, city_radius, sweep_curve, farm_hairpin, cross_slope, lane_shift][
            ident - 632
        ]()
    elif 638 <= ident <= 643:
        [incline, road_dip, banked_turn, crest, waterbars, slow_lines][ident - 638]()
    elif 644 <= ident <= 649:
        [cliff_curve, eroded_verge, divided, comb_joints, rain_lane, ascent][
            ident - 644
        ]()
    elif 650 <= ident <= 652:
        [valley_crossing, pine_span, bow_truss][ident - 650]()
    elif 653 <= ident <= 655:
        [rope_span, red_bridge, ice_crossing][ident - 653]()
    elif 656 <= ident <= 661:
        [flyover, log_bridge, canyon, harp, high_trestle, vermilion_span][ident - 656]()
    elif 662 <= ident <= 666:
        [village_cross, side_street, garden_circle, country_fork, slanted_cross][
            ident - 662
        ]()
    elif 667 <= ident <= 671:
        [pullout, transit_bay, farm_mouth, passing_place, exit_lane][ident - 667]()
    elif 672 <= ident <= 675:
        [stone_portal, high_pass, cast_port, mine_bore][ident - 672]()
    elif 676 <= ident <= 679:
        [alpine_gallery, upper_lane, glass_bore, fan_tunnel][ident - 676]()
    elif 680 <= ident <= 685:
        [
            orchard_fence,
            safety_beam,
            lifting_barrier,
            wire_fence,
            split_stone,
            carriage_gate,
        ][ident - 680]()
    elif 686 <= ident <= 689:
        [avalanche_fence, promenade, guard_turn, crash_end][ident - 686]()
    elif 690 <= ident <= 692:
        [line_track, loop_curve, parallel_lines][ident - 690]()
    elif 693 <= ident <= 695:
        [turnout_line, street_crossing, end_bumpers][ident - 693]()
    elif 696 <= ident <= 697:
        [signal_box, station_platform][ident - 696]()
    elif 698 <= ident <= 699:
        [rock_bore, weigh_house][ident - 698]()
    elif 700 <= ident <= 702:
        [racing_ramp, loading_ramp, white_flight][ident - 700]()
    elif 703 <= ident <= 705:
        [shift_ramp, spoil_bank, spiral_viaduct][ident - 703]()
    elif 706 <= ident <= 707:
        [brick_cut, dock_flap][ident - 706]()
    elif 708 <= ident <= 711:
        [golden_blocks, stone_basket, railway_crib, poured_wall][ident - 708]()
    elif 712 <= ident <= 715:
        [breezeway, winter_cliff, storm_channel, wire_net][ident - 712]()
    elif 716 <= ident <= 717:
        [fish_landing, linkspan][ident - 716]()
    elif ident == 718:
        river_ferry()
    elif 719 <= ident <= 721:
        [floating_walk, quay_elbow, slip_stone][ident - 719]()
    elif 722 <= ident <= 724:
        [blockade, inspection_gap, repair_cut][ident - 722]()
    elif 725 <= ident <= 728:
        [steel_detour, road_break, river_slump, duct_plates][ident - 725]()
    elif ident == 729:
        detour_wagon()
    else:
        raise ValueError(name)


def finish(ident, family, index, name):
    source.model.info.setdefault("ground", 0)
