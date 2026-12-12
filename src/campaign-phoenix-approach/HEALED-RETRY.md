# Fire Trial retry: healed native route

The healed Delmaiden inn save now leads back through Golem’s Forest, Galeria and Undersea Path to the Fire Den’s lava ledge using normal controls. The party reached the ledge with most HP intact and native Save/Continue preserved the battery byte for byte. This gives a retry point next to the arena without repeating the route after each loss.

The level-10 Ally can defeat ordinary Salamand using Flood. Against level-20 Phoenix, Flood and Wind Shift replays still did not win; losses returned normally to Delmaiden. Phoenix is a battle preparation problem on the tested route, not a confirmed emulator crash or blocked exit. Quicker returns do not replace the required game progression. No stats, story gates, or battle values were edited. The ending and credits remain open.

The Talisdam catalog on this save lists Claw, Flood and Cure. The ordinary Equip path puts Cure in the currently available slot in place of Flood; a combined loadout is not verified. Skills Training shows an empty list and did not add XP. The next campaign work is to acquire a stronger setup through normal play rather than repeating the same losing opener.

## Reproduction

Use the existing dev ROM SHA-256 `50418d46d09ee01f02c29322834c8fc6dbde274aaf69222c7bd95db159d9d83d` and pinned mGBA 0.10.5, RTC epoch 1797111200 UTC. Replace `@BATTERY@` in each tape with the actual native output of the previous segment: `inn.txt` starts with the healed Delmaiden save, `galnew.txt` with its Galeria output, and `denfast.txt` with its Fire Den output. The native lava ledge save is 64 KiB, SHA-256 `377f97195962ebaf6fa111febcf1fb8275664bf3aae1e86b43ab73ebef1bb4eb`; no ROM, battery or savestate is included. This does not verify the 128 KiB virtual Doll or Android compatibility.

[Native retry screenshots](../../preview/campaign-phoenix-healed-route.png)
