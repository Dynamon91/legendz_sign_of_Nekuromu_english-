#!/usr/bin/env bash
# First-erase, mid-native-write and pre-Doll-sync snapshots, plus cold repeats.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
inputs="$here/../doll-reuse-lab/inputs.py"
trace="$(realpath "$1")"
clean="$(realpath "$2")"
base="$(realpath "$3")"
early="$(realpath "$4")"
first="$(realpath "$5")"
reference="$(realpath "$6")"
mkdir "$7"
cd "$7"
out="$PWD"
replay() {
    local name="$1" runner="$2" rom="$3" sav="$4" epoch="$5" mode="$6"
    mkdir "$name"
    (cd "$name"; { python3 "$inputs" "$mode"; if [[ "$name" == early-proof ]]; then
        printf 'run 1200 0\nsave final.sav\nram final.ram\n'
    fi; } | "$runner" "$rom" "$sav" "$epoch" > trace.log)
}
replay order "$trace" "$base" "$first" 1797024220 return
replay early-proof "$trace" "$early" "$first" 1797024220 return
e="$out/early-proof"
replay pending "$clean" "$early" "$e/native-erase-00000.sav" 1797024500 cold
replay native-mid "$clean" "$early" "$e/native-erase-02000.sav" 1797024500 cold
replay gap-cold "$clean" "$early" "$e/before-native-doll-write.sav" 1797024500 cold
replay final-cold "$clean" "$early" "$e/final.sav" 1797024500 cold
replay retry-same "$clean" "$early" "$e/native-erase-00000.sav" 1797024220 return
replay retry-later "$clean" "$early" "$e/native-erase-00000.sav" 1797024500 return
replay later-cold "$clean" "$early" "$out/retry-later/returned.sav" 1797024700 cold
replay retry-incomplete "$clean" "$early" "$e/before-publish.sav" 1797024220 return
python3 "$here/verify_early.py" "$out" "$first" "$reference"
