# Setup Guide for Puzzle Star Sweep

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