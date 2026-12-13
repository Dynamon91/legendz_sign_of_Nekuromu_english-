# Twin Claw persistence experiment

This guarded lab is separate from the current campaign and the public patch.
It demonstrates native follow-up Reborn on one exact level-13 **Undersea Way**
fixture. It is not a generally applicable or recommended save migration.

- The game learned **Twin Claw**, saved a normal 128 KiB battery, and showed the
  move again in a separate cold process. [Native move screen](twin-claw-after-cold.png).
- Opening Auto-Quest restored the **exact 128-byte native updated Doll** and
  accepted ownership. A subsequent normal field Save preserved the entire
  upper bank; a further cold process restored the identical Doll.
- A capture taken **after** publication of the new upper record and **before**
  the first native flash erase reopened with the original Doll and original
  lower campaign intact. No native file was rewritten by this cold check.
- Matched Wind Lea runs, with and without the Reborn transaction, awarded
  **101 XP** in both cases (1,434→1,535 in the native quest view), then reopened
  at 1,535 with no active quest or second award. Before opening the quest, the
  pre-Reborn field fixture showed 288 when initially loaded; that earlier
  value is not the start value displayed by the matched quest flows.
- The separate, authoritative save just before Phoenix still refused the
  transaction under the narrower fixture checks. It was not overwritten.
  Phoenix and credits are not cleared.

The ordinary Japanese greeting and trading pages were also localized and
checked in original 240×160 captures: [greeting](reborn-yes1.png),
[question](reborn-yes2.png), [hint](reborn-yes3.png). This is a separate
text-only candidate, retaining the native portraits and page controls.

## Safety and scope

The experiment uses one otherwise blank upper sector. It never erases a
sector, skips native progression, or overwrites old DQT1 data. The fresh
record is committed before the stock lower-bank save; acceptance on read
requires the still-valid earlier DQT1, the native key, checksum and both
observed native state bytes. First Reborn and ordinary quest-return paths
retain the previous route. The two bytes are **not** known to form a
stable version across arbitrary campaigns. A production path needs a
native, durable transaction identity, append/reuse capacity, and full
interruption and Reset coverage. This lab also does not test a real phone.

## Repro

Use the v4 SkyEmu disk probe from the earlier save QA. Starting ROM:
`34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57`.
Run `python build_transaction.py BASE.gba LAB.gba` with Keystone 0.9.2.
Output: `ae5582b6bb3db3690724d4065054f4ba6ef0865fc404553af7159019f863bbc0`.
Use a disposable copy of the precise native Undersea Way battery
(SHA-256 `8360fb829748fc7adb131d12d834d4e8a80a254f64aa94fa8adbb96916fd87b7`).
Play `reborn-stage.sky` at UTC epoch 1797113400. Use its normal
`output.sav` for independent cold skills, cold link, and field Save runs.
Use the normal field re-save as input to another cold link run.

Generate and compile the read-only cut observer with
`python trace_operation_cut.py SKY/src/gba.h sky_disk_probe.c audit`;
compile `audit/opcut.c` with the same options as the earlier v4 probe.
Repeat the Reborn tape on the original disposable fixture. Cold-boot
the resulting `before-native-erase.sav` with `cold-link.sky`. Then run
`python verify_transaction.py QA_DIRECTORY` for checks on the full
batteries and link bytes. The Wind Lea control uses the prior
`wind-xp-tip-depart.sky` and `wind-xp-tip-return.sky` controller tapes
at epochs 1797113400 and 1797114000.

The [separate greeting builder](../localize_reborn_greeting.py) takes the
unchanged base campaign ROM, not the lab build. Its output SHA-256 is
`a91dc1d374c0fa8e284511ba53e10c36548c6ed08fbfbb8fdce5090ca5a77c0f`.
No ROM, battery, RAM dump or state is distributed.

**Progress:** [████░░░░░░] 4/10 project milestones verified.  
**Next milestone step:** Extend safe persistence to the unchanged Phoenix
checkpoint, then try Twin Claw in the native Fire Trial.
