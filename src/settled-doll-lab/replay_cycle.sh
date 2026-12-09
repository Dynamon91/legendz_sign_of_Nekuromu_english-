#!/bin/bash
set -eu
export QUEST_TEST_EPOCH=${EPOCH:-1797024220} LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1; seed=$2; name=$3; limit=${4:-6800}
mkdir -p "$name"
python replay.py "$rom" "$limit" "0:loadbattery:$seed" 375:p:3 390:r 650:p:3 665:r 850:p:8 865:r 1295:p:3 1300:r $(for i in 1455 1493 1531 1569; do echo "$i:p:5 $((i+5)):r"; done) 1607:p:8 1612:r $(for i in $(seq 1760 165 $((limit-5))); do echo "$i:p:8 $((i+5)):r"; echo "$((i-1)):s:$name/$i.png $((i-1)):save:$name/$i.state"; done) "$((limit-1)):battery:$name/end.sav"
