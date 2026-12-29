"""Street set. Models face -Y in Blender and +Z in Godot."""

from forms import *
from waymarks import *
from lamplight import *
from gridworks import *
from townscape import *
from postoffice import *
from commons import *
from market_day import *
from fairfields import *
from harvest_rows import *
from coastguard import *
from piste import *
from pinecamp import *
from drywash import *
from weatherlab import *
from jubilee import *


def build(ident, family, index, name, fn):
    if 860 <= ident <= 862:
        [stop_plate, yield_plate, do_not_enter][ident - 860]()
    elif 863 <= ident <= 865:
        [downhill, switchback, rock_fall][ident - 863]()
    elif 866 <= ident <= 870:
        [ice_warning, sheep_sign, ferry_stop, school_zone, bridge_narrows][
            ident - 866
        ]()
    elif 871 <= ident <= 875:
        [lorry_ban, speed_disc, height_limit, fuel_stop, parking_right][ident - 871]()
    elif 876 <= ident <= 879:
        [street_corner, trail_fork, village_entry, parcel_post][ident - 876]()
    elif 880 <= ident <= 881:
        [copper_lantern, twin_scrolls][ident - 880]()
    elif 882 <= ident <= 883:
        [street_led, quay_bell][ident - 882]()
    elif 884 <= ident <= 885:
        [crosswalk, overpass_signals][ident - 884]()
    elif 886 <= ident <= 889:
        [dock_lights, amber_bollard, path_mushroom, festoon][ident - 886]()
    elif 890 <= ident <= 891:
        [phone_pole, step_down][ident - 890]()
    elif 892 <= ident <= 893:
        [trestle, wires][ident - 892]()
    elif ident == 894:
        valve_casting()
    elif 895 <= ident <= 896:
        [switchyard, relay_box][ident - 895]()
    elif 897 <= ident <= 899:
        [storm_grate, town_basin, coin_meter][ident - 897]()
    elif 900 <= ident <= 901:
        [promenade, garden_settle][ident - 900]()
    elif 902 <= ident <= 903:
        [shelter, tram_post][ident - 902]()
    elif 904 <= ident <= 905:
        [conductor, time_standard][ident - 904]()
    elif ident == 906:
        phone_box()
    elif 907 <= ident <= 908:
        [kiosk, cycle_stand][ident - 907]()
    elif 909 <= ident <= 911:
        [pavement_cafe, cafe_board, town_map][ident - 909]()
    elif 912 <= ident <= 915:
        [rural_box, pillar, lockers, gazette][ident - 912]()
    elif 916 <= ident <= 919:
        [litter_urn, wheelie, recycle_point, rubbish_skip][ident - 916]()
    elif 920 <= ident <= 923:
        [carp_pool, picnic, playground, chute][ident - 920]()
    elif 924 <= ident <= 927:
        [balance_beam, climbing_net, petunias, robin_bath][ident - 924]()
    elif 928 <= ident <= 929:
        [wishing_well, music_pavilion][ident - 928]()
    elif ident == 930:
        townie()
    elif ident == 931:
        shadow_clock()
    elif 932 <= ident <= 933:
        [greengrocer, pudding_counter][ident - 932]()
    elif 934 <= ident <= 936:
        [flower_barrow, pottery, lunch_cart][ident - 934]()
    elif 937 <= ident <= 939:
        [lemonade, fishmongers, pan_balance][ident - 937]()
    elif 940 <= ident <= 941:
        [drinker, buttercup_gate][ident - 940]()
    elif 942 <= ident <= 943:
        [pump, orchard_guard][ident - 942]()
    elif 944 <= ident <= 946:
        [haywain, manger, pasture_rail][ident - 944]()
    elif 947 <= ident <= 948:
        [corn_bin, pumpmill][ident - 947]()
    elif ident == 949:
        honey_stand()
    elif 950 <= ident <= 952:
        [windrow, stacked_bales, maize][ident - 950]()
    elif 953 <= ident <= 955:
        [pumpkins, brassicas, tomatoes][ident - 953]()
    elif 956 <= ident <= 957:
        [orchard_trestle, strawberries][ident - 956]()
    elif 958 <= ident <= 959:
        [beanpole, threshing][ident - 958]()
    elif 960 <= ident <= 961:
        [bitts, red_twelve][ident - 960]()
    elif 962 <= ident <= 963:
        [fenders, trammel][ident - 962]()
    elif ident == 964:
        lobster_pot()
    elif ident == 965:
        minnow()
    elif 966 <= ident <= 967:
        [tide_staff, rescue_station][ident - 966]()
    elif ident == 968:
        rods()
    elif ident == 969:
        gull()
    elif 970 <= ident <= 971:
        [ski_rack, slalom][ident - 970]()
    elif ident == 972:
        snowgun()
    elif ident == 973:
        trail_levels()
    elif ident == 974:
        night_post()
    elif 975 <= ident <= 976:
        [racer, gondola][ident - 975]()
    elif ident == 977:
        cache_hut()
    elif ident == 978:
        snow_fence()
    elif ident == 979:
        return_tubes()
    elif ident == 980:
        fly_tent()
    elif ident == 981:
        kindling()
    elif ident == 982:
        camp_stool()
    elif ident == 983:
        kettle_barbecue()
    elif 984 <= ident <= 985:
        [hurricane, silk_swing][ident - 984]()
    elif 986 <= ident <= 987:
        [eiderdown, bear_cache][ident - 986]()
    elif ident == 988:
        loon_lake()
    elif ident == 989:
        paddling()
    elif 990 <= ident <= 991:
        [livery, ore_truck][ident - 990]()
    elif ident == 992:
        pumpjack()
    elif 993 <= ident <= 995:
        [field_cores, mesa_tank, airfield_sock][ident - 993]()
    elif 996 <= ident <= 998:
        [longhorn, cattle_grid, swinging_doors][ident - 996]()
    elif ident == 999:
        pay_dirt()
    elif 1000 <= ident <= 1001:
        [solar, cup_rotor][ident - 1000]()
    elif 1002 <= ident <= 1003:
        [guarded_switch, doppler][ident - 1002]()
    elif 1004 <= ident <= 1005:
        [rinse, assay][ident - 1004]()
    elif 1006 <= ident <= 1007:
        [coolant, inspection][ident - 1006]()
    elif 1008 <= ident <= 1010:
        [arch, aisle, wedding_seats][ident - 1008]()
    elif 1011 <= ident <= 1012:
        [pennants, parquet][ident - 1011]()
    elif 1013 <= ident <= 1014:
        [photo_booth, balloons][ident - 1013]()
    elif 1015 <= ident <= 1017:
        [soundbox, parade_drum, kingfisher][ident - 1015]()
    elif 1018 <= ident <= 1019:
        [streamers, gala][ident - 1018]()
    else:
        raise ValueError(name)


def finish(ident, family, index, name):
    source.model.info.setdefault("ground", 0)
