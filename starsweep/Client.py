import logging
from typing import List, TYPE_CHECKING
from random import randrange
from NetUtils import ClientStatus
import worlds._bizhawk as bizhawk
from worlds._bizhawk.client import BizHawkClient

from .Options import AttackModeSetting

logger = logging.getLogger("Client")

from .Locations import (
    generate_location_table,
    get_1p_location_name,
    get_story_location_name,
    get_bonus2_location_name,
    get_stardust_location)
from .Shared import *

# Stardust position
stardust_pos = 0x91C8C
earned_stardust_pos = 0x92502

# Dim modes on the main menu based on which ones you have
main_menu_visual_locks = [
    0x4413C, 0x442D4, 0x44470, 0x4460C, 0x447CC, 0x449A0
]

# Main menu selection functions
main_menu_selection_functions = [
    0x43F40, 0x43F5C, 0x43F78, 0x43F88, 0x43FB4, 0x43FD8
]

# Main menu jump command that disables selection
main_menu_jump_command = bytes([0xFB, 0xF, 1, 8, 0, 0, 0, 0])

# Attack menu text positions and lengths
attack_menu_text_data = [
    # Links Attack
    [
        {
            "pos": 0x12770,
            "length": 24
        },
        {
            "pos": 0x12788,
            "length": 24
        },
        {
            "pos": 0x127A0,
            "length": 20
        },
        {
            "pos": 0x921B0,
            "length": 8
        }
    ],
    # Combo Attack
    [
        {
            "pos": 0x127B4,
            "length": 20
        },
        {
            "pos": 0x127C8,
            "length": 24
        },
        {
            "pos": 0x127E0,
            "length": 24
        }
    ],
    # Obstacle Attack
    [
        {
            "pos": 0x127F8,
            "length": 20
        },
        {
            "pos": 0x1280C,
            "length": 20
        },
        {
            "pos": 0x12820,
            "length": 16
        }
    ],
    # Score Attack
    [
        {
            "pos": 0x12830,
            "length": 20
        },
        {
            "pos": 0x12844,
            "length": 20
        },
        {
            "pos": 0x12858,
            "length": 20
        }
    ],
    # 5 Links Attack
    [
        {
            "pos": 0x1286C,
            "length": 20
        },
        {
            "pos": 0x12880,
            "length": 24
        },
        {
            "pos": 0x12898,
            "length": 24
        }
    ],
    # Time Attack
    [
        {
            "pos": 0x128B0,
            "length": 16
        },
        {
            "pos": 0x128C0,
            "length": 24
        },
        {
            "pos": 0x128d8,
            "length": 24
        }
    ]
]

# Attack menu selection functions
attack_menu_selection_functions = [
    0x475CC, 0x475DC, 0x475EC, 0x475FC, 0x4760C, 0x4761C
]

# Attack menu jump command that disables selection
attack_menu_jump_command = bytes([0x8B, 0x1D, 1, 8, 0, 0, 0, 0])

# Stardust locks for bonus modes
bonus_locks = [
    0x43FA8, 0x43FD0, 0x447A0, 0x44978
]

# Currently selected difficulty for all three game modes
selected_difficulties = [
    0x92182, 0x9219C, 0x921AA
]

# Difficulty change functions
difficulty_change_pos = [
    0x451E8, 0x45C08, 0x4664C
]

