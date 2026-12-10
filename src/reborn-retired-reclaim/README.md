# Reclaim retired Reborn storage

A full journal can now make room for a new Doll **only** by reclaiming one
sector made entirely of verified Reset tombstones and erased slots. Reborn
still tries to append or resume first. It will not erase a sector with a
live Doll, unfamiliar bytes, a broken checksum, or an unfinished tag.
The erased sector is verified before the native campaign save can start.
If an erase fails, the guard stops; it does not try the other sector.

## Desktop evidence

| mGBA fixture | Result |
| --- | --- |
| All 32 slots retired | Reclaimed the first sector and wrote exactly one new Doll. |
| A blank slot is available | Appended there; no sector cleared. |
| A live starter in the first sector | Reclaimed the second, retaining the live starter byte for byte. |
| A live return in the second sector | Reclaimed the first, which held verified DQS/DQT/DQR tombstones only. |
| Damaged checksum or torn tag in the first sector | Left it untouched and reclaimed the verified second sector. |
| One live sector, one unknown sector | Warning and no write; whole battery unchanged. |

All successful outputs preserve the other journal sector, pending quest
storage, and the rest of the upper bank byte-for-byte. The new record
matches the native Doll in the emulator. Native randomized Doll stats
and their checksums can vary between otherwise equivalent hatch runs.

A normal mGBA cold start after reclaimed storage reached Wind Lea. The
return awarded **50 XP** (21 → 71); after another cold start, the exact
Doll and 71 XP were still there, and the battery was unchanged.

In **SkyEmu v4**, a flash-operation capture immediately after reclaim
left the old campaign bank unchanged and preserved the unrelated live
Doll. A fresh process reopened the old campaign at **2,921 XP**, with no
further battery writes. Retry then used the freed slot and produced the identical final battery
without erasing it again. This models interruption between operations,
not a real flash chip losing power partway through an erase.

A separate retry after an already published record hit the previous
same-identity limitation. Choosing the distinct nickname **All** in the
test let Reborn save a second record while retaining **Ally's** old
record byte for byte. A normal cold Continue reopened All. This is a
tested workaround when a free slot remains, not automatic same-name
replacement.

## Build and replay

ROM input is [the guarded Reborn lab](../reborn-save-guard/README.md)
SHA-256 `a22b24df8ad98f6714d6bb20845fc2fc750824a4b7195dac2c6bcfa1c856a857`.
Use the pinned guard assembly from that directory and Keystone 0.9.2:

```sh
python build_reclaim.py guarded.gba ../reborn-save-guard/guard.s reclaim-final.gba
```

Output SHA-256:
`11709afed1f01e5798b99209837e82b2993d48269bb4ee1694ab6a53d39e7155`.

The builder checks the previous assembled payload before changing it.
Its one literal pool is at the end, and it checks the actual assembled
branch destinations for the classifier, erase routine, old native
dispatch and recovery entry.

For mGBA, work in a scratch lab with the existing core, replay harness,
clock shim, `diary_return.sh`, `menu_returned.sh` and disposable full, native starter and native return
batteries from the preceding labs. Run:

```sh
python make_cases.py guarded-reborn-full.sav starter-reborn-sky.sav starter-native-return.sav matrix
bash replay_matrix.sh reclaim-final.gba ../title-reborn-check/replay_reborn.sh
python ../starter-doll-persistence/replay_native_first.py reclaim-final.gba retired/end.sav fresh-first
TEST_ROM=reclaim-final.gba bash diary_return.sh reclaimed-return fresh-first/end.sav
ln -s reclaim-final.gba lab.gba
QUEST_TEST_EPOCH=1797112000 bash menu_returned.sh reclaimed-reopen loadbattery reclaimed-return/end.sav
```

For SkyEmu, follow the previous lab's pinned v4 build and run
`trace_reclaim.py` **after** `prep_trace.py` before compiling its
probe. Copy `reborn_inputs.py` and `cold_cuts.py` into the scratch
directory. Then run:

```sh
python make_sky_seed.py sky-reset-confirmed.sav guarded-reborn-full.sav starter-reborn-mgba.sav sky-retired-seed.sav
bash replay_reclaim_cut.sh ./sky-reclaim reclaim-final.gba sky-retired-seed.sav
# Work from the prior operation-boundary published fixture, not a player's save.
mkdir sky-renamed sky-renamed-cold
(cd sky-renamed; python ../retry_with_name.py ../reborn_inputs.py | \
  ../sky-reclaim ../reclaim-final.gba ../guarded-reborn-published.sav 1797111200 > log)
bash replay_renamed_cold.sh
python verify_reclaim.py
```

The ROM, batteries, and emulator states are not distributed. Public patch
unchanged. A conflicting committed record is still not replaced
automatically. Mobile and physical cartridge testing remain open.
