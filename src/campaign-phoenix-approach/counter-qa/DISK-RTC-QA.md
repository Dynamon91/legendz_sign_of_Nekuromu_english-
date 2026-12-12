# Auto-Quest native disk regression on the current campaign build

The campaign+guard candidate `ca3c620fa60c680ad6a5534d3dc8694971f233f5414556545f568b3bca7023d3` combines the tested 128 KiB guard and current campaign caption layers only when their changed bytes do not conflict. The 64 KiB legacy Cait Sith battery still opens in desktop mGBA's native loader and expands to 128 KiB with all 65,536 original bytes unchanged. That legacy battery cannot recover an absent Soul Doll identity.

Using the unmodified mGBA 0.10.5 native core (tag commit `26b7884bc25a5933960f3cdcd98bac1ae14d42e2`), its ordinary same-basename disk loader, and the supported test override `[override.BLVJ] savetype=FLASH1M`:

1. Cold Continue opened the genuine 128 KiB battery at 126 XP with the original Doll. Controller inputs started Wind Lea and the game saved normally. The file became **131,088 bytes**: two 64 KiB Flash banks + the native core's 16-byte RTC trailer.
2. A separate process, ten minutes later on the pinned test clock, played the native report. The regular reward was **50 XP and a Spirit Dew** (126 → 176). A Japanese diary passage remains visible in this route; the report is not fully English.
3. Another process reopened the same file at 176 XP, with no pending quest or second award. Exact disk SHA-256 stayed `a6657fb93f7abaa5904131df8adecfd7b449d9e2f00d58cd35726182474ab872`. No save states, save repacking, delayed imports, or memory edits were needed during this test.

## Remaining stock-clock failure

Stock mGBA initially classifies BLVJ as FLASH512. Before the ROM can switch banks, it tries to read the RTC trailer at 64 KiB, treating the first bytes of the actual upper data bank as a clock. The same genuine pending file on the stock path produced an invalid large negative clock offset, and the native diary awarded **9,999 XP instead of 50**. The second launch with the built-in FLASH1M configuration override reproduced the proper 50 XP outcome on the same input. The inflated result was discarded, not used to advance a campaign. The current dev build is **not** release-ready for a stock or mobile frontend.

## Reproduce

Build the exact campaign/guard layers documented in the previous checkpoint and run `merge_campaign_flash.py`. Compile the local harness against the unmodified mGBA source and shared library:

```sh
cc -O2 -Wall -Wextra -I mgba/include -I build/include native_replay.c \
  -L build -Wl,-rpath,"$PWD/build" -lmgba -o native_replay
```

Use one copy of the exact native 128 KiB starting battery, SHA-256 `d26773e4479bdbe47a3d90e1bb0e6ac0454581e8caa43f3395f7761b2dab85ab`, next to its same-basename ROM. With TZ=UTC and the established fixed-RTC preload, run `depart.in` at epoch 1797112000, then `long-return.in` and `continue.in` in independent processes at epoch 1797112600. Use `--flash1m` on all three launches. For the diagnostic stock comparison only, open a separate disposable copy of the exact pending file with the return tape and omit `--flash1m`. Do not resume a campaign from this negative control.

[screenshot proof](../../../preview/campaign-disk-wind-lea-qa.png)

**Next milestone step:** Close the stock RTC initialization gap without changing the game ID or native quest rules. Continue the Fire Trial using normal rewards, not the clock-defect result.
