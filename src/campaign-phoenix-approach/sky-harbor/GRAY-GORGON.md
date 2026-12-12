# Gray Cave chest, Gorgon approach, and the Reborn save refusal

[████░░░░░░] **4/10 project milestones verified.** No release patch.

- ✅ Opened the Stone Cure chest, traversed the cave, reached Gorgon, and cold-continued at (36,120) on the same 128 KiB campaign. The upper bank and the original Soul Doll's 288 XP remained unchanged.
- ✅ Localized the second chest's **Miracle Shard** pickup. The game awarded one shard, the item matched the English inventory label, and it remained after cold Continue. Different encounter timings preceded the patched pickup, so this is not a byte-identical across-build claim for that chamber.
- ✅ Reproduced the mid-campaign Reborn refusal on a disposable copy. The Reborn interaction ran without the adapter, then the save guard protected the last campaign save. Restart and Continue reopened Gorgon's passage with the exact same battery.
- ☐ Gorgon victory and Wind Pendant on this continuous branch. Ally's current Claw-only loadout did not visibly reduce Gorgon's HP over several attacks, including after a field shift. The separate historical native Flood win is not a victory on this file.
- ☐ Persisting later Reborn updates, the credits and phone QA. No bypass of the save guard was shipped.

![Native captures: chest, Gorgon and safe recovery](../../preview/gray-gorgon-and-reborn.png)

## What failed in Reborn

A read-only SkyEmu trace showed an inactive quest, one existing DQT1 record matching the 12-byte key used by the save handler, and **23 changed encoded payload bytes**. The first-Reborn guard was not the component refusing this attempt. The later Reborn reached the existing quest-return transaction with a matching key but updated Doll data, so its same-key conflict check failed closed. Neither bank changed. The in-memory 932 XP seen in Reborn is not a saved 932 XP record; Continue restores the persisted 288 XP. The actual Reborn text still contains Japanese and should be localized separately from save correctness.

The recovery message previously called all refusals a quest failure. The new two-line copy change covers both Reborn and Auto-Quest and doesn't alter the renderer, confirmation buttons, flash writer, quest award, or any protection. Matched frames differed only within the changed text line on each page. Exact same battery before and after the replay.

## Reproduction on SkyEmu v4

Use the [previous Gray Cave route](ANCIENT-CITY-NATIVE.md), emulator core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, and UTC epoch `1797113400`.

| Step | Exact SHA-256 |
| --- | --- |
| [Gray Cave approach tape](gray-to-gorgon.sky), output battery | `5457f288d17f5636415c089929696f37c92e155a4bcdd28b2d301cb8776316a8` |
| `localize_miracle_shard.py` from the exact Nezad base | `719d34f3afb6893188d24da70b862fa9b95b9de442709d41f4e6bfc44f7b89d9` |
| [Miracle Shard chest tape](gray-miracle-shard.sky), own output battery | `4fc013ae084bfe342511a50d53ae7dbd43f297184f718502c09ba30f31d1bcf9` |
| `clarify_doll_recovery.py` from the Shard build | `34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57` |

Both chest tapes start from the native Gray Cave entrance `2bf742e7088bc4302c1f73b5bf416b4ca322a917f78ef76b4fbebe407a35764f`. The unmodified base was used for `gray-to-gorgon.sky`; its result cold-loads on the later builds. The [Reborn warning and recovery tape](gorgon-reborn-recovery.sky) starts from that result and runs on a disposable copy only. Never count the unsaved moves as learned in the active campaign. No ROMs, batteries or emulator states are in the repository.

**Next milestone step:** Get a usable magic move through normal gameplay or fix the mid-campaign Reborn commit with retention tests; then defeat Gorgon and verify the Wind Pendant.
