#!/usr/bin/env bash
# Run in a lab directory with the pinned recovery ROM, cores and prior replay scripts.
set -euo pipefail
export QUEST_TEST_EPOCH=1797024500 TZ=UTC
for set in sky mgba; do
  case $set in sky) original=sky-second-record.sav;; *) original=second-record.sav;; esac
  for variant in original upgraded; do
    case $variant in original) save=$original;; *) save=$set-upgraded.sav;; esac
    mkdir -p sky-${set}-${variant} mgba-${set}-${variant}
    (cd sky-${set}-${variant}
     python ../inputs.py cold | ../sky-probe ../recovery.gba "../$save" "$QUEST_TEST_EPOCH" > log) &
    out=mgba-${set}-${variant}
    events=(0:loadbattery:"$save" 375:p:3 390:r 650:p:3 665:r 850:p:8 865:r 1295:p:3 1300:r)
    for frame in 1455 1493 1531 1569; do events+=("$frame:p:5" "$((frame+5)):r"); done
    events+=(1607:p:8 1612:r)
    i=0
    for frame in $(seq 1760 165 4400); do
      printf -v n '%02d' "$i"
      events+=("$frame:p:8" "$((frame+5)):r" "$((frame+140)):s:$out/cold-$n.png" "$((frame+140)):save:$out/cold-$n.state")
      i=$((i+1))
    done
    LD_PRELOAD="$PWD/fixed_rtc.so" python replay.py recovery.gba 4600 "${events[@]}" 4600:battery:"$out/cold.sav" > "$out/log" &
  done
done
wait
mkdir -p sky-reset-migrated sky-cancel-migrated
(cd sky-reset-migrated; python ../reset_inputs.py | ../sky-probe ../recovery.gba ../sky-upgraded.sav "$QUEST_TEST_EPOCH" > log)
(cd sky-cancel-migrated; python ../reset_inputs.py cancel | ../sky-probe ../recovery.gba ../sky-upgraded.sav "$QUEST_TEST_EPOCH" > log)
for variant in reset cancel; do
  out=mgba-${variant}-migrated
  mkdir -p "$out"
  events=(0:loadbattery:mgba-upgraded.sav 375:p:3 390:r 650:p:3 665:r
       850:p:5 856:r 900:p:7 906:r 980:p:8 988:r)
  for frame in 1450 1750 2025 2300 2600 2850 3220 3425 3630 3835 4040; do
    events+=("$frame:p:8" "$((frame+7)):r")
  done
  events+=(4245:s:"$out/confirmation.png")
  if [[ $variant == reset ]]; then
    for frame in 4245 4450 4655 4860 5065; do
      events+=("$frame:p:8" "$((frame+7)):r")
    done
  else
    events+=(4275:p:7 4285:r 4320:p:8 4328:r 4655:p:8 4662:r)
  fi
  LD_PRELOAD="$PWD/fixed_rtc.so" python replay.py recovery.gba 5751 "${events[@]}" \
    5750:s:"$out/final.png" 5750:battery:"$out/reset.sav" > "$out/log" &
done
wait
