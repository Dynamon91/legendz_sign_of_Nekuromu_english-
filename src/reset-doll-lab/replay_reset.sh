#!/bin/bash
set -eu
export QUEST_TEST_EPOCH=1797024220 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1; seed=$2; name=$3; choice=$4
mkdir -p "$name"
events=(375:p:3 390:r 650:p:3 665:r 850:p:5 856:r 900:p:7 906:r 980:p:8 988:r)
for i in 1450 1750 2025 2300 2600 2850 3220 3425 3630; do events+=("$i:p:8" "$((i+7)):r"); done
if [[ $choice == late-cancel ]]; then
 for i in 3835 4040 4245 4450 4655; do events+=("$i:p:8" "$((i+7)):r"); done
 events+=(4815:p:7 4825:r 4860:p:8 4867:r)
elif [[ $choice == cancel ]]; then 
 events+=(3810:p:7 3817:r 3835:p:8 3843:r)
else
 for i in 3835 4040 4245 4450 4655 4860 5065; do events+=("$i:p:8" "$((i+7)):r"); done
fi
python replay.py "$rom" 5750 "0:loadbattery:$seed" "${events[@]}" $(for i in 950 3150 3790 3825 3990 4200 4390 4600 4790 5000 5210 5420 5620; do echo "$i:s:$name/$i.png $i:save:$name/$i.state"; done) "5745:battery:$name/end.sav"
