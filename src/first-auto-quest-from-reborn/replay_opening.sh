#!/usr/bin/env bash
# Start with the unmodified 64 KiB battery exported by the Reset/Reborn test.
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
seed=$1
replay_restart=$2
bash "$replay_restart" lab.gba "$seed" restart
run_scene() {
  local dir=$1 input=$2 stop=$3
  mkdir "$dir"
  local -a ev=(0:load:"$input")
  for f in $(seq 100 160 "$((stop-190))"); do
    ev+=("$f:p:8" "$((f+7)):r")
    if [[ $dir == aftercrab && $f -eq 5220 ]]; then
      ev+=(5350:s:"$dir/field.png" 5355:save:"$dir/5220.state")
    fi
    if [[ $dir == shore && $f -eq 10340 ]]; then
      ev+=(10470:s:"$dir/crab-xp.png")
    fi
  done
  python telemetry.py lab.gba "$stop" "${ev[@]}" "$((stop-10)):save:$dir/end.state" "$((stop-10)):battery:$dir/end.sav"
}
run_scene house restart/end.state 5230
run_scene coast house/end.state 12590
run_scene shore coast/end.state 12590
run_scene aftercrab shore/end.state 12590
bash menu.sh ally-menu load aftercrab/5220.state
