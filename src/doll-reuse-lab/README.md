# Automatic post-return Doll storage reuse lab

**Developer-only experiment.** The public New Game Warning preview is
unchanged. Use only disposable test saves.

Auto-Quest now has two separate sectors for the updated Doll after a
quest: 0x1D000 and 0x1E000 in the 128 KiB battery image. The older
pending-quest journal stays at 0x1B000–0x1CFFF. The game first looks
for space in known sectors. Only when no such space is available does
it try to erase one unreferenced sector.

Before erasing, the lab checks every slot's format, checksum and
padding. It treats each valid live record as needed if its key matches
the current quest in RAM or appears anywhere in native bank 0, including
the duplicate saves. It also checks the non-journal areas of bank 1
for possible references. If the check can't prove a sector is safe,
it leaves that sector alone. It never uses the last sector, 0x1F000,
as storage for its own records. A successful erase is verified before
the new record's commit byte is written.

## mGBA results

| Disposable case | Result |
| --- | --- |
| Empty storage | Wrote to the first sector. |
| Two full, unreferenced sectors | Reused the first; second unchanged. |
| First full sector has a real native key | Reused the second; first unchanged. |
| Both sectors have a native reference | Neither changed; warning shown. |
| Second has free space and first has a native reference | Appended to the second; first unchanged. |
| Damaged checksum or unfamiliar partial sector | Neither changed; warning shown. |
| New candidate's key occurs at an unaligned address in either non-journal area of bank 1 | Neither changed; warning shown. |

Every return awarded the same **173 XP and Tornado Card** as the
previous lab. The full campaign bank matched byte for byte in all
nine runs. A full restart restored the exact updated Doll from the
second sector without another reward. Native Confirm Reset invalidated
valid Doll records in both sectors without changing the campaign.

The full cases are controlled capacity fixtures. The historical key
used in the retained-sector tests was already present four times in
the genuine native lower bank. The additional upper-bank references
were deliberately inserted to exercise both ranges. This is not a full
playthrough with two independently authored campaigns. A full scan can
also keep a stale record if its key appears in an unrelated byte range;
that conservatism is intentional.

## Reproduce

Build from the exact **patched** New Game Warning English Preview ROM
with `build_lab.py` and Python 3 plus `keystone-engine==0.9.2`. The
builder checks its base hash. `full_fixtures.py input.sav output-dir`
creates copies from the known 128 KiB Windhome departure fixture and
won't overwrite existing files. Use the existing
[quest replay](../settled-doll-lab/replay_cycle.sh) and
[reset replay](../reset-doll-lab/replay_reset.sh). `verify_reuse.py`
rechecks the nine native replays, the cold restore from sector two and
the Reset result. No original ROM, battery or save state is included.

## Before release

Test the same full-store return and idle restart on another emulator
core, and verify behavior under an interrupted write and reset.
Independently authored save-slot and phone tests are still open.

## Second-core verification

The unchanged lab also passed the full storage return, cold restart and
Reset checks in desktop SkyEmu v4. See [the replay and screenshots](SKYEMU.md).
This is not yet a public patch update or a mobile test.
