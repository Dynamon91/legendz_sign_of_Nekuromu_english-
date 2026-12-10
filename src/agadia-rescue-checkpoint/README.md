# Agadia rescue: Hellhounds, Chimera, and Fire Crystal

Started from the native Agadia entrance battery in desktop mGBA 0.10.5, without an adapter. Cleared all three Hellhound encounters with normal controls. Ally reached level 4. Chimera was not present at the temple approach before clearing the encounters, then challenged the party after the Hellhounds were defeated. Beat Chimera for **38 XP and a Fire Crystal**. The Chief's post-victory conversation points toward Muspel beyond the eastern volcano. The native save cold-reopens in the Chief's house. The later route past the volcano has not yet been verified.

## Localization corrections

- Five level-up labels now read **Attack**, **Defense**, **Magic**, **M. Def.**, and **Speed**. The original amount token, suffix, and cell advances are unchanged, as are the HP and Shift E captions. All five labels were checked in a native level-up during the third Hellhound fight.
- Removed the duplicate Japanese text from **On the Water** without changing the existing English heading, meter, or creature graphics. The edit only swaps 16 Japanese tile-list bytes for the blank tile. The same normal Mermaid encounter was replayed on both builds; only Japanese subtitle pixels changed in the two relevant frames among the 17 matched samples.
- The village chief's nameplate now reads **Chief**. Its native width, portrait, and surrounding text are unchanged.
- Chimera’s reward now reads **Fire Crystal**, matching the name already used in the inventory. Only item 29 in the battle reward display can use this label; the field name path, acquisition ID, and original reward tables are preserved. The prior Doll Polish case still uses its own battle display row.

## Rebuild and replay

Start with the [Agadia road lab build](../marinova-agadia-road/README.md), SHA-256 `34dcc56aa2ef159092de13b35a51c9917337a03c882282cab29e198150598607`.

1. `localize_stat_gains.py` → `fe5d149b53ada08b6e8d429be44f1edc446e7c650b533011edea59192649243a`.
2. Run `localize_water_header.build(src, verify_hash=False)` only on the checked stat output → `7451a9fcfdcff605662c8142130f3bf0ff67f733e51f6b8a41b17042466a68de`.
3. `localize_village_chief.py` → `0fa53c0b6cb53a20b4253f2c758f58ef22535e1cb807e6d71bb1588952c9e77c`.
4. `localize_fire_crystal_drop.py` → `712204fc3e4ae16aef0d57dce48215eec0eab933211afb89bf505b761f410df3`.

Use the existing [mGBA telemetry harness](../first-auto-quest-from-reborn/telemetry.py), fixed-RTC shim and native Agadia battery. Run `python replay_agadia_story.py TELEMETRY ROM AGADIA_BATTERY RTC_SHIM OUTPUT` on the base and step 3 builds. Both runs produce identical native Chief's-house batteries, SHA-256 `369d4d61ca4ca6a199a6f5ce043948b3e4520a9598710ea7e593828384e8f0f1`. The unmodified input is not the final saved output. The step 4 ROM can take a different input-timing path in longer, fixed-frame replays. For the matched reward check, run `python replay_chimera_reward.py TELEMETRY ROM AGADIA_BATTERY CHIMERA_DIALOGUE_STATE OUTPUT` on steps 3 and 4, using the genuine `chimera-dialogue.state` from the step 3 run. Both reward and native save flows complete, with the same 38 XP and byte-identical native save. Verified **Fire Crystal ×1** in the field inventory. The final ROM also cold-reopens that save.

`replay_water_header.py` compares the authentic natural battle from the `hellhound-3-cleared.state` checkpoint with a compatible interactive harness. Set the test RTC to 1797111200 UTC. As in earlier checks, the 64 KiB native output is combined with the exact unchanged upper 64 KiB of the preceding test battery on the cold-reopen fixture only. This is not a general save migration procedure.

[Screenshots from mGBA](../../preview/agadia-rescue-checkpoint.png). No ROMs, batteries, or emulator states are committed. The public preview is unchanged; the full release is held until the whole checklist passes.

**Next milestone step:** Return to Mia after clearing Agadia, check the eastern volcano gate, and follow the Chief's lead on Muspel.
