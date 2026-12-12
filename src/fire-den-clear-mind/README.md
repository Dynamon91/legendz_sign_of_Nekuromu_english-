# Fire Den: Clear Mind chest

From the Crit Stone checkpoint, descend the rope on the right-hand ledge. Step down off the rope to the chest shelf, face left and open the chest. The Japanese pickup caption now reads **Clear Mind!**, matching the existing English inventory name. The item cures confusion; no loot, item, battle, save, or progression rules are changed.

In mGBA 0.10.5, the same controller tape on the parent and updated ROM produced identical native 64 KiB saves. A fresh process cold-continued at (120, 168) and showed Clear Mind ×1 and Crit Stone ×1. This test verifies native campaign saving only, not virtual Doll upper-bank persistence. No original save files were edited. The native screenshots show the pickup and inventory at 240×160. The current route has not yet reached Volcano’s chamber.

## Reproduce

Run `python localize_clear_mind.py BASE.gba OUT.gba` against the Fire Den lower-shelf development ROM (SHA-256 `46728f0a25c998e5f22aca5773fdc7b7466ec2fc6e4ed09ed2eedded993ca756`). Output SHA-256: `50418d46d09ee01f02c29322834c8fc6dbde274aaf69222c7bd95db159d9d83d`. The two controller tapes use the pinned mGBA runner with the RTC set to Unix epoch 1797111200 UTC. Replace the battery placeholder in each tape with the corresponding private native save path. The exact matched export SHA-256 is `74a8ab7c7b34721aa0fbb28849f7da0bed048494de891038bfcb76ec02ba13ee`. No ROMs, saves, or save states are distributed.
