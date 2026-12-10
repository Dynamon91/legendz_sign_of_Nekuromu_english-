#!/usr/bin/env bash
# Give the verified Wisp pre-summon state and the field command menu state.
set -euo pipefail
rom=$1 wisp=$2 field=$3 out=$4
mkdir -p "$out"
python3 telemetry.py "$rom" 1700 0:load:"$wisp" 125:p:8 132:r 750:p:5 759:r 850:p:8 861:r "950:s:$out/battle-items.png" 1000:p:11 1007:r "1150:s:$out/spirit-dew.png" 1250:p:0 1257:r 1375:p:8 1382:r 1450:p:7 1458:r 1510:p:11 1518:r "1600:s:$out/antidote.png"
python3 telemetry.py "$rom" 440 0:load:"$field" 90:p:5 97:r 160:p:8 170:r "300:s:$out/field-items.png"
