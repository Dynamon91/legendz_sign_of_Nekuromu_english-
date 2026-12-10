#!/usr/bin/env bash
# Run in a scratch lab directory with the existing Reborn replay tools.
set -euo pipefail
rom=$1
replay=$2
for f in matrix/*.sav; do
    n="$(basename "$f" .sav)"
    bash "$replay" "$rom" "$f" "$n" > "$n.log"
done