# Modified script for changing difficulty
# (Allows us to change the max value)
def difficulty_change_script(mode: int) -> bytes:
    # Variable offsets
    b = (selected_difficulties[mode] - 0x91BBC).to_bytes(2, "little")
    func_offset = [b[0], b[1]]

    # Jump offsets
    jump_offsets = [
        [0x92, 0x14],
        [0x19, 0x17],
        [0xAB, 0x19]
    ]

    # Extra padding for certain modes
    padding = [1, 0, 5]
    beq = 0xD
    if padding[mode] > 0:
        beq += 1
    offset = 0xC + padding[mode]

    # Script
    numbers = func_offset.copy() + [
        0x84, 0x97, 0, 0, 0, 0,
        7, 0, 0x22, 0x16, 0, 0, 0, 0,
        0, 0, 0x82, 0x2C, beq, 0, 0x40, 0x10,
        0, 0, 0, 0, 1, 0, 0x82, 0x24
    ] + jump_offsets[mode].copy() + [
        1, 8, 0, 0, 0, 0,
        0xFF, 0xFF, 2, 0x24, offset, 0, 0x22, 0x16
    ]
    if padding[mode] > 0:
        numbers += [0,0,0,0]
    numbers += [
        0, 0, 3, 0x24, 0x2B, 0x10, 0x64, 0,
        7, 0, 0x40, 0x10, 0, 0, 0, 0,
        0xFF, 0xFF, 0x82, 0x24
    ] + jump_offsets[mode].copy() + [
        1, 8, 0, 0, 0, 0, 0, 0, 2, 0x24
    ] + jump_offsets[mode].copy() + [
        1, 8, 0, 0, 0, 0,
        0, 0, 2, 0x24
    ] + func_offset.copy() + [ 0x82, 0xA7 ]

    # Fill empty space
    if padding[mode] > 1:
        for i in range(padding[mode] - 1):
            numbers += [0,0,0,0]

    return bytes(numbers)

# Gets the positions of max difficulty values
def difficulty_get_max_offsets(mode: int) -> List[int]:
    last = 88
    if mode != 1:
        last += 4
    return [
        difficulty_change_pos[mode] + 16,
        difficulty_change_pos[mode] + last
    ]

# Stardust unlock data
stardust_unlock_data = {
    200: {
        "pos": [0x412C4],
        "code": [1, 0, 2, 0x24]
    },
    300: {
        "pos": [0x412E8],
        "code": [1, 0, 2, 0x24]
    },
    500: {
        "pos": [0x4ADCC],
        "code": [1, 0, 3, 0x24, 0x1A, 0, 0x60, 0x14]
    },
    1000: {
        "pos": [0x49B4C],
        "code": [1, 0, 5, 0x24]
    },
    1500: {
        "pos": [0x170B4, 0x22EC4, 0x25980],
        "code": [1, 0, 2, 0x24]
    },
    10000:  {
        "pos": [0x3E84C],
        "code": [1, 0, 2, 0x24]
    }
}

if TYPE_CHECKING:
    from worlds._bizhawk.context import BizHawkClientContext

