#!/usr/bin/env bash
# All three boots load only cartridge batteries. No emulator snapshot is loaded.
set -euo pipefail
seed=$1
python replay_native_first.py starter.gba "$seed" real-first
bash diary_return.sh return-first real-first/end.sav
QUEST_TEST_EPOCH=1797112000 bash menu_returned.sh restored loadbattery return-first/end.sav
