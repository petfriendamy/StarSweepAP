from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from . import StarSweepWorld

def get_starting_mode(world: "StarSweepWorld") -> str:
    mode = int(world.options.StartingMode)
    if mode == 1:
        return "1P Mode"
    elif mode == 2:
        return "Story Mode"
    elif mode == 3:
        return "Attack Mode"
    elif mode == 4:
        return "Bonus2 Mode"
    else:
        return "(invalid)"

def get_starting_attack_mode(world: "StarSweepWorld") -> str:
    mode = int(world.options.StartingAttackMode)
    if mode > 0 and mode <= len(attack_modes):
        return attack_modes[mode - 1]
    else:
        return "(invalid)"

def is_progression_mode(mode: str) -> bool:
    if mode == "VS Mode" or mode == "Bonus1 Mode":
        return False
    else:
        return True

game_modes = [
    "1P Mode",
    "Story Mode",
    "VS Mode",
    "Attack Mode",
    "Bonus1 Mode",
    "Bonus2 Mode"
]

attack_modes = [
    "Links Attack",
    "Combo Attack",
    "Obstacle Attack",
    "Score Attack",
    "5 Links Attack",
    "Time Attack"
]

difficulties = [
    "Easy",
    "Normal",
    "Hard",
    "Very Hard"
]

boss_count_1p = 4

boss_levels_1p = [6, 16, 26]

story_characters = [
    "Mint",
    "Funger",
    "Rio",
    "Po",
    "Ken",
    "Domingo",
    "Rank",
    "B-1",
    "Dr. J"
]

bonus_characters = [
    "Blue Alien",
    "Orange Alien",
    "Green Alien",
    "White Alien",
    "Pink Alien",
    "Silver Alien",
    "Gold Alien",
    "Demonic Alien",
    "Dr. J"
]

medals = [
    "Bronze",
    "Silver",
    "Gold",
    "Crown"
]

attack_mode_scores = [
    [3, 5, 7, 10], # Links Attack
    [4, 6, 8, 16], # Combo Attack
    [60, 90, 120, 180], # Obstacle Attack
    [10000, 20000, 30000, 60000], # Score Attack
    [50, 35, 20, 10], # 5 Links Attack
    [40, 30, 20, 13], # Time Attack
]

stardust_unlocks = {
    100: "Bonus1 Mode",
    200: "B-1 in VS Mode",
    300: "Dr. J in VS Mode",
    500: "Stardust Info",
    1000: "Selectable Character",
    1500: "Practice Mode Link Count",
    10000: "Title Screen Easter Egg"
}

stardust_unlock_levels = [100, 200, 300, 500, 1000, 1500, 2000, 10000]

def get_unlock_level(unlock: str) -> int:
    for u in stardust_unlocks.keys():
        if unlock == stardust_unlocks[u]:
            return u
    return 0