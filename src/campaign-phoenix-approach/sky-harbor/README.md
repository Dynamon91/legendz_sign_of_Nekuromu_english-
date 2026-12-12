# Seaside to Marinova on one 128 KiB save

The test starts from the independent SkyEmu v4 campaign's native Seaside
battery and follows the original route through the cave, Middlesouth, Leila's
audience, and the original ferry prompt. The game reached Marinova Harbor
without an adapter, altered story flags, or an emulator savestate. The game
displayed “Game saved.” An independent process loaded that same 131,072-byte
file, cold-continued at the harbor, and read the virtual Doll at 288 XP with
no active Auto-Quest. The upper 64 KiB matches the exact input from Seaside;
the new lower bank records the campaign progress. The test did not require a
manual bank merge or an emulator save-type override.

Replay with stock SkyEmu v4 engine commit
`36771a16bfde7eb5c1c0315877b5e465e6f38858`, pinned UTC epoch
`1797113400`, and the same campaign ROM as the last training checkpoint
(SHA-256 `c011e107d973dc681ccf46cb3d48868e32240468f5d06a2105a821bbb164db85`).
Use `seaside-to-harbor.sky` with the native Seaside Goblin fixture and
`harbor-continue.sky` in a fresh process with the resulting `legendz.sav`.
Output SHA-256 `611530470ef3cd69fa32fef06810c1cc07aee9c6a3a8f9ef97133dcf9d6f97da`.
The replay contains controller actions, screenshot commands, and one normal
disk export after the game's save. The game, batteries, and emulator states
are not in this repository.

[Native 240×160 screenshots](../../preview/marinova-sky.png)

Desktop save behavior in this engine does not verify the phone app, remedy
stock mGBA's RTC read, or verify the whole campaign. The legacy Fire Trial
anchor is separate and unchanged. Four of ten project milestones verified.

**Next milestone step:** Advance the same expanded-save run through Mia's
assignment and Rockwall while continuing the separate Fire Trial fight.

## Marinova Temple to Rockwall

Starting from the harbor output, the same campaign completed Mia’s audience,
received the Proof of the Saga assignment, left Marinova, and saved at
Rockwall Cave. The English assignment, arrival banner and Game saved
prompt are visible in the [native screenshot sheet](../../preview/rockwall-sky.png).
The independent cold Continue loaded the same Doll (288 XP, no active
quest) at Rockwall (216,56), with its upper bank still byte-identical.
Use `harbor-to-rockwall.sky` from the exact harbor file, and the same
cold tape with the new file. Rockwall output is 131,072 bytes, SHA-256
`99fc5a2d203a80187111b7398e4edd9b4e8b86232dab5facd575f91bbfbd3b10`.

**Next milestone step:** Defeat Centaur and verify that the Proof and the
next native story gate survive a cold restart.

## Centaur victory, the Proof, and the Lighthouse

The same 128 KiB campaign defeated Centaur, earned the Centaur Arrow,
selected Shu as mentor, and cold-continued at the Great Lighthouse with the
original Doll at 288 XP and no active Auto-Quest. The ordinary cartridge
save was 131,072 bytes, SHA-256
`0a0d00a7267297bc2b45e9c4be0d9847dccc9ffb6f5ab1174341ea14b1d7560d`.
The original upper bank stayed byte-identical across the entire route.
Replay `rockwall-to-lighthouse.sky` from the exact Rockwall battery; its
first export is a pre-fight checkpoint, SHA-256
`37cc882b635f79aa0e54b1f8307278c51fcac7e0217a560a860ec0af20ec5fe0`.
[Native victory and Proof screenshots](../../preview/centaur-lighthouse.png).

Centaur’s random loot could show untranslated names. The guarded
`localize_centaur_drops.py` change affects the three item labels only when
the native battle reward formatter is active: **Service Ticket**, **Rental
Ticket**, and **Fairy Shoes**. Original metadata, drop rates and item IDs stay
unchanged. Apply the script to the exact campaign build listed above
(`c011e107…`); the new development ROM SHA-256 is
`dd17830b1047950192d8d991a8a130d41c8b191505c632c8a6a6aa2f532de605`.
Starting with the pre-fight native checkpoint, use `centaur-loot-cold.sky`
as written for Service Ticket. Insert 60 or 240 idle frames immediately
before `run 12 64` for Rental Ticket or Fairy Shoes, respectively. All 18
matched sampled frames were pixel-identical outside the bottom ticker.
This verifies the three displayed battle outcomes, not a byte-identical
post-reward battery comparison. [Matched native screenshots](../../preview/centaur-loot-qa.png).

**Next milestone step:** Hand the Proof to Mia and test the original road
gate before continuing the main story. The full release remains on hold.

## The Proof hand-in and Triton’s road

Mia recognized the Centaur Arrow, and Triton let the party through the
original road gate. The campaign then defeated Stormwyrm and saved on
the far side of the guard. A fresh process cold-continued at (517,392),
with the same Doll at 288 XP and inactive Auto-Quest. The one 131,072-byte
save has SHA-256 `7ac1b94119d5ec14e1fbf3c023a4087573a51f1bb244af2c07a4ab7d082566d8`.

Stormwyrm's native reward displayed Japanese for the already-known item
**Antidote**. `localize_antidote_drop.py` selects the English label only
for that item in the native battle loot formatter. Apply it after the
Centaur changes to reproduce SHA-256
`8dc435498b3b8b4bcd10acea53fafb71cf2472b69be75b631a17019963f0005c`.
`lighthouse-to-triton.sky` replays from the exact Lighthouse battery.
The parent, matched test build and full integrated build all produced
the byte-identical save above. The screenshot difference was confined
to the loot line; the gate was pixel-identical.
[Native comparisons](../../preview/triton-antidote.png).

**Next milestone step:** Reach Agadia Village and clear its original
encounters on the same save, then continue toward the credits.

## Agadia arrival

From beyond Triton, the same native story defeated Salamand,
received the English Spirit Dew reward, and reached Agadia Village.
A fresh SkyEmu process reopened the native save at the village stairs
(272,240) with the same Doll and 288 XP, no active Auto-Quest, and
byte-identical upper-bank data. The output is 131,072 bytes, SHA-256
`282809c1586dbd796279ea9d2be8f6f91920a53dba396c115a1072b9727d0c20`.
Use `triton-to-agadia.sky` with the exact Triton checkpoint and
`harbor-continue.sky` to cold-continue. The build remains 8dc43549….
[Native captures](../../preview/agadia-sky.png).

**Next milestone step:** Clear Agadia’s three encounters and boss on
this same campaign and continue through the later story to the credits.
