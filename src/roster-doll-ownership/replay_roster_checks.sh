#!/usr/bin/env bash
# Run with both verified, English-lab profile hatches already recorded.
set -euo pipefail
new=roster-english.gba
old=skeleton-full-lab.gba
python make_roster_cases.py griffin/end.sav werewolf/end.sav griffin-english/end.sav werewolf-english/end.sav cases
for f in cases/*.sav; do
    n="$(basename "$f" .sav)"
    rom=$new
    [[ $n != legacy-wrong ]] || rom=$old
    TEST_ROM="$rom" QUEST_TEST_EPOCH=1797111200 bash roster_cold.sh "cold-$n" loadbattery "$f" > "cold-$n.log"
done
for n in griffin werewolf; do
    TEST_ROM="$new" QUEST_TEST_EPOCH=1797111200 bash first_profile_quest.sh "$n-depart" loadbattery "$n-english/end.sav" > "$n-depart.log"
    TEST_ROM="$new" bash diary_return.sh "$n-return" "$n-depart/end.sav" > "$n-return.log"
    TEST_ROM="$new" QUEST_TEST_EPOCH=1797112000 bash roster_cold.sh "$n-restored" loadbattery "$n-return/end.sav" > "$n-restored.log"
done
