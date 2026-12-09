# Full virtual Doll storage: SkyEmu v4

The unchanged [automatic reuse lab](README.md) was loaded in a fresh
process for each case using the desktop SkyEmu v4 GBA core at
`36771a16bfde7eb5c1c0315877b5e465e6f38858`. The two-full-sector cases use
synthetic storage on a real pending Windhome quest battery. No emulator
save states were used. This does not test a phone frontend or a cartridge.

| Case | Outcome |
| --- | --- |
| Empty settled storage, live Windhome reward | First sector committed. XP rose from 2,745 to 2,921 (+176); Tornado Card awarded. |
| Both sectors full, first referenced by a native save | First sector stayed byte-identical; only the second sector was reclaimed, with the exact updated 128-byte Doll and a valid checksum. Same XP and reward as the empty case. |
| Both sectors full and referenced | Both sectors stayed byte-identical and the separate Doll-save warning appeared. Same native campaign bytes and reward as the empty case. |
| Fresh process after reclaim | Auto-Quest reached “Quest here?” from the battery alone. The returned Doll matched byte for byte, the XP was still 2,921, and the complete 128 KiB battery stayed identical. |
| Reset Doll: No on final prompt | Complete battery stayed identical. |
| Reset Doll: Yes, followed by a fresh process | Reset cleared the pending journal and invalidated the recognized settled records only. Campaign bytes were identical and Continue loaded the same XP before the next connection attempt. The reset Doll was no longer recognized as owned. |

[Four SkyEmu captures](../../preview/doll-storage-skyemu.png). The two
emulator cores can award different amounts in this fixture because of
timing; the proper comparison is within one core at one clock. On SkyEmu
these cases used the same route, clock and reward (+176 XP) in each
scenario. No ROM code or translation changed in this checkpoint.

## Replay
1. Build the exact disposable lab ROM in [README.md](README.md), SHA-256
   `16dd704240557b5d9001cbbb5a33312b44c89cefcfd01b0146a0d2582210d61e`.
2. Compile the [SkyEmu v4 harness](../save-migration/README.md).
3. With the known private 128 KiB pending Windhome fixture (SHA-256
   `091f468dfaf03b3bd85aa674fa4ad1ec0ab0bff1e31a4d7467f20dbdf0ec32cd`),
   run `bash replay_skyemu.sh /path/to/runner /path/to/lab.gba /path/to/pending.sav new-output-directory`.
   Always use a disposable copy. The harness writes screenshots and raw
   captures to the designated directory; none belong in source control.

Still open: interruption during reclaim/write and Reset, genuinely
separate campaigns, mobile, and a start-to-credits playthrough.
