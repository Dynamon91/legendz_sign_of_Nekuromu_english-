#!/usr/bin/env bash
# Run with replay.py, mgba_libretro.so and fixed_rtc.so beside it.
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1; seed=$2; dir=$3
mkdir "$dir"
ev=(0:loadbattery:"$seed" 375:p:3 390:r 650:p:3 665:r 850:p:8 858:r)
for frame in $(seq 1300 155 3500); do
    ev+=("$frame:p:8" "$((frame+7)):r" "$((frame+120)):s:$dir/$frame.png")
done
python replay.py "$rom" 3900 "${ev[@]}" 3890:battery:"$dir/end.sav" 3890:save:"$dir/end.state"
