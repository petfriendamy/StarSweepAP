# Puzzle Star Sweep Archipelago

This is an Archipelago implementation for the PS1 game, Puzzle Star Sweep!

## Required software

* An NTSC North American Puzzle Star Sweep ROM
  * This randomizer is not compatible with the NTSC-J or PAL versions.
* [BizHawk](https://github.com/TASEmulators/BizHawk/releases/tag) - Tested on 2.11.1
* [Archipelago Client](https://github.com/ArchipelagoMW/Archipelago/releases)
* The APworld for Puzzle Star Sweep (available [here](https://github.com/petfriendamy/StarSweepAP/releases))

## Setup Guide

### YAML setup

* Download and install the latest version of the Archipelago Client from the link above.
* Download `starsweep.apworld` from the StarSweepAP releases page.
* Place `starsweep.apworld` in your `Archipelago/custom_worlds` folder.
* Run `ArchipelagoOptionsCreator.exe` and select Puzzle Star Sweep. Fill out the form to create your YAML file.
* Follow [Archipelago setup instructions](https://archipelago.gg/tutorial/Archipelago/setup_en) for hosting your multiworld.

### Connecting to BizHawk

* Download and install the latest version of BizHawk from the link above.
* Run `EmuHawk.exe` and load Puzzle Star Sweep.
  * I would recommend letting the game load fully before connecting to the client.
* Go to Tools > Lua Console.
* In the Lua Console, select Script > Open Script.
* Navigate to `Archipelago/data/lua/connector_bizhawk_generic.lua` and open this script. Be sure to leave this window open.
* From the Archipelago folder, launch `ArchipelagoBizhawkClient.exe`. Within a few seconds, it should connect to BizHawk and apply the patch.
* Enter the host, slot, and password in the BizHawk Client to connect to the multiworld.
* Enjoy!

## How the randomizer works

At the start of the game, you will only have one game mode unlocked, as decided by your YAML file. You will also only be able to play in easy mode. In order to progress, you will need to find each gameplay mode and progressive difficulty checks.

Checks are available at the following locations:
* Every boss in 1P Mode (per difficulty)
* Every opponent in Story Mode (per difficulty)
* Every opponent in Bonus2 Mode (per difficulty)
* Each medal in Attack Mode
* (Optional) Stardust unlocks

To complete the randomizer, you will need to complete each of the three main gameplay modes (1P Mode, Story Mode, Bonus2 Mode) at the required difficulty, as specified in your YAML file. Optionally, you can also make it so that Attack Mode gold medals (or crowns) are required as well.

## Known issues

* This is my first APworld, so it may be a bit rough around the edges. Proceed with caution!
* This randomizer was tested on a fresh save file. It may interact weirdly with existing save data.
* Unlocks and current stardust count are stored on the Archipelago server and will be re-applied when you reconnect to the server. It currently does not store high scores or anything else.
* Trying to select a locked Attack Mode will cause the menu music to stop playing.
* The "Dr. J in VS Mode" unlock will not apply unless you also have B-1. This is intended, because the game can't properly handle having unlocked Dr. J unlocked without B-1. (Not that there's any reason to play VS Mode in this randomizer anyway...)

## Special Thanks

* Nep - Creator of [APSkeleton](https://github.com/hoppel16/APSkeleton), which was super helpful as a base for creating this APworld.
* The [S2AP](https://github.com/Uroogla/S2AP) devs, which I referenced a lot when figuring out how set up the BizHawk Client. (Try the Spyro 2 Archipelago, it's really good!)

## AI Disclosure

All code here, aside from what was included in APSkeleton, was hand-written by myself. But I did use a local model (running on my own PC) a few times in a desperate attempt to hunt down some very elusive bugs. It mostly gave me the runaround, but was technically slightly helpful.
