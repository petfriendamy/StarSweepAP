from typing import List, Dict, TYPE_CHECKING

from .Shared import *
from .Types import LocData

if TYPE_CHECKING:
    from . import StarSweepWorld

def get_location_names() -> List[str]:
    loc_list = get_all_1p_locations()
    loc_list += get_all_story_locations()
    loc_list += get_all_bonus2_locations()
    for mode in attack_modes:
        loc_list += get_attack_locations(mode)
    loc_list += get_stardust_unlocks()
    return loc_list

def get_total_locations(include_completes: bool) -> int:
    i = 0
    if include_completes:
        for mode in game_modes:
            if is_progression_mode(mode):
                if mode == "Attack Mode":
                    i += len(attack_modes)
                else:
                    i += 1
    return len(get_location_names()) + i

# Get the location lists
def get_1p_location_name(boss: int, diff: int) -> str:
    if diff < 0 or diff >= len(difficulties):
        return "(invalid)"
    return "1P Mode: Defeat Boss #" + str(boss) + " (" + difficulties[diff] + ")"

def get_1p_locations_for_difficulty(difficulty: int) -> List[str]:
    result = []
    for i in range(boss_count_1p):
        result.append(get_1p_location_name(i + 1, difficulty))
    return result

def get_all_1p_locations() -> List[str]:
    result = []
    for i in range(len(difficulties)):
        result += get_1p_locations_for_difficulty(i)
    return result

def get_story_location_name(c: int, diff: int) -> str:
    if c < 0 or c >= len(story_characters) or diff < 0 or diff >= len(difficulties):
        return "(invalid)"
    return "Story Mode: Defeat " + story_characters[c] + " (" + difficulties[diff] + ")"

def get_story_locations_for_difficulty(difficulty: int) -> List[str]:
    result = []
    for i in range(len(story_characters)):
        result.append(get_story_location_name(i, difficulty))
    return result

def get_all_story_locations() -> List[str]:
    result = []
    for i in range(len(difficulties)):
        result += get_story_locations_for_difficulty(i)
    return result

def get_bonus2_location_name(c: int, diff: int) -> str:
    if c < 0 or c >= len(bonus_characters) or diff < 0 or diff >= len(difficulties):
        return "(invalid)"
    return "Bonus2 Mode: Defeat " + bonus_characters[c] + " (" + difficulties[diff] + ")"

def get_bonus2_locations_for_difficulty(difficulty: int) -> List[str]:
    result = []
    for i in range(len(bonus_characters)):
        result.append(get_bonus2_location_name(i, difficulty))
    return result

def get_all_bonus2_locations() -> List[str]:
    result = []
    for i in range(len(difficulties)):
        result += get_bonus2_locations_for_difficulty(i)
    return result

def get_attack_locations(mode: str) -> List[str]:
    result = []
    for m in medals:
        result.append(mode + ": " + m)
    return result

def get_stardust_location(s: int):
    return "Acquire " + str(s) + " Stardust"

def get_stardust_unlocks() -> List[str]:
    result = []
    for s in stardust_unlock_levels:
        result.append(get_stardust_location(s))
    return result

# Generate the location table
def generate_location_table() -> Dict[str, LocData]:
    result = {}
    max_difficulty = len(difficulties)
    i = 1000
    for diff in range(max_difficulty):
        for loc in get_1p_locations_for_difficulty(diff):
            result.update({loc: LocData(i, "1P Mode " + difficulties[diff])})
            i += 1
    result.update({"1P Mode: Complete": LocData(i, "1P Mode")})

    i = 2000
    for diff in range(max_difficulty):
        for loc in get_story_locations_for_difficulty(diff):
            result.update({loc: LocData(i, "Story Mode " + difficulties[diff])})
            i += 1
    result.update({"Story Mode: Complete": LocData(i, "Story Mode")})

    i = 3000
    for diff in range(max_difficulty):
        for loc in get_bonus2_locations_for_difficulty(diff):
            result.update({loc: LocData(i, "Bonus2 Mode " + difficulties[diff])})
            i += 1
    result.update({"Bonus2 Mode: Complete": LocData(i, "Bonus2 Mode")})

    i = 4000
    for mode in attack_modes:
        for loc in get_attack_locations(mode):
            result.update({loc: LocData(i, mode)})
            i += 1
            result.update({mode + ": Complete": LocData(i, mode)})
            i += 1

    i = 5000
    for loc in get_stardust_unlocks():
        result.update({loc: LocData(i, "Unlock")})
        i += 1
    return result

def get_location_dict() -> Dict[str, int | None]:
    location_table = generate_location_table()
    names = {name: data.ap_code for name, data in location_table.items()}
    return names
