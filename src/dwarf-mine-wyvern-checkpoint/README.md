# Lower mine and Wyvern checkpoint

![Dwarf’s Mine lower doorway, deeper cavern, and Wyvern encounter](../../preview/dwarf-mine-wyvern-checkpoint.png)

The lower doorway visible under the Aroma Dew ledge is reached from the rope room, not by jumping off the chest ledge. From the middle rope-room landing, take the right rope down, then walk south again on the lower shelf. The doorway enters the lower floor of the chest room. From that floor, walk southeast to the planks and then south onto the exit; this opens the tan cavern. It is not the upper exit to the Blow crystal.

The tan cavern has a return door and a sequence of three ropes. From the entrance, work southwest and then south to the foot of the first rope. Climb, follow the shelf northwest to the second rope, then cross northeast to the third. Above the third rope, walk up and out at the top corner. Wyvern is waiting in the next area. Talk to him from the left with A.

## Native results

- The lower route was replayed continuously from the native Desert Path Element Orb battery on the Desert Cavern build. It produced the same in-game save bytes as the separately checked route. This battery cold-continued at the tan-cavern entrance on the latest localized build.
- The latest build was played from that entrance to the final rope and arena in segments, using snapshots of normally reached controller states for retrying turns. An Elf appeared en route and Ally fled. The route and encounter do not require a Soul Doll Adapter. Random encounter timing can change; clear or flee encounters before resuming the route.
- The Wyvern arena was saved using the native Save command before speaking to Wyvern. A separate process cold-continued the arena using that battery, played the English dialogue, started the level-12 fight, lost with level-6 Ally, and returned to the outdoor checkpoint. The pre-fight save is retained. The win, story reward and next gate remain unverified.
- No new patch, terrain changes, injected movement, or modified battle/story flags.

## Replays

Use [the controller runner](../agadia-rescue-checkpoint/interactive.py) with the fixed clock at epoch 1797111200, TZ=UTC. Replace `@BATTERY@` with the input battery's absolute path. `lower-route.txt` uses the Desert Cavern development ROM (`fb23c3d06b4c9d3931df1237966c52612a540af0aad34e476ad1f444601c191d`). `wyvern-defeat.txt` uses the pre-fight arena battery and the latest mine-chest development ROM (`6a2c2c402543ac7c9665b699f5cd0d644c2ac850c14e9770fb99d4f1a5d87666`). These replays have different start checkpoints; they are not an end-to-end campaign verification.

For the private fixture only, the runner’s 64 KiB battery output was rejoined with the unchanged upper bank from the exact input battery to cold-continue. No ROMs, batteries or emulator states are in the repository.
