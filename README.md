# Asphalt: Urban GT 2 (N-Gage): cheat code and full cheat menu

**Developed by RazvanG** · [github.com/razvang-dev](https://github.com/razvang-dev)

Asphalt 2 for the N-Gage has cheats and debug options that were never announced. This repository has two things:

- **Retail 2.0.194:** the key code that opens the hidden cheat menu. The game stays untouched.
- **Preview 2.0.157:** a patch that puts the hidden cheat menu into the pause menu, with all the debug options.

![Retail main menu with CHEATS, and the full menu in the preview](docs/preview.png)

*Left: the untouched retail game after the key code. The rest: the patched preview.*

**This repository does not contain the game.** For the patch you need your own dump of the preview.

## Contents

1. [Quick start](#quick-start)
2. [Cheats in the retail game](#cheats-in-the-retail-game)
3. [Full menu in the preview](#full-menu-in-the-preview)
4. [Installing the patch](#installing-the-patch)
5. [What was found](#what-was-found)
6. [Why the retail game is not patched](#why-the-retail-game-is-not-patched)
7. [How the patch works](#how-the-patch-works)
8. [What was tested](#what-was-tested)
9. [Technical reference](#technical-reference)
10. [Credits](#credits)

## Quick start

**Retail:** in the main menu, or paused in a race, press **2 2 3 3 6 3 4**. **CHEATS** appears in the menu.

**Preview:**

1. Run `python add_full_cheat_menu.py DUMP.zip`
2. Load the new zip in the emulator.
3. Pause a race and go to **CHEATS**.

In both, left and right choose a cheat and 5 uses it.

## Cheats in the retail game

| Cheat | Main menu | In a race | What it does |
|---|---|---|---|
| Win Race | | yes | Ends the race, you finish 1st |
| Evo: Unlock Championships | yes | yes | Unlocks every championship in Evolution |
| Unlock Arcade | yes | yes | Sets the arcade points to $5,000,000 |
| Evo: Give All Vehicles | yes | yes | Gives you all 59 vehicles in Evolution. Takes a few seconds |
| Evo: Add $10,000 | yes | | Adds $10,000 in Evolution, every time you use it |

- **The code** must be entered again each time the game is started.
- **What you unlock is saved** and stays after the game is closed.
- **Evo: Give All Vehicles** replaces the vehicles you already have in Evolution.
- During a race, CHEATS is the last item in the pause menu. In the main menu it is next to Options.

## Full menu in the preview

The original preview does not show CHEATS, and no key code was found in it. The patch adds CHEATS to the pause menu, with 15 entries in a race. The menu itself and four of its entries were already in the program. The patch adds the other 11 to it:

| Entry | Type | New in the menu | What it does |
|---|---|---|---|
| Win Race | action | | Ends the race, you finish 1st |
| Unlock Championships | action | | Unlocks the championships |
| Unlock Arcade Categories | action | | Sets the arcade points to $5,000,000 |
| Gimme All Cars! | action | | Gives all vehicles. Takes a few seconds |
| Unlock Challenges | on / off | yes | Meant to open the challenges |
| Win All Arcade Categories | action | yes | Marks all 11 arcade categories as won |
| Win All Championships | action | yes | Marks all 62 championships as won |
| Freeze Cars | on / off | yes | The other cars stop driving |
| Show Vehicle Coordinates | on / off | yes | Position of your car, near the bottom of the screen |
| Show FPS | on / off | yes | Speed readouts in the top left corner |
| Camera Front | on / off | yes | Low view over the hood |
| Hide HUD | on / off | yes | Removes everything drawn over the race |
| Show MP Lantecy | on / off | yes | Multiplayer delay. The spelling is the game's own |
| Show AI Errors | on / off | yes | An error counter for each opponent |
| Raise Cop Level | action | yes | Raises the police level by one, up to 6, then back to 1 |

The readouts and other switches are off when the game starts.

The preview is a demo and contains much less than the retail game. The cheats cannot add what is not there:

| | Preview | Retail |
|---|---|---|
| Tracks, each also in reverse | 5 | 15 |
| Vehicle settings files, including police | 29 | 60 |

## Installing the patch

You need [Python](https://www.python.org/downloads/) 3.8 or newer and your own dump of preview 2.0.157, as a `.zip` or a folder. There is nothing else to install.

1. Open a terminal in the folder with `add_full_cheat_menu.py` and run:

   ```
   python add_full_cheat_menu.py DUMP.zip
   ```

   On macOS and Linux the command may be `python3`.

2. You get a new zip next to your dump, with `(Full Cheat Menu)` in its name. To choose the name yourself, add `-o OUTPUT.zip`.
3. Load the new zip as usual, for example by importing it in [Project ITERUM](https://github.com/razvang-dev/project-iterum).

The script checks the game first and stops if it is another version. Your dump is only read, never changed.

The patched game starts with the automatic card ID of the emulator, so there is nothing to set up.

The finished zip contains the full game. If you want to share the mod, share the script instead.

**On a real N-Gage:** not tested.

**To undo the change:** use your original dump again.

## What was found

**The retail game listens for a code.** The main menu and the pause menu both have an invisible item. It follows the keys you press and compares them with a list of seven. When all seven are right, it adds CHEATS to the menu. The code is tied to number keys, not to the direction pad.

**The cheat menu knows 16 entries.** In a race, the menu in the preview has 4 of them and the one in retail also has 4. Both have one more, for money, that only appears outside a race. The rest have a name and working code in both versions, but nothing puts them in the menu.

**The preview has the menu, but no way to open it.** The routine that adds CHEATS to the pause menu is in the program. Nothing was found that uses it.

**One entry has no name.** The text of number 5 is empty in both versions. Its switch stops the game from driving the other cars. The first [Asphalt: Urban GT](https://github.com/razvang-dev/asphalt-1-ngage-cheat-menu) for the N-Gage has the missing name in the same place of its text table: Freeze Cars. This patch uses it.

**Retail still has all the debug switches.** They were turned on in the memory of the emulator, and FPS, latency, AI errors, coordinates and Hide HUD all work. Retail just has no menu entry for them.

**There is an autopilot too.** One more switch lets the game drive your car. It was never part of the cheat menu, in either version, and this patch does not add it.

**An unused text remains.** "Toggle LOD" is in the text table of the retail game, but no entry of the cheat menu uses it.

## Why the retail game is not patched

Retail 2.0.194 uses ECP, Nokia's extra copy protection. The game checks its own program when it starts. A test that only changed the letters of one label, "Show FPS", already made it close after the Nokia logo.

Changing the retail program would mean removing that protection first. This project does not do that, and the key code does not need it.

The preview contains parts of ECP and one of its files, but it accepts a changed program.

## How the patch works

**One file gets a new name.** The preview comes with one ECP file, `cwp.dat`, and does not start without it. Project ITERUM up to v0.51.1 expects either all four ECP files or none, and stops with "incomplete ECP file set". This also happens with the original dump. The patch renames the file to `cwx.dat` and changes the name in the program. Its content stays the same.

To run the original dump on Windows or Linux, choose **Card > Enter or read MMC ID** and enter the MMC ID from its name.

**CHEATS is added with the game's own routine,** just before Exit game.

**The game's own menu is used.** The new code runs at the end of the routine that builds the cheat menu. It creates the missing entries the same way the game creates its own, with the texts and the actions that are already there.

**Raise Cop Level is only added during a race,** because it changes a value of the running race.

**The switches keep their own code.** Turning one on or off in the menu is a function the game already had, including the ON and OFF texts.

## What was tested

All tests ran in Project ITERUM v0.51.1 for Linux, as an N-Gage QD (RH-29) with firmware V04.10.

**Retail, untouched:**

- The code works in the main menu and in the pause menu.
- All five cheats work. The results were checked on the screen or in the memory of the game.
- After closing and starting the game again, the unlocks are still there and CHEATS is gone until the code is entered.

**Preview, patched:**

- It starts with the automatic card ID in the unchanged emulator.
- All 15 entries appear and can be used.
- The switches show ON and OFF, and FPS, latency, AI errors, Camera Front, Hide HUD and Freeze Cars do what they say.
- Win Race, Unlock Arcade Categories and Raise Cop Level work.
- The original preview was also run: it has no CHEATS, and the retail key code does nothing there.

**Not tested:**

- What Unlock Challenges, Win All Arcade Categories and Win All Championships open in the game. The descriptions come from reading the code
- The money entry in the preview
- Multiplayer and N-Gage Arena
- A real N-Gage or N-Gage QD, and the original N-Gage (NEM-4) in the emulator

## Technical reference

### Files

| `6rbc.app` | Size | SHA-256 |
|---|---|---|
| Retail 2.0.194 | 1,616,972 | `ca16099be2d1e2292d5ab79a214f8bdaa3baef99d06ae880111464f16684eca6` |
| Preview 2.0.157, original | 1,471,248 | `aa9c88194d1012aa3e0c50dc84cc6e5b87e472112f009cb620ad1603312b53b3` |
| Preview 2.0.157, patched | 1,471,568 | `3d5aecf18304c39c68a82dc2ccfdb5aca3286a618c4e1f7e58a8dd4701caafc0` |

The script also accepts RazvanG's earlier research copy, which had CHEATS in the pause menu and FPS and AI errors always on. It is turned back into the original first, so the result is the same.

### Format of the program

`6rbc.app` is an ordinary EPOC E32 program and is not compressed. The code starts at offset `0x7C` in the file and at address `0x10000000`. All addresses below are for that base.

### Changed instructions in the preview

Bytes are in file order.

| Address | Offset | Before | After | Purpose |
|---|---|---|---|---|
| `0x100ADEA0` | `0x0ADF1C` | `d27e00eb` | `0ece02eb` | Pause menu: add CHEATS before Exit game |
| `0x100AC4C0` | `0x0AC53C` | `040398e5` | `3ad402ea` | End of the cheat menu: add the new entries |
| `0x100EADD8` | `0x0EAE54` | `64119ce5` | `39da01eb` | Entry 5: use the new text |
| `0x1015A57C` | `0x15A5F8` | `70002e00` | `78002e00` | File name `E:cwp.dat`: now `E:cwx.dat` |

### New code in the preview

320 bytes at `0x101615B0`, right after the original code. The code size, the start of the imports and relocations, and the checksum in the header are adjusted. The ARM source is at the end of the script. The code needs no relocations.

### Entries of the cheat menu

The numbers are the same in both versions.

| Number | Entry | Preview | Retail |
|---|---|---|---|
| 0 | Unlock Championships | in the menu | in the menu |
| 1 | Unlock Challenges | patch | hidden |
| 2 | Unlock Arcade | in the menu | in the menu |
| 3 | Win All Arcade Categories | patch | hidden |
| 4 | Win All Championships | patch | hidden |
| 5 | no name (Freeze Cars) | patch | hidden |
| 6 | Show Vehicle Coordinates | patch | hidden |
| 7 | Show FPS | patch | hidden |
| 8 | Camera Front | patch | hidden |
| 9 | Hide HUD | patch | hidden |
| 10 | Show MP Lantecy | patch | hidden |
| 11 | Show AI Errors | patch | hidden |
| 12 | Give $10,000 | outside a race | outside a race |
| 13 | Give all vehicles | in the menu | in the menu |
| 14 | Raise Cop Level | patch | hidden |
| 15 | Win Race | in a race | in a race |

### The key code

The game numbers its keys. The list in the program is 6, 6, 7, 7, 9, 7, 8:

| Number | Key |
|---|---|
| 6 | 2 |
| 7 | 3 |
| 8 | 4 |
| 9 | 6 |

### Functions

| Function | Preview | Retail |
|---|---|---|
| Build the cheat menu | `0x100AB020` | `0x100AA3C4` |
| Text and action of an entry | `0x100EA7BC` | `0x101318DC` |
| Add CHEATS to a menu | `0x100DB22C` | `0x10121800` |
| Check the key code | not found | `0x101233E0` |
| Switch on or off, with text | `0x100D5350` | `0x1011AC18` |

### Switches in memory

Offsets in the main game object. Each switch is one byte, 1 is on.

| Switch | Preview | Retail |
|---|---|---|
| Autopilot | `0x124E4` | `0xE3D4` |
| Freeze Cars | `0x124E5` | `0xE3D5` |
| Show Vehicle Coordinates | `0x124E6` | `0xE3D6` |
| Show FPS | `0x124E7` | `0xE3D7` |
| Camera Front | `0x124E8` | `0xE3D8` |
| Hide HUD | `0x124E9` | `0xE3D9` |
| Show MP Lantecy | `0x124EA` | `0xE3DA` |
| Show AI Errors | `0x124EB` | `0xE3DB` |
| Key code entered | | `0xE3DC` |
| Unlock Challenges | `0x12502` | `0xE3F2` |

## Credits

**RazvanG**: research, including the first cheat menu in the preview, development, game dumps and Project ITERUM · [github.com/razvang-dev](https://github.com/razvang-dev)

All testing was done in Project ITERUM.

This is an unofficial, non-commercial fan project. Asphalt, Gameloft, N-Gage and all original game content belong to their respective owners.
