#!/usr/bin/env bash
set -euo pipefail
export QUEST_TEST_EPOCH="${QUEST_TEST_EPOCH:-1797111800}" LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
dir=$1; seed=$2; rom=$3
mkdir "$dir"
ev=(0:loadbattery:"$seed" 375:p:3 390:r 650:p:3 665:r 850:p:8 858:r)
for f in $(seq 1300 155 15000); do
  ev+=("$f:p:8" "$((f+5)):r")
  if [[ $f -lt 9900 ]]; then
    ev+=("$((f+135)):s:$dir/$f.png" "$((f+137)):save:$dir/$f.state")
  fi
done
for f in $(seq 2300 10 2450); do ev+=("$f:s:$dir/arrival-$f.png" "$f:save:$dir/arrival-$f.state"); done
python telemetry.py "$rom" 15320 "${ev[@]}" 15310:battery:"$dir/end.sav" 15310:save:"$dir/end.state"
