# Native multiplayer fidelity plan

Use the pinned PC multiplayer executable and matching game assets as the
reference. Start with a playable local bot session, then test a second client
against a running local server. Keep each restoration small enough to compare
with its original functions and reproduce independently.

## What counts as accurate

Track three separate results for every milestone.

* **Compiled code** — record original address, recovered function, compiler
  settings, matched and unmatched functions, and the reason for each difference.
  Report identical instruction bytes separately from BinDiff similarity.
* **Behavior** — run the same inputs through original and rebuilt functions.
  Compare outputs, changed memory, side effects and call order. Mark missing
  original execution coverage as unverified.
* **Gameplay** — record the build hash, assets, profile state, map, mode,
  inputs, logs and result. A scripted stat write proves storage only.

Keep local file storage and automatic training boot listed as project-specific
behavior. Count unresolved and unmapped functions in the coverage inventory.
Do not derive a whole-game percentage from a subset of passing tests.

## Work order

| Priority | Work | Evidence needed to close |
| --- | --- | --- |
| 1 | Establish a fresh x86 baseline. Pin the current EXE, PDB, source diff, original hashes and VS 14.37 settings. Refresh the comparison and list missing or stubbed MP functions by subsystem. | A reproducible report for the current build that separates historical captures from current results. |
| 2 | Compare the original mode, sign-in, profile and UI paths. Start with LiveStorage_Init, LiveStats_CanPerformStatOperation, GetDStat, SV_SendClientGameState and LiveStorage_UploadStats. Audit remaining KISAK_LIVE, KISAK_STATS and KISAK_DEMON guards individually. | The same client can enter and leave training at runtime. Test fresh and returning profiles, disabled services, normal multiplayer, failed reads and failed saves. No training data reaches another player or ranked storage. |
| 3 | Reproduce the earlier combat crash with the player actively participating. Capture the first failing frame, call stack and state. Compare the failing function and its callers before changing code. | Complete three standard-length 6v6 rounds on at least two maps, including damage, death, killcam, respawn, scoreboard, summary and rotation. Retain a regression case for any identified cause. |
| 4 | Exercise Create a Class through the stock menus. Trace currency spending, unlock checks, equipment changes, names, attachments and class selection from UI through DDL to server spawn. | Buy an eligible item, reject a locked item, equip and rename a class, restart, spawn with the exact selection, switch class and respawn. Check balance and inventory after each step. |
| 5 | Verify progression using earned results. Compare score events, XP, currency, challenges, personal bests, rank thresholds and the after-action display with the saved profile. | Record before and after values for a completed match and an early exit. Cross a rank boundary, reopen the game and verify each award applied exactly once. |
| 6 | Test joining an existing bot match with two isolated clients. Trace connection, game state transfer, snapshots, team and class selection, disconnect and reconnect. | A second client joins mid-round, plays, reconnects and follows rotation. Test full-server rejection and verify separate profile ownership. Keep public matchmaking independently scoped. |
| 7 | Expand to remaining maps, modes, difficulties, team rules, lobby settings and repeat sessions. Prioritize shared failing functions over isolated cosmetic differences. | Publish a matrix of passed, failed, blocked and untested cases. Re-run targeted comparisons and native smoke tests after each repair. |

## Starting checks

Use [the native training guide](multiplayer-combat-training-boot.md) for the
short round and [the comparison workflow](../tools/re/BINARY-DIFF.md) for
compiled-code measurements. Run the existing focused checks from the repo root.

```powershell
python tests/test_combat_training_boot.py
python tests/test_stats_bank_routing.py
python tests/test_cac_ownership.py
python tests/test_server_personal_bests.py
python tests/smoke_training_profile.py
```

The [earlier review](multiplayer-cac-review.md) lists additional original
replays. Run those for affected functions and retain any mismatch in the report.
