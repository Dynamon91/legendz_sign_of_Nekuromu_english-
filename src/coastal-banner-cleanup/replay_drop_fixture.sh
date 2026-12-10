#!/usr/bin/env bash
# Cold fixture: set RTC_SHIM to the fixed clock library; pass ROM, battery, output.
set -euo pipefail
rom=$1 seed=$2 out=$3
mkdir -p "$out"
export TZ=UTC QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="${RTC_SHIM:?specify the fixed RTC shared library}"
ev=("0:loadbattery:$seed" 375:p:3 390:r 650:p:3 665:r 850:p:8 858:r
    1300:p:7 1560:r 1580:p:5 1760:r 1780:p:6 2120:r 2140:p:4 2300:r
    2320:p:7 2560:r 2700:p:6 2950:r 2970:p:4 3150:r 3200:p:7 3340:r
    3350:p:5 3500:r)
for f in $(seq 4000 132 6200); do ev+=("$f:p:8" "$((f+7)):r"); done
for f in 3990 4150 5350 5940; do ev+=("$f:s:$out/$f.png"); done
python telemetry.py "$rom" 6300 "${ev[@]}" "6300:battery:$out/reward.sav"
