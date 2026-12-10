#!/usr/bin/env bash
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1 dir=$2 seed=$3 buttons=$4 coins=$5
mkdir "$dir"
ev=(0:loadbattery:"$seed" 375:p:3 390:r 650:p:3 665:r 850:p:8 858:r
    1260:wallet:"$coins" 1295:p:3 1300:r 1480:p:8 1487:r)
for n in 1800 1860 1920 1980; do ev+=("$n:p:5" "$((n+7)):r");done
ev+=(2105:p:8 2112:r)
for n in $(seq 2260 155 2725); do ev+=("$n:p:8" "$((n+7)):r");done
ev+=(2940:p:8,"$buttons" 3060:r)
for n in $(seq 3200 160 5870); do ev+=("$n:p:8" "$((n+7)):r");done
for n in 3670 3810 3990 4780 5400; do ev+=("$n:s:$dir/check-$n.png" "$((n+5)):save:$dir/check-$n.state");done
for n in 4800 5600; do ev+=("$n:p:3" "$((n+10)):r");done
python telemetry.py "$rom" 6205 "${ev[@]}" 6200:save:"$dir/end.state" 6200:battery:"$dir/end.sav" 6200:s:"$dir/end.png"
