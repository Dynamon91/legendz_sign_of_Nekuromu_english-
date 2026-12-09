#!/usr/bin/env bash
# Battery-only restarts captured at individual emulated flash operations.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cut="$(realpath "$1")"
clean="$(realpath "$2")"
rom="$(realpath "$3")"
full="$(realpath "$4")"
settled="$(realpath "$5")"
out="$6"
mkdir "$out"
cd "$out"
root="$PWD"
mkdir ret rst boot
(cd ret; python3 "$here/inputs.py" return | LEGENDZ_CUT_ROUTE=return "$cut" "$rom" "$full" 1797024220 > trace.log) &
a=$!
(cd rst; python3 "$here/reset_inputs.py" | LEGENDZ_CUT_ROUTE=reset "$cut" "$rom" "$settled" 1797024500 > trace.log) &
b=$!
wait "$a" "$b"
for group in ret rst; do
    for save in "$root/$group"/*.sav; do
        case "$save" in */returned.sav|*/reset.sav) continue;; esac
        name="$(basename "$save" .sav)"
        mkdir "$root/boot/$name"
        (cd "$root/boot/$name"; python3 "$here/inputs.py" cold | "$clean" "$rom" "$save" 1797024500 > trace.log) &
    done
    # Limit concurrent instances.
    wait
done
mkdir reset-retry
(cd reset-retry; python3 "$here/reset_inputs.py" | "$clean" "$rom" "$root/rst/partial-reset.sav" 1797024500 > trace.log)
python3 "$here/verify_cuts.py" "$root" "$full" "$settled"
