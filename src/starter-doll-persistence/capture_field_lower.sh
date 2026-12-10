#!/usr/bin/env bash
# Make a separate native field save from the pinned pre-quest control state.
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
prequest=$1; starter=$2
mkdir fieldsave
ev=(0:loadbattery:"$starter" 0:load:"$prequest" 80:p:3 90:r 240:p:5 247:r
    310:p:5 317:r 400:p:8 408:r)
for n in $(seq 550 155 3300); do ev+=("$n:p:8" "$((n+7)):r"); done
python telemetry.py starter.gba 3500 "${ev[@]}" 3495:battery:fieldsave/campaign.sav
