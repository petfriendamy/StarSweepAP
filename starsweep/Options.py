from dataclasses import dataclass
from worlds.AutoWorld import PerGameCommonOptions
from Options import Choice, Toggle, OptionGroup

class StartingMode(Choice):
    """
    This determines which game mode is unlocked at the start of the randomizer.
    Story Mode by default.
    """
    display_name = "Starting Mode"
    option_1p_mode = 1
    option_story_mode = 2
    option_attack_mode = 3
    option_bonus2_mode = 4
    default = 2

class Attacksanity(Toggle):
    """
    This determines if attack modes are shuffled in the randomizer along with
    the other modes. Off by default.
    """
    display_name = "Attacksanity"
    default = False

class StartingAttackMode(Choice):
    """
    This determines which attack mode is unlocked at the start of the randomizer,
    if attacksanity is enabled. Links Mode by default.
    """
    display_name = "Starting Attack Mode"
    option_links_attack = 1
    option_combo_attack = 2
    option_obstacle_attack = 3
    option_score_attack = 4
    option_5links_attack = 5
    option_time_attack = 6
    default = option_links_attack

class RequiredDifficulty(Choice):
    """
    This determines what the highest required difficulty to complete the
    randomizer is. Default is Hard.
    """
    display_name = "Required Difficulty"
    option_easy = 0
    option_normal = 1
    option_hard = 2
    option_veryhard = 3
    default = option_hard

class UnlockLowerDifficultyChecks(Toggle):
    """
    This determines whether or not to unlock lower difficulty level checks at
    the same time as unlocking the higher ones (e.g. completing story mode on
    normal difficulty will also unlock easy difficulty items). On by default.
    """
    display_name = "Unlock Lower Difficulty Checks"
    default = True

class AttackModeSetting(Choice):
    """
    This determines how to handle Attack Modes, with the following options:
    Excluded: No progression items will be included in the Attack Modes.
    Included: Progression items may be found in Attack Modes. (Default)
    Required: You must complete all six Attack Modes to complete the randomizer.
    Require Crowns: You must get crown scores in all six Attack Modes.
    """
    display_name = "Attack Mode Setting"
    option_excluded = 0
    option_included = 1
    option_required = 2
    option_require_crowns = 3
    default = option_included

class IncludeStardustUnlocks(Toggle):
    """
    This determines whether or not to include the stardust unlocks as checks.
    Does not affect Bonus2 Mode. Off by default.
    """
    display_name = "Include Stardust Unlocks"
    default = False

class IncludeTitleScreenEasterEgg(Toggle):
    """
    This determines whether or not to include the 10,000 stardust title screen
    easter egg as a check. Only applies if Include Stardust Unlocks is enabled.
    Off by default.
    """
    display_name = "Include Title Screen Easter Egg"
    default = False

class RandomStartingCharacter(Toggle):
    """
    Start the game with a random character for 1P and Attack Modes.
    """
    display_name = "Random Starting Character"
    default = False

class CreditsSong(Choice):
    """
    Option to re-enable the Japanese credits theme (Arittake SMILE).
    """
    display_name = "Credits Song"
    option_normal = 0
    option_japanese = 1
    default = option_normal

@dataclass
class StarSweepOptions(PerGameCommonOptions):
    StartingMode:                   StartingMode
    Attacksanity:                   Attacksanity
    StartingAttackMode:             StartingAttackMode
    RequiredDifficulty:             RequiredDifficulty
    UnlockLowerDifficultyChecks:    UnlockLowerDifficultyChecks
    AttackModeSetting:              AttackModeSetting
    IncludeStardustUnlocks:         IncludeStardustUnlocks
    IncludeTitleScreenEasterEgg:    IncludeTitleScreenEasterEgg
    RandomStartingCharacter:        RandomStartingCharacter
    CreditsSong:                    CreditsSong

starsweep_option_groups = [
    OptionGroup("General Options", [
        StartingMode, Attacksanity, StartingAttackMode,
        RequiredDifficulty, UnlockLowerDifficultyChecks
    ]),
    OptionGroup("Additional Checks", [
        AttackModeSetting, IncludeStardustUnlocks, IncludeTitleScreenEasterEgg
    ]),
    OptionGroup("Cosmetic Options", [
        RandomStartingCharacter, CreditsSong
    ])
]
