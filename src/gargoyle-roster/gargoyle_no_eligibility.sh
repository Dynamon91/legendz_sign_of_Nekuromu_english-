#!/usr/bin/env bash
set -euo pipefail
export LD_PRELOAD="$PWD/fixed_rtc.so" QUEST_TEST_EPOCH=1797111200 TZ=UTC
rom=$1 seed=$2
python telemetry.py "$rom" 3251 0:loadbattery:"$seed"   375:p:3 390:r 650:p:3 665:r 850:p:8 858:r   1260:wallet:300 1295:p:3 1300:r 1480:p:8 1487:r   1800:p:5 1807:r 1860:p:5 1867:r 1920:p:5 1927:r 1980:p:5 1987:r   2105:p:8 2112:r 2260:p:8 2267:r 2415:p:8 2422:r 2570:p:8 2577:r   2725:p:8 2732:r 2935:clear-reborn-bit 2940:p:8,2,10,5 3060:r   3150:s:no-eligibility.png 3155:save:no-eligibility.state 3250:battery:no-eligibility.sav
cmp -- "$seed" no-eligibility.sav
