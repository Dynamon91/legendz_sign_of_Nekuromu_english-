#!/usr/bin/env bash
set -euo pipefail
args=()
if [[ $# -eq 3 ]]; then args=(--rom "$1" --core "$2" --harness "$3"); elif [[ $# -ne 0 ]]; then exit 2; fi
before=$(sha256sum cases/*.sav)
for n in hexadragon hexadragon-sky skeleton griffin werewolf; do
  python migrate_reborn.py "cases/$n.sav" "migrated/$n.sav" "${args[@]}" >"logs/$n.log" 2>&1 &
done
wait
for n in already wrong-species ambiguous duplicate corrupt unknown-resigned unverified-campaign retired torn active short; do
  if python migrate_reborn.py "cases/$n.sav" "migrated/$n.sav" "${args[@]}" >"logs/$n.log" 2>&1; then
    echo "Unexpected acceptance: $n" >&2; exit 1
  fi
  test ! -e "migrated/$n.sav"
done
test "$before" = "$(sha256sum cases/*.sav)"
for n in hexadragon hexadragon-sky skeleton griffin werewolf; do test -f "migrated/$n.sav"; done
if python migrate_reborn.py cases/griffin.sav migrated/griffin.sav "${args[@]}" >logs/existing-output.log 2>&1; then exit 1; fi
if python migrate_reborn.py cases/griffin.sav cases/griffin.sav "${args[@]}" >logs/same-path.log 2>&1; then exit 1; fi
if python migrate_reborn.py cases/griffin.sav "${args[@]}" >logs/dry-run.log 2>&1; then
  grep -q 'Check only' logs/dry-run.log
else
  exit 1
fi
printf '%s\n' '5 accepted copies, 11 refused fixtures, overwrite refused, check-only verified.'
