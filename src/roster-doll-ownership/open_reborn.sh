#!/usr/bin/env bash
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
dir=$1; seed=$2; mkdir "$dir"
ev=(0:loadbattery:"$seed" 375:p:3 390:r 650:p:3 665:r 850:p:8 858:r
    1270:s:"$dir/field.png" 1295:p:3 1300:r 1420:s:"$dir/command.png"
    1480:p:8 1487:r 1690:s:"$dir/talisdam.png")
for n in 1800 1860 1920 1980; do ev+=("$n:p:5" "$((n+7)):r");done
ev+=(2040:s:"$dir/reborn-selected.png" 2105:p:8 2112:r)
for n in $(seq 2260 155 2725); do ev+=("$n:p:8" "$((n+7)):r" "$((n+125)):s:$dir/$n.png" "$((n+130)):save:$dir/$n.state");done
python telemetry.py skeleton-full-lab.gba 2935 "${ev[@]}" 2920:save:"$dir/ready.state" 2920:battery:"$dir/ready.sav" 2920:s:"$dir/ready.png"
