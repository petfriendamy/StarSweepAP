from BaseClasses import Region
from .Types import StarSweepLocation
from .Locations import generate_location_table
from .Shared import game_modes, attack_modes, difficulties, is_progression_mode
from typing import TYPE_CHECKING

from ..apquest.game import player

if TYPE_CHECKING:
    from . import StarSweepWorld

def create_regions(world: "StarSweepWorld"):
    menu = create_region(world, "Menu")
    for mode in game_modes:
        if is_progression_mode(mode):
            region = create_region_and_connect(world, mode, "Menu -> " + mode, menu)
            if mode == "Attack Mode":
                for a in attack_modes:
                    create_region_and_connect(world, a, "Attack Mode -> " + a, region)
            else:
                for diff in difficulties:
                    md = mode + " " + diff
                    create_region_and_connect(world, md, mode + " -> " + diff, region)
    create_region_and_connect(world, "Unlock", "Menu -> Unlock", menu)

def create_region(world: "StarSweepWorld", name: str) -> Region:
    reg = Region(name, world.player, world.multiworld)

    location_table = generate_location_table()
    for (key, data) in location_table.items():
        if data.region == name:
            location = StarSweepLocation(world.player, key, data.ap_code, reg)
            reg.locations.append(location)

    world.multiworld.regions.append(reg)
    return reg

def create_region_and_connect(world: "StarSweepWorld", name: str, entrance_name: str,
        connected_region: Region) -> Region:
    reg: Region = create_region(world, name)
    connected_region.connect(reg, entrance_name)
    return reg
