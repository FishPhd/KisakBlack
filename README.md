# KisakBlack

## About the project
An open source fully-buildable reimplementation of Call of Duty Black ops's Multi-Player .exe

Aimed towards mod developers and BLOPS enthusiasts.

### Development Blog
Learn about the Development of KisakBlack here: [https://lwss.github.io/Kisak-Black/](https://lwss.github.io/Kisak-Black/)

## Current Requirements
- Windows OS
- Visual Studio 2022
- CMake >= 3.16
- [DirectX SDK 2010](https://www.microsoft.com/en-us/download/details.aspx?id=6812)
- Steam with a copy of [Call of Duty: Black Ops](https://store.steampowered.com/app/42700/Call_of_Duty_Black_Ops/)


## How to build
1) Install the above requirements and Clone repo (`git clone https://github.com/swagsoftware/kisakblack --recursive`)
2) create a `/build` folder
3) `CMAKE .. -G"Visual Studio 17 2022" -DCMAKE_GENERATOR_PLATFORM=WIN32`
4) Open the generated .sln file
5) Build Debug or Release (Visual Studio dropdown)
6) Copy BLOPS Game files to `build/(BUILD_TYPE)/*` (Don't try to cherry-pick them, small files like localization.txt are needed)
8) Copy `binkw32.dll`, `steam.dll`, `steam_api.dll`, `steamclient.dll`, `tier0_s.dll`, `vpx.dll`, `vstdlib_s.dll` into the folder as well (You can find these in-tree in the respective folders)
11) Run the game via Visual Studio play button or just the .exe


```
Keep in Mind: This is a ~20 year old game with some known exploits. We will try to fix these as we become aware of them.
However, there is a non-zero chance of some type of binary exploitation when playing online. Use a sandbox (Sandboxie?) for peace of mind. 
```

## Known Issues
(Use the **[issues](https://github.com/SwagSoftware/KisakBlack/issues)** section)

## Troubleshooting
- **Play menu says an internet connection is required**:
  - Builds without `KISAK_LIVE` default to `ui_offlinePlay 1`, allowing the existing Play menu to pass its sign-in and connecting-screen checks for local testing. Set `ui_offlinePlay 0` to require Steam sign-in and the original service-readiness checks instead. This is a menu/platform exception, not a restoration of Demonware matchmaking, downloaded stats, or playlists.
  - Use **Play > Combat Training > Start Match**, then choose a class. Release builds use the retail bot movement and combat paths; the developer `sv_botsAllowMovement` and attack switches only gate Debug builds. `bot_status` prints the roster, teams, positions, movement commands, paths, kills, and deaths for local diagnosis.
- **Combat Training reports that the DDL needs 40548 bytes**:
  - The PC retail stats capacity is now restored to 40960 bytes, so schema v100 (40548 bytes) fits without an archive downgrade. Stats metadata and dirty-byte tracking use the matching capacity. The offline compatible-schema fallback remains available for oversized assets; DDL bounds checks still reject data when no compatible schema exists.
  - If one team has no bots, check `sv_maxclients`: the default is 18, and a previously saved smaller value can exhaust the available slots before friendly bots join. Friendly count includes the human player; six friends and six enemies means five friendly bots and six enemy bots.
- ***Can't Connect to Dedicated Server*** :
  -  Check `net_ip` and `net_port`, the server will increment the port if the preferred one isn't available but the client won't sweep upwards.
 - ***DLL Error upon launch*** :
   - You didn't copy over the necessary runtime DLL's

## FAQ
- Can we use AI in this project?
  - Yes you can, but you're still responsible for whatever you commit. In general, you should have the AI be assisting you, and not carrying you. We have started using AI to help de-bug, and it's been extremely helpful.

## Credits and Special Thanks
- ***All Original BLOPS Developers (for creating one of the best games of all time)***
- https://github.com/SwagSoftware/KisakCOD (Some code re-used)
- https://github.com/PJayB/jk3src (Jedi Academy fork with .sln)
- https://github.com/voron00/CoD2rev_Server - Useful yacc code for the gsc scripting here
- https://github.com/shiversoftdev/BO3Enhanced - Viewed as reference code for some of the Steam API Auth
- [RAD Game Tools](https://www.radgametools.com/) for their Bink library.


## Discord
[Join the KisakCOD Discord](https://discord.gg/9uqntRWMA3)
