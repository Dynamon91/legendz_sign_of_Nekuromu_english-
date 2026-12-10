#!/usr/bin/env bash
# The pinned opening is an earlier native Skeleton Reborn checkpoint.
# All later tests open the emitted battery only, never the checkpoint.
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1 seed=$2 hatch=$3 dir=$4
mkdir "$dir"
ev=(0:loadbattery:"$seed" 0:load:"$hatch" 30:s:"$dir/30.png")
for f in $(seq 100 160 5000); do
    ev+=("$f:p:8" "$((f+7)):r" "$((f+130)):s:$dir/$f.png" "$((f+132)):save:$dir/$f.state")
done
for f in 1800 2700 3800; do ev+=("$f:p:3" "$((f+12)):r"); done
python telemetry.py "$rom" 5230 "${ev[@]}" 5220:battery:"$dir/end.sav" 5220:save:"$dir/end.state"
