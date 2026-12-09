#!/usr/bin/env bash
# Run with the previous replay.py, mgba_libretro.so, fixed_rtc.so beside it.
set -euo pipefail
export QUEST_TEST_EPOCH=1797024220 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom="$1"
seed="$2"
out="$3"
mkdir "$out"
events=(0:loadbattery:"$seed" 375:p:3 390:r 650:p:3 665:r 850:p:8 865:r 1295:p:3 1300:r)
for frame in 1455 1493 1531 1569; do events+=("$frame:p:5" "$((frame+5)):r"); done
events+=(1607:p:8 1612:r)
for frame in $(seq 1760 165 10710); do events+=("$frame:p:8" "$((frame+5)):r"); done
events+=(
  10720:s:"$out/notice.png" 10720:battery:"$out/notice.sav"
  10730:p:8 10790:s:"$out/held-confirm.png" 10795:r
  10805:p:8,0 10818:r 10832:s:"$out/ignored-chord.png"
  10842:p:0 10855:r 10872:s:"$out/back.png" 10872:battery:"$out/back.sav"
  10882:p:8 10895:r 10912:s:"$out/confirm-again.png"
  10922:p:8 10937:r
  11300:p:3 11315:r 11560:s:"$out/title.png"
  11575:p:3 11590:r 11750:s:"$out/continue-menu.png"
  11775:p:8 11790:r
  12320:s:"$out/loaded.png" 12320:battery:"$out/loaded.sav" 12320:save:"$out/loaded.state"
)
python replay.py "$rom" 12330 "${events[@]}"
