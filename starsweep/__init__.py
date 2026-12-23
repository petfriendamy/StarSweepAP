from BaseClasses import MultiWorld, Item, Tutorial
from Options import Option
from worlds.AutoWorld import World, CollectionState, WebWorld
from typing import Dict

from .Client import StarSweepClient
from .Locations import get_location_dict, get_total_locations
from .Items import create_item, create_item_pool, create_item_table
from .Options import StarSweepOptions, starsweep_option_groups
from .Regions import create_regions
from .Rules import set_rules
from .Shared import game_modes, attack_modes, get_starting_mode, get_starting_attack_mode

class StarSweepWeb(WebWorld):
    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up Puzzle Star Sweep for Archipelago. "
        "This guide covers single-player, multiworld, and related software.",
        "English",
        "setup_en.md",
        "setup/en",
        ["petfriendamy"]
    )]
    option_groups = starsweep_option_groups

class StarSweepWorld(World):
    game = "Puzzle Star Sweep"
    item_name_to_id = {name: data.ap_code for name, data in create_item_table().items()}
    location_name_to_id = get_location_dict()
    options_dataclass = StarSweepOptions
    options = StarSweepOptions
    web = StarSweepWeb()

    def __init__(self, multiworld: "MultiWorld", player: int):
        super().__init__(multiworld, player)

    def generate_early(self):
        self.multiworld.push_precollected(self.create_item(get_starting_mode(self)))

        if bool(self.options.Attacksanity):
            self.multiworld.push_precollected(self.create_item(get_starting_attack_mode(self)))
        else:
            for mode in attack_modes:
                self.multiworld.push_precollected(self.create_item(mode))

    def create_regions(self):
        create_regions(self)

    def create_items(self):
        self.multiworld.itempool += create_item_pool(self)

    def create_item(self, name: str) -> Item:
        return create_item(self, name)

    def set_rules(self):
        set_rules(self)

    def fill_slot_data(self) -> Dict[str, object]:
        slot_data: Dict[str, object] = {
            "options": {
                "RequiredDifficulty": self.options.RequiredDifficulty.value,
                "UnlockLowerDifficultyChecks": self.options.UnlockLowerDifficultyChecks.value,
                "RequireAttackModes": self.options.RequireAttackModes.value,
                "IncludeCrownScores": self.options.IncludeCrownScores.value,
                "RandomStartingCharacter": self.options.RandomStartingCharacter.value,
                "CreditsSong": self.options.CreditsSong.value
            },
            "Seed": self.multiworld.seed_name,
            "Slot": self.multiworld.player_name[self.player],
            "TotalLocations": get_total_locations(True)
        }
        return slot_data

    def collect(self, state: "CollectionState", item: "Item") -> bool:
        return super().collect(state, item)

    def remove(self, state: "CollectionState", item: "Item") -> bool:
        return super().remove(state, item)
