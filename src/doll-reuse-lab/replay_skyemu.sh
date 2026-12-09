#!/usr/bin/env bash
# Exact fixed-clock desktop SkyEmu v4 test, using private disposable fixtures.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
runner="$(realpath "$1")"
rom="$(realpath "$2")"
pending="$(realpath "$3")"
work="$4"
mkdir "$work"
cd "$work"
work="$PWD"
cp "$pending" open.sav
python3 "$here/full_fixtures.py" open.sav fixtures
cp fixtures/first-pinned.sav first.sav

replay() {
    local run="$1" save="$2" epoch="$3" script="$4"; shift 4
    mkdir "$run"
    (cd "$run"; python3 "$here/$script" "$@" | "$runner" "$rom" "$save" "$epoch" > replay.log)
}
replay before "$work/first.sav" 1797024220 inputs.py before
replay open "$work/open.sav" 1797024220 inputs.py return
replay first "$work/first.sav" 1797024220 inputs.py return
replay both "$work/fixtures/both-pinned.sav" 1797024220 inputs.py return
replay restart "$work/first/returned.sav" 1797024500 inputs.py cold
replay cancel "$work/first/returned.sav" 1797024500 reset_inputs.py cancel
replay reset "$work/first/returned.sav" 1797024500 reset_inputs.py
replay cleared "$work/reset/reset.sav" 1797024500 inputs.py cold
python3 "$here/verify_skyemu_reuse.py" "$work" --reset
