#!/usr/bin/env bash
# QA-only snapshot. Do not use on any player's save.
set -euo pipefail
export QUEST_TEST_EPOCH=1797111200 LD_PRELOAD="$PWD/fixed_rtc.so" TZ=UTC
mkdir owned
ev=(0:load:ally-owned-control.state)
for f in $(seq 100 160 5000); do ev+=("$f:p:8" "$((f+7)):r" "$((f+130)):s:owned/$f.png"); done
python telemetry.py lab.gba 5230 "${ev[@]}" 5220:battery:owned/end.sav 5220:save:owned/end.state
