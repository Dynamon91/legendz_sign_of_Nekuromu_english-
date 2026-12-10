set -eu
export QUEST_TEST_EPOCH="${QUEST_TEST_EPOCH:-1797111200}" LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
dir=$1;type=$2;source=$3
mkdir -p "$dir"
ev=(0:"$type":"$source")
if [[ $type == loadbattery ]]; then
 ev+=(375:p:3 390:r 650:p:3 665:r 850:p:8 858:r)
fi
ev+=(1270:s:"$dir/field.png" 1295:p:3 1300:r 1420:s:"$dir/command.png")
for f in 1455 1493 1531 1569; do ev+=("$f:p:5" "$((f+5)):r"); done
ev+=(1600:s:"$dir/highlight.png" 1607:p:8 1612:r)
for f in $(seq 1760 155 6200); do ev+=("$f:p:8" "$((f+5)):r" "$((f+120)):s:$dir/$f.png" "$((f+122)):save:$dir/$f.state");done
python telemetry.py "${TEST_ROM:-skeleton-full-lab.gba}" 6350 "${ev[@]}" 6345:battery:"$dir/end.sav" 6345:save:"$dir/end.state"
