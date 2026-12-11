#!/usr/bin/env bash
# Usage: bash verify-replays.sh ANCIENT_CITY_ROM ANCIENT_CITY_SAVE CORE_SO FONT_TTF
set -euo pipefail
test "$#" -eq 4
dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
rom=$(realpath "$1"); seed=$(realpath "$2"); core=$(realpath "$3"); font=$(realpath "$4")
work=$(mktemp -d)
printf 'Output directory: %s\n' "$work"
cd "$work"
check() { printf '%s  %s\n' "$1" "$2" | sha256sum --check; }
check 310c4295247fd97da966521374b78cd5c979a993eedfa63382203118ca73f5e0 "$rom"
check 6be668a75c4b7c3968ad0eb0bf80febde4e58f7b754cf5528a4374833d6458a4 "$seed"
check 1ebfd9fe60ead75a5f949b617775a38febffd0cc13ac4f0eef14ab9cc1b6602f "$core"
python "$dir/localize_wisp_rewards.py" "$rom" rewards.gba
python "$dir/localize_reborn_hint.py" rewards.gba dialogue.gba --font "$font"
python "$dir/localize_gray_cave_banner.py" dialogue.gba gray.gba
check 48126203b8097d40b78bd43395435c50864cadcb0dc28041e8f96f8a685a2f0f gray.gba
ln -s "$core" mgba_libretro.so
cp "$dir/../agadia-rescue-checkpoint/interactive.py" .
gcc -shared -fPIC -o fixed_rtc.so "$dir/../seaside-recovery/fixed_rtc.c" -ldl
export TZ=UTC QUEST_TEST_EPOCH=1797111200
replay() {
    local name=$1 fixture=$2 marker=$3 tape=${4:-$1}
    mkdir "$name"
    # The verified paths here are a single tape argument, as required by the harness.
    if [[ "$fixture" =~ [[:space:]] ]] || [[ "$fixture" == *'#'* ]] || [[ "$fixture" == *'&'* ]] || [[ "$fixture" == *'\'* ]]; then
        echo 'Copy the fixture to a simple path (no spaces or shell delimiters).' >&2; return 2
    fi
    sed "s#@${marker}@#${fixture}#" "$dir/$tape.txt" |
      (cd "$name"; LD_PRELOAD="$work/fixed_rtc.so" python "$work/interactive.py" "$work/gray.gba" > replay.log)
    if grep -qv '^ok ' "$name/replay.log"; then cat "$name/replay.log" >&2; return 1; fi
}
cp "$seed" seed.sav
replay equip-flood ../seed.sav CITY_BATTERY
check c66c5cd9c7a85e2c6a48b033887fde72eb15392c9ed4aa3af286bddcdfaa564e equip-flood/loadout.sav
replay wisp-victory ../equip-flood/loadout.sav FLOOD_BATTERY
check 278c44bde25b567fdd050a631dcd0c8c331a3e4089d17c8719e109432c3180f2 wisp-victory/actual.sav
replay city-to-gray-cave ../wisp-victory/actual.sav WISP_BATTERY
test "$(wc -c < city-to-gray-cave/result.sav)" -eq 65536
check bf71075052df9a0100341764d77719589f1cfb7423f9ad597794389c32ab0036 city-to-gray-cave/result.sav
replay gray-cold ../city-to-gray-cave/result.sav GRAY_BATTERY
printf 'Wisp and Gray Cave controller replays completed in fresh processes.\n'