class StarSweepClient(BizHawkClient):
    game = "Puzzle Star Sweep"
    system = "PSX"

    main_menu_functions = []
    attack_menu_functions = []
    attack_menu_text = []

    received = 0
    completed_modes = 0
    completion_items = []
    stardust_key = ""
    stardust_received_key = ""
    stardust_received = 0
    got_stardust = False
    max_difficulty = 0
    has_b1 = False
    has_drj = False

    options = {
        "RequiredDifficulty": 0,
        "UnlockLowerDifficultyChecks": False,
        "AttackModeSetting": 0,
        "RandomStartingCharacter": False,
        "CreditsSong": False
    }
    applied_patch = False
    initialized_server = False

    location_table = generate_location_table()

    async def validate_rom(self, ctx: "BizHawkClientContext") -> bool:
        try:
            agetec = ((await bizhawk.read(ctx.bizhawk_ctx,
                [(0x11E3D, 6, "MainRAM")]))[0]).decode("ascii")
            if agetec != "AGETEC":
                return False
        except bizhawk.RequestFailedError:
            return False

        ctx.game = self.game
        ctx.items_handling = 0b111
        return True

    async def game_watcher(self, ctx: "BizHawkClientContext") -> None:
        try:
            # Handle the location locks
            if not self.applied_patch:
                location_locks = []
                for i in range(6):
                    # Get the existing functions
                    data = (await bizhawk.read(
                        ctx.bizhawk_ctx,
                        [(
                            main_menu_selection_functions[i],
                            16,
                            "MainRAM"
                        )]
                    ))[0]
                    self.main_menu_functions.append(data)

                    data = (await bizhawk.read(
                        ctx.bizhawk_ctx,
                        [(
                            attack_menu_selection_functions[i],
                            16,
                            "MainRAM"
                        )]
                    ))[0]
                    self.attack_menu_functions.append(data)

                    # Replace them with locks
                    location_locks += [
                        # Main menu locks
                        (
                            main_menu_selection_functions[i],
                            main_menu_jump_command,
                            "MainRAM"
                        ),
                        # Attack menu locks
                        (
                            attack_menu_selection_functions[i],
                            attack_menu_jump_command,
                            "MainRAM"
                        ),
                        # Main menu visual locks
                        (
                            main_menu_visual_locks[i],
                            bytes([64]),
                            "MainRAM"
                        )
                    ]

                    # Replace the attack mode text
                    strings = []
                    for j in range(len(attack_menu_text_data[i])):
                        # Get the existing strings
                        data = (await bizhawk.read(
                            ctx.bizhawk_ctx,
                            [(
                                attack_menu_text_data[i][j]["pos"],
                                attack_menu_text_data[i][j]["length"],
                                "MainRAM"
                            )]
                        ))[0]
                        strings.append(data)

                        # Replace them with custom text
                        new_text = " "
                        if j == 0:
                            new_text = "       LOCKED"
                        elif j == 1:
                            new_text = " THIS MODE IS"
                        elif j == 2:
                            new_text = " STILL LOCKED."

                        encoded = new_text.encode("ascii") + bytes([0])

                        location_locks += [(
                            attack_menu_text_data[i][j]["pos"],
                            encoded,
                            "MainRAM"
                        )]
                    self.attack_menu_text.append(strings)

                # Remove the existing locks from bonus modes
                for lock in bonus_locks:
                    location_locks += [
                        (lock, (0).to_bytes(2), "MainRAM")
                    ]

                # Update difficulty selection
                for i in range(3):
                    location_locks += [
                        # Selected difficulty
                        (
                            selected_difficulties[i],
                            (0).to_bytes(2),
                            "MainRAM"
                        ),
                        # Selection script
                        (
                            difficulty_change_pos[i],
                            difficulty_change_script(i),
                            "MainRAM"
                        )
                    ]

                # Update stardust unlocks
                for u in stardust_unlock_data.keys():
                    for pos in stardust_unlock_data[u]["pos"]:
                        location_locks += [(
                            pos,
                            bytes(stardust_unlock_data[u]["code"]),
                            "MainRAM"
                        )]

                await bizhawk.write(ctx.bizhawk_ctx, location_locks)
                self.applied_patch = True
                logger.info("Applied patch successfully!\nWaiting to connect to server...")
                return

            # Check if the server is connected
            if (ctx.server is None or ctx.server.socket.closed or
                    ctx.slot_data is None or ctx.auth is None):
                return

            # Get options from the server
            if not self.initialized_server:
                message = "Connected to server!\n\nOptions:\n"
                for option in self.options.keys():
                    message += f"{option}: "
                    if option == "RequiredDifficulty":
                        self.options[option] = int(ctx.slot_data["options"][option])
                        message += difficulties[self.options[option]]
                    elif option == "AttackModeSetting":
                        self.options[option] = int(ctx.slot_data["options"][option])
                        if self.options[option] == 0:
                            message += "Excluded"
                        elif self.options[option] == 1:
                            message += "Included"
                        elif self.options[option] == 2:
                            message += "Required"
                        else:
                            message += "Require Crowns"
                    elif option == "CreditsSong":
                        self.options[option] = int(ctx.slot_data["options"][option])
                        if self.options[option] == 0:
                            message += "Original"
                        else:
                            message += "Japanese"
                    else:
                        self.options[option] = bool(ctx.slot_data["options"][option])
                        if self.options[option]:
                            message += "True"
                        else:
                            message += "False"
                    message += "\n"
                logger.info(message)

                # Get the list of completion items
                for mode in game_modes:
                    if is_progression_mode(mode) and mode != "Attack Mode":
                        self.completion_items.append("Completed " + mode)
                if self.options["AttackModeSetting"] >= AttackModeSetting.option_required:
                    for mode in attack_modes:
                        self.completion_items.append("Completed " + mode)

                # Set keys for current stardust
                self.stardust_key = f"starsweep_current_stardust_{ctx.team}_{ctx.slot}"
                self.stardust_received_key = f"starsweep_received_stardust_{ctx.team}_{ctx.slot}"
                await ctx.send_msgs([{
                    "cmd": "Get", "keys": [self.stardust_key]
                }])

                # Apply cosmetic settings
                pending_cosmetics = []
                if self.options["RandomStartingCharacter"]:
                    pending_cosmetics += [(
                        0x91C9C,
                        randrange(10).to_bytes(2, "little"),
                        "MainRAM"
                    )]

                if self.options["CreditsSong"] > 0:
                    pending_cosmetics += [(
                        0x30EC8,
                        (0x15).to_bytes(2, "little"),
                        "MainRAM"
                    )]

                if len(pending_cosmetics) > 0:
                    await bizhawk.write(ctx.bizhawk_ctx, pending_cosmetics)

                self.initialized_server = True
                return

            pending_locations = []
            pending_items = []
            required_difficulty = self.options["RequiredDifficulty"]
            unlock_lower = self.options["UnlockLowerDifficultyChecks"]
            require_attack_modes = (
                self.options["AttackModeSetting"] >= AttackModeSetting.option_required
            )
            require_crowns = (
                self.options["AttackModeSetting"] == AttackModeSetting.option_require_crowns
            )
            pending_difficulty = 0
            pending_stardust = 0
            skipped_stardust = 0

            # Get current game mode
            data = (await bizhawk.read(
                ctx.bizhawk_ctx,
                [(0x91C04, 4, "MainRAM")]
            ))[0]
            game_mode = int.from_bytes(data, "little")

            if game_mode in [1, 2, 100]:
                # Get current game state
                data = (await bizhawk.read(
                    ctx.bizhawk_ctx,
                    [(0x923B0, 4, "MainRAM")]
                ))[0]
                game_state = int.from_bytes(data, "little")

                if game_mode == 100 and game_state == 103: # Attack Mode
                    # Get current Attack Mode
                    data = (await bizhawk.read(
                        ctx.bizhawk_ctx,
                        [(0x92336, 2, "MainRAM")]
                    ))[0]
                    attack_mode = int.from_bytes(data, "little")
                    byte_count = 2
                    time_multiplier = False
                    less_than = False

                    if attack_mode == 0: # Links Attack
                        memory_location = 0x924A0

                    elif attack_mode == 1: # Combo Attack
                        memory_location = 0x92330

                    elif attack_mode == 2: # Obstacle Attack
                        memory_location = 0x91BE8
                        time_multiplier = True

                    elif attack_mode == 3: # Score Attack
                        memory_location = 0x923A8
                        byte_count = 4

                    else: # 5 Links Attack/Time Attack
                        memory_location = 0x91BE8
                        time_multiplier = True
                        less_than = True

                    # Get the final score
                    data = (await bizhawk.read(
                        ctx.bizhawk_ctx,
                        [(memory_location, byte_count, "MainRAM")]
                    ))[0]
                    score = int.from_bytes(data, "little")

                    # Check if player hit the target score for each medal
                    for i in range(len(medals)):
                        target_score = attack_mode_scores[attack_mode][i]
                        if time_multiplier:
                            target_score *= 10

                        code = self.location_table[
                            attack_modes[attack_mode] + ": " + medals[i]
                        ].ap_code

                        if not self.location_is_checked(code, ctx):
                            hit_target = False
                            if less_than:
                                if score <= target_score:
                                    pending_locations.append(code)
                                    hit_target = True
                            else:
                                if score >= target_score:
                                    pending_locations.append(code)
                                    hit_target = True

                            # If Require Attack Modes is enabled, send completion flag
                            if hit_target and require_attack_modes:
                                finished = False
                                if require_crowns:
                                    if medals[i] == "Crown":
                                        finished = True
                                elif medals[i] == "Gold":
                                    finished = True

                                if finished and not self.location_is_checked(code, ctx):
                                    code = self.location_table[
                                        attack_modes[attack_mode] + ": Complete"
                                    ].ap_code
                                    pending_locations.append(code)

                else: # other modes
                    # Get sub mode
                    data = (await bizhawk.read(
                        ctx.bizhawk_ctx,
                        [(0x923E0, 2, "MainRAM")]
                    ))[0]
                    sub_mode = int.from_bytes(data, "little")

                    if game_mode == sub_mode:
                        if game_mode == 1: # 1P Mode
                            # Get difficulty
                            data = (await bizhawk.read(
                                ctx.bizhawk_ctx,
                                [(0x91C90, 2, "MainRAM")]
                            ))[0]
                            difficulty = int.from_bytes(data, "little")
                            lower = difficulty
                            if unlock_lower:
                                lower = 0

                            if game_state == 19: # beat last boss
                                mode_complete = False
                                for i in range(lower, difficulty + 1):
                                    code = self.location_table[
                                        get_1p_location_name(boss_count_1p, i)
                                    ].ap_code
                                    if not self.location_is_checked(code, ctx):
                                        pending_locations.append(code)

                                        # If this is the required difficulty, send a completion flag
                                        if difficulty >= required_difficulty:
                                            code = self.location_table[
                                                "1P Mode: Complete"
                                            ].ap_code
                                            if not (self.location_is_checked(code, ctx) or mode_complete):
                                                pending_locations.append(code)
                                                mode_complete = True

                            else:
                                # Get starting level
                                data = (await bizhawk.read(
                                    ctx.bizhawk_ctx,
                                    [(0x91C84, 2, "MainRAM")]
                                ))[0]
                                starting_level = int.from_bytes(data, "little")

                                # Get current level
                                data = (await bizhawk.read(
                                    ctx.bizhawk_ctx,
                                    [(0x9240A, 2, "MainRAM")]
                                ))[0]
                                current_level = int.from_bytes(data, "little")

                                # Check if the player has beaten a boss
                                if starting_level < current_level:
                                    for i in range(len(boss_levels_1p)):
                                        if current_level >= boss_levels_1p[i]:
                                            for j in range(lower, difficulty + 1):
                                                code = self.location_table[
                                                    get_1p_location_name(i + 1, j)
                                                ].ap_code
                                                if not self.location_is_checked(code, ctx):
                                                    pending_locations.append(code)

                        elif game_state == 7: # Story/Bonus2 Mode
                            # Get difficulty
                            data = (await bizhawk.read(
                                ctx.bizhawk_ctx,
                                [(0x91C92, 2, "MainRAM")]
                            ))[0]
                            difficulty = int.from_bytes(data, "little")
                            lower = difficulty
                            if unlock_lower:
                                lower = 0

                            # Get opponent
                            data = (await bizhawk.read(
                                ctx.bizhawk_ctx,
                                [(0x923FA, 2, "MainRAM")]
                            ))[0]
                            opponent = int.from_bytes(data, "little") - 1

                            # Get match count (rarely used setting)
                            data = (await bizhawk.read(
                                ctx.bizhawk_ctx,
                                [(0x91C94, 2, "MainRAM")]
                            ))[0]
                            match_count = int.from_bytes(data, "little")

                            # Get win count
                            data = (await bizhawk.read(
                                ctx.bizhawk_ctx,
                                [(0x91C5C, 2, "MainRAM")]
                            ))[0]
                            win_count = int.from_bytes(data, "little")

                            # Finally, get bonus2 flag
                            data = (await bizhawk.read(
                                ctx.bizhawk_ctx,
                                [(0x91C88, 2, "MainRAM")]
                            ))[0]
                            is_bonus2_mode = int.from_bytes(data, "little")

                            # Get the corresponding location flag(s)
                            mode_complete = False
                            for i in range(lower, difficulty + 1):
                                if is_bonus2_mode > 0:
                                    code = self.location_table[
                                        get_bonus2_location_name(opponent, i)
                                    ].ap_code
                                else:
                                    code = self.location_table[
                                        get_story_location_name(opponent, i)
                                    ].ap_code

                                # Check if the current opponent has been beaten
                                if win_count >= match_count and not self.location_is_checked(code, ctx):
                                    pending_locations.append(code)

                                    # If this is the required difficulty, send a completion flag
                                    if opponent == len(story_characters) - 1 and i >= required_difficulty:
                                        if is_bonus2_mode > 0:
                                            code = self.location_table[
                                                "Bonus2 Mode: Complete"
                                            ].ap_code
                                        else:
                                            code = self.location_table[
                                                "Story Mode: Complete"
                                            ].ap_code

                                        if not (self.location_is_checked(code, ctx) or mode_complete):
                                            pending_locations.append(code)
                                            mode_complete = True

            # Get stardust
            data = (await bizhawk.read(
                ctx.bizhawk_ctx,
                [(stardust_pos, 4, "MainRAM")]
            ))[0]
            stardust = int.from_bytes(data, "little")

            # Get stardust amount from the server
            stored = ctx.stored_data.get(self.stardust_key, 0)
            stardust_from_server = 0
            if stored is not None:
                stardust_from_server = int(stored)

            # Sync stardust amount with server
            if not self.got_stardust:
                stored = ctx.stored_data.get(self.stardust_received_key, 0)
                if stored is not None:
                    self.stardust_received = int(stored)
                    skipped_stardust = int(stored)

                pending_items += [(
                    stardust_pos,
                    stardust_from_server.to_bytes(4, "little"),
                    "MainRAM"
                )]
                self.got_stardust = True

            # Update stardust amount on server
            elif stardust > stardust_from_server:
                await ctx.send_msgs([{
                    "cmd": "Set",
                    "key": self.stardust_key,
                    "default": 0,
                    "want_reply": False,
                    "operations": [{"operation": "replace", "value": stardust}],
                }])

            for level in stardust_unlock_levels:
                code = self.location_table[
                    get_stardust_location(level)
                ].ap_code
                if stardust >= level and not self.location_is_checked(code, ctx):
                    pending_locations.append(code)

            # Send pending location checks
            if len(pending_locations) > 0:
                await ctx.send_msgs([{
                    "cmd": "LocationChecks",
                    "locations": pending_locations
                }])

            # Check for received items
            if len(ctx.items_received) > self.received:
                start = self.received
                for i in range(start, len(ctx.items_received)):
                    item = ctx.items_received[i]
                    item_name = ctx.item_names.lookup_in_slot(item.item, ctx.slot)

                    # Game mode location locks
                    if item_name in game_modes:
                        pos = game_modes.index(item_name)
                        pending_items += [
                            (
                                main_menu_selection_functions[pos],
                                self.main_menu_functions[pos],
                                "MainRAM"
                            ),
                            (
                                main_menu_visual_locks[pos],
                                bytes([128]),
                                "MainRAM"
                            )
                        ]
                        self.received += 1

                    # Attack modes
                    elif item_name in attack_modes:
                        pos = attack_modes.index(item_name)
                        pending_items += [(
                            attack_menu_selection_functions[pos],
                            self.attack_menu_functions[pos],
                            "MainRAM"
                        )]
                        for j in range(len(attack_menu_text_data[pos])):
                            pending_items += [(
                                attack_menu_text_data[pos][j]["pos"],
                                self.attack_menu_text[pos][j],
                                "MainRAM"
                            )]
                        self.received += 1

                    # Progressive difficulty
                    elif item_name == "Progressive Difficulty":
                        pending_difficulty += 1
                        self.received += 1

                    # Stardust unlocks
                    elif item_name in stardust_unlocks.values():
                        level = get_unlock_level(item_name)
                        b = (0).to_bytes(2, "little")

                        if level in stardust_unlock_data.keys():
                            # B-1 and Dr.J need special handling because
                            # Dr.J doesn't work right without B-1
                            add_drj = False
                            if level == 200:
                                self.has_b1 = True
                                add_drj = self.has_drj
                            if level == 300:
                                self.has_drj = True
                                add_drj = self.has_b1
                            else:
                                for pos in stardust_unlock_data[level]["pos"]:
                                    pending_items += [(pos, b, "MainRAM")]
                            if add_drj:
                                pos = stardust_unlock_data[300]["pos"][0]
                                pending_items += [(pos, b, "MainRAM")]

                        self.received += 1

                    # Stardust
                    elif item_name.endswith("Stardust"):
                        n = item_name.split(' ')
                        if n[0].isdigit():
                            amount = int(n[0])
                            if skipped_stardust > 0:
                                skipped_stardust = max(0, skipped_stardust - amount)
                            else:
                                pending_stardust += amount
                                self.stardust_received += amount
                        self.received += 1

                    # Completion checks
                    elif item_name in self.completion_items:
                        self.completed_modes += 1
                        self.received += 1

            # Update the max difficulty
            if pending_difficulty > 0:
                self.max_difficulty += pending_difficulty
                b = min(self.max_difficulty, 3).to_bytes(2, "little")
                for i in range(3):
                    # Max selectable difficulty
                    for pos in difficulty_get_max_offsets(i):
                        pending_items += [(pos, b, "MainRAM")]

            # Update stardust
            if pending_stardust > 0:
                # Check for pending stardust on the main menu
                # This will play the animation of stardust counting up
                data = (await bizhawk.read(
                    ctx.bizhawk_ctx,
                    [(0x924F0, 2, "MainRAM")]
                ))[0]
                animation_cycle = int.from_bytes(data, "little")

                if (game_mode == 0 or game_mode == 12) and animation_cycle == 10:
                    data = (await bizhawk.read(
                        ctx.bizhawk_ctx,
                        [(earned_stardust_pos, 2, "MainRAM")]
                    ))[0]
                    earned_stardust = int.from_bytes(data, "little")
                    pending_stardust += earned_stardust
                    pending_items += [(
                        earned_stardust_pos,
                        pending_stardust.to_bytes(2, "little"),
                        "MainRAM"
                    )]

                # If we're not in the main menu, just quietly update stardust
                else:
                    pending_stardust += stardust
                    pending_items += [(
                        stardust_pos,
                        pending_stardust.to_bytes(4, "little"),
                        "MainRAM"
                    )]

                # Update received stardust
                await ctx.send_msgs([
                    {
                        "cmd": "Set",
                        "key": self.stardust_received_key,
                        "default": 0,
                        "want_reply": False,
                        "operations": [
                            {"operation": "replace", "value": self.stardust_received}
                        ],
                    }
                ])

            # Send pending items
            if len(pending_items) > 0:
                await bizhawk.write(ctx.bizhawk_ctx, pending_items)

            # Check for completion
            if self.completed_modes >= len(self.completion_items) and not ctx.finished_game:
                await ctx.send_msgs([{
                    "cmd": "StatusUpdate",
                    "status": ClientStatus.CLIENT_GOAL
                }])

        except bizhawk.RequestFailedError:
            pass

    @staticmethod
    def location_is_checked(code: int | None, ctx: "BizHawkClientContext"):
        return code in ctx.checked_locations
