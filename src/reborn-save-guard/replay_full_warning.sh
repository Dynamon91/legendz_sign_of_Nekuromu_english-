#!/bin/bash
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1; seed=$2; name=$3
mkdir -p "$name"
events=(375:p:3 390:r 650:p:3 665:r 850:p:5 858:r 980:p:8 988:r)
press() { events+=("$1:p:$2" "$(($1+7)):r"); }
for i in $(seq 1300 155 13969); do press "$i" 8; done
b=13970;press "$((b+20))" 3
for i in $(seq 200 155 4999); do press "$((b+i))" 8; done
b=18970;press "$((b+20))" 6; press "$((b+50))" 8; press "$((b+380))" 3
b=20970;press "$((b+50))" 6; press "$((b+200))" 8; press "$((b+500))" 3
b=21680;press "$((b+50))" 8; press "$((b+300))" 3; press "$((b+500))" 8
b=22440;press "$((b+50))" 8
for i in $(seq 400 180 2734); do press "$((b+i))" 8; done
b=25175;press "$((b+50))" 3
for i in 25375 25575 25775 25975 26175; do press "$i" 8; done
events+=(
  26350:s:"$name/notice.png" 26350:battery:"$name/notice.sav"
  26375:p:8 26480:s:"$name/held-a.png" 26500:r
  26520:p:8,0 26535:r 26550:s:"$name/chord.png"
  26570:p:0 26580:r 26605:s:"$name/back.png"
  26620:p:8 26635:r 26655:s:"$name/review-again.png"
  26675:p:8 26690:r
  27100:p:3 27115:r 27375:p:3 27390:r 27530:s:"$name/title.png"
  27555:p:8 27570:r
  28100:s:"$name/campaign.png" 28100:battery:"$name/reopened.sav"
  28100:save:"$name/campaign.state"
)
python replay.py "$rom" 28120 "0:loadbattery:$seed" "${events[@]}"
