#!/usr/bin/env bash
# Each case starts a separate emulator with only a battery save.
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
mkdir cold-controls
for f in good wrong-id wrong-owner invalid tombstone duplicate; do
  ev=(0:loadbattery:"fixtures/$f.sav" 375:p:3 390:r 650:p:3 665:r 850:p:8 858:r
      1295:p:3 1300:r)
  for n in 1455 1493 1531 1569; do ev+=("$n:p:5" "$((n+5)):r"); done
  ev+=(1607:p:8 1612:r)
  for n in 1760 1915 2070 2225 2380; do ev+=("$n:p:8" "$((n+5)):r"); done
  python telemetry.py starter.gba 2820 "${ev[@]}" "2690:s:cold-controls/$f.png" \
      "2720:save:cold-controls/$f.state" "2725:battery:cold-controls/$f.sav"
done
