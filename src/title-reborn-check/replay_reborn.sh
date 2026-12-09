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
for i in $(seq 200 200 3699); do press "$((b+i))" 8; done
python replay.py "$rom" 29000 "0:loadbattery:$seed" "${events[@]}" $(for i in 1450 1920 11810 13960 18960 20960 21670 22430 23735 23915 24275 24635 25165 25550 25875 26550 26825 27050 27350 27850 28350 28850; do echo "$i:s:$name/$i.png $i:save:$name/$i.state"; done) "25165:battery:$name/before-reborn-save.sav" 28990:battery:"$name/end.sav"
