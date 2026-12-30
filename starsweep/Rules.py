from BaseClasses import LocationProgressType
from rule_builder.rules import Has, HasAll
from typing import List, TYPE_CHECKING
from .Locations import (
    get_1p_locations_for_difficulty,
    get_story_locations_for_difficulty,
    get_bonus2_locations_for_difficulty)
from .Options import AttackModeSetting
from .Shared import *

# from Utils import visualize_regions

if TYPE_CHECKING:
    from . import StarSweepWorld

# Calculate win condition
def required_items(require_attack_modes: bool) -> List[str]:
    result = ["Completed 1P Mode", "Completed Story Mode", "Completed Bonus2 Mode"]

    if require_attack_modes:
        for a in attack_modes:
            result.append("Completed " + a)

    return result

def set_rules(world: "StarSweepWorld"):
    required_difficulty = int(world.options.RequiredDifficulty)
    attack_modes_included = (
        world.options.AttackModeSetting >= AttackModeSetting.option_included
    )
    require_attack_modes = (
        world.options.AttackModeSetting >= AttackModeSetting.option_required
    )
    require_crowns = (
        world.options.AttackModeSetting == AttackModeSetting.option_require_crowns
    )

    for mode in game_modes:
        if is_progression_mode(mode):
            # Set entrance rules
            entrance = world.get_entrance("Menu -> " + mode)
            world.set_rule(entrance, Has(mode))
            if mode == "Attack Mode":
                for a in attack_modes:
                    entrance = world.get_entrance("Attack Mode -> " + a)
                    world.set_rule(entrance, Has(a))
            else:
                for i in range(len(difficulties) - 1):
                    entrance = world.get_entrance(mode + " -> " + difficulties[i + 1])
                    world.set_rule(entrance, Has("Progressive Difficulty", i+1))

                # Forbid completion without required difficulty
                if required_difficulty > 0:
                    loc = world.get_location(mode + ": Complete")
                    world.set_rule(loc, Has("Progressive Difficulty", required_difficulty))

    # Exclude locations above the required difficulty
    if required_difficulty < len(difficulties) - 1:
        for i in range(required_difficulty + 1, len(difficulties)):
            for loc in get_1p_locations_for_difficulty(i):
                location = world.get_location(loc)
                location.progress_type = LocationProgressType.EXCLUDED

            for loc in get_story_locations_for_difficulty(i):
                location = world.get_location(loc)
                location.progress_type = LocationProgressType.EXCLUDED

            for loc in get_bonus2_locations_for_difficulty(i):
                location = world.get_location(loc)
                location.progress_type = LocationProgressType.EXCLUDED

    # Exclude attack modes if not included
    if not require_crowns:
        lower = 3
        if not attack_modes_included:
            lower = 0
        for mode in attack_modes:
            for i in range(lower, len(medals)):
                location = world.get_location(mode + ": " + medals[i])
                location.progress_type = LocationProgressType.EXCLUDED

    # Set win condition
    required = required_items(require_attack_modes)
    world.set_completion_rule(HasAll(*required))

    # confirm all regions are connected
    # visualize_regions(
    #    world.get_region("Menu"), "starsweep.puml",
    #    show_entrance_names=True,
    #    show_entrance_rules=True
    # )
