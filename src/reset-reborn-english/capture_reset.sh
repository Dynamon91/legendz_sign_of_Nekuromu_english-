set -eu
export QUEST_TEST_EPOCH=1797024500 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
rom=$1; dir=$2; mkdir -p "$dir"
ev=(0:loadbattery:"$3" 375:p:3 390:r 650:p:3 665:r 850:p:5 856:r 900:p:7 906:r 980:p:8 988:r)
for frame in 1450 1750 2025 2300 2600 2850 3220 3425 3630 3835 4040; do ev+=("$frame:p:8" "$((frame+7)):r"); done
python replay.py "$rom" 4248 "${ev[@]}" 4245:s:"$dir/confirm.png" 4245:save:"$dir/confirm.state"
