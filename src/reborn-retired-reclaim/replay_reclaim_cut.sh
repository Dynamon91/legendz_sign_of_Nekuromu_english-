#!/usr/bin/env bash
# SkyEmu v4 probe built after prep_trace.py then trace_reclaim.py.
set -euo pipefail
probe=$(realpath "$1")
rom=$(realpath "$2")
seed=$(realpath "$3")
mkdir sky-final sky-cut-reopen sky-cut-retry
(cd sky-final; python ../reborn_inputs.py | "$probe" "$rom" "$seed" 1797111200 > log)
(cd sky-cut-reopen; python ../cold_cuts.py | "$probe" "$rom" ../sky-final/after-reclaim.sav 1797111200 > log)
(cd sky-cut-retry; python ../reborn_inputs.py | "$probe" "$rom" ../sky-final/after-reclaim.sav 1797111200 > log)
