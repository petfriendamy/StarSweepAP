from BaseClasses import Item, ItemClassification, LocationProgressType
from .Types import ItemData, StarSweepItem
from .Locations import (
    get_stardust_location,
    get_total_locations,
)
from .Shared import *
from typing import List, Dict, TYPE_CHECKING
from random import randrange

if TYPE_CHECKING:
    from . import StarSweepWorld

def create_item_pool(world: "StarSweepWorld") -> List[Item]:
    item_pool: List[Item] = []

    attacksanity = bool(world.options.Attacksanity)
    include_stardust_unlocks = bool(world.options.IncludeStardustUnlocks)
    include_easter_egg = bool(world.options.IncludeTitleScreenEasterEgg)
    excluded = 0

    # Add the game modes
    for mode in game_modes:
        if mode != get_starting_mode(world) and mode != "Bonus1 Mode":
            item_pool.append(create_item(world, mode))
        if is_progression_mode(mode) and mode != "Attack Mode":
            location = world.get_location(mode + ": Complete")
            location.place_locked_item(create_item(world, "Completed " + mode))

    # Add the attack modes
    if attacksanity:
        for mode in attack_modes:
            if mode != get_starting_attack_mode(world):
                item_pool.append(create_item(world, mode))
            location = world.get_location(mode + ": Complete")
            location.place_locked_item(create_item(world, "Completed " + mode))

    # Add the stardust unlocks
    for u in stardust_unlock_levels:
        location = world.get_location(get_stardust_location(u))
        if u in stardust_unlocks.keys():
            unlock = create_item(world, stardust_unlocks[u])
            if include_stardust_unlocks:
                if u == 10000 and not include_easter_egg:
                    location.place_locked_item(unlock)
                    excluded += 1
                else:
                    item_pool.append(unlock)
            else:
                location.place_locked_item(unlock)
                excluded += 1
        elif not include_stardust_unlocks:
            location.progress_type = LocationProgressType.EXCLUDED

    # Add the progressive difficulty unlocks
    for i in range(len(difficulties) - 1):
        item_pool.append(create_item(world, "Progressive Difficulty"))

    # Fill the rest with stardust
    loc_count = get_total_locations(False) - excluded
    while len(item_pool) < loc_count:
        i = randrange(10) + 1
        amount = i  * 10
        item_pool.append(create_item(world, str(amount) + " Stardust"))

    return item_pool

def create_item(world: "StarSweepWorld", name: str) -> Item:
    table = create_item_table()
    if name in table.keys():
        data = table[name]
        return StarSweepItem(name, data.classification, data.ap_code, world.player)
    return StarSweepItem(name, ItemClassification.filler, 0, world.player)

def create_item_table() -> Dict[str, ItemData]:
    table = {}

    code = 10
    for mode in game_modes:
        item_class = ItemClassification.filler
        if is_progression_mode(mode):
            item_class = ItemClassification.progression
        table.update({mode: ItemData(code, item_class)})
        code += 1
        if is_progression_mode(mode) and mode != "Attack Mode":
            table.update({
                "Completed " + mode: ItemData(code, ItemClassification.progression)
            })
            code += 1

    code = 30
    for mode in attack_modes:
        table.update({mode: ItemData(code, ItemClassification.progression)})
        code += 1
        table.update({
            "Completed " + mode: ItemData(code, ItemClassification.progression)
        })
        code += 1

    code = 50
    for u in stardust_unlocks.values():
        table.update({u: ItemData(code, ItemClassification.filler)})
        code += 1

    table.update({"Progressive Difficulty": ItemData(80, ItemClassification.progression)})

    code = 100
    for i in range(10):
        amount = (i + 1) * 10
        table.update({str(amount) + " Stardust": ItemData(code, ItemClassification.filler)})
        code += 1

    return table
