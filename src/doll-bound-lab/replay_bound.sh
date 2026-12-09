#!/usr/bin/env bash
# Exact tested SkyEmu v4 stage and cold-boot cases.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
prev="$here/../doll-reuse-lab"
trace="$(realpath "$1")"
clean="$(realpath "$2")"
rom="$(realpath "$3")"
first="$(realpath "$4")"
baseline="$(realpath "$5")"
mkdir "$6"
cd "$6"
out="$PWD"
replay() {
    local dir="$1" runner="$2" sav="$3" epoch="$4" script="$5"; shift 5
    mkdir "$dir"
    (cd "$dir"; python3 "$prev/$script" "$@" | "$runner" "$rom" "$sav" "$epoch" > trace.log)
}
replay run "$trace" "$first" 1797024220 inputs.py return
replay gap "$clean" "$out/run/before-native-doll-write.sav" 1797024500 inputs.py cold
replay prefix "$clean" "$out/run/before-publish.sav" 1797024220 inputs.py return
replay late "$clean" "$out/run/native-erase-00000.sav" 1797024500 inputs.py return
replay late-cold "$clean" "$out/late/returned.sav" 1797024700 inputs.py cold
python3 "$here/make_collision.py" "$out/run/native-erase-00000.sav" "$out/conflict.sav"
replay conflict "$clean" "$out/conflict.sav" 1797024220 inputs.py return
replay reset "$clean" "$out/run/returned.sav" 1797024500 reset_inputs.py
replay reset-cold "$clean" "$out/reset/reset.sav" 1797024500 inputs.py cold
python3 "$here/verify_bound.py" "$out" "$baseline"
