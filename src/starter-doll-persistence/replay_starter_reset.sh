#!/usr/bin/env bash
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1 seed=$2 mode=$3 dir=$4
mkdir "$dir"
ev=(0:loadbattery:"$seed" 375:p:3 390:r 650:p:3 665:r
    850:p:5 856:r 900:p:7 906:r 980:p:8 988:r)
for frame in 1450 1750 2025 2300 2600 2850 3220 3425 3630 3835 4040; do
    ev+=("$frame:p:8" "$((frame+7)):r")
done
ev+=(4245:s:"$dir/confirmation.png")
case "$mode" in
confirm)
  for frame in 4245 4450 4655 4860 5065; do
    ev+=("$frame:p:8" "$((frame+7)):r")
  done;;
cancel)
  ev+=(4275:p:7 4285:r 4320:p:8 4328:r 4655:p:8 4662:r);;
*) exit 2;;
esac
python replay.py "$rom" 5751 "${ev[@]}" 5750:s:"$dir/final.png" 5750:battery:"$dir/end.sav"
