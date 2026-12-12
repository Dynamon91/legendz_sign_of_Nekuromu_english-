#!/usr/bin/env bash
# Desktop engine smoke test only, not Android APK acceptance.
set -euo pipefail

if [ "$#" -ne 3 ]; then
    echo "Usage: $0 PINNED_V5_PROBE EXACT_ROM EMPTY_TEST_DIRECTORY" >&2
    exit 2
fi
root=$(cd "$(dirname "$0")/.." && pwd)
probe=$(realpath "$1")
rom=$(realpath "$2")
dir=$(realpath -m "$3")
mkdir -p "$dir"
cd "$dir"
if [ -n "$(ls -A)" ]; then
    echo 'Choose an empty disposable directory.' >&2
    exit 2
fi
printf '%s  %s\n' 8dc435498b3b8b4bcd10acea53fafb71cf2472b69be75b631a17019963f0005c "$rom" | sha256sum -c
gzip -dc "$root/counter-qa/third-return-sky.sav.gz" > legendz.sav
printf '%s  %s\n' 3b1124cf04a7780270ba70a17b1d59b8400396feef4ebf4b558d3463df2606a2 legendz.sav | sha256sum -c

export TZ=UTC
tapes="$root/fire-den-training"
"$probe" "$rom" legendz.sav 1797112800 < "$tapes/wind-xp-tip-depart.sky" > depart.log
cp legendz.sav pending.sav
"$probe" "$rom" legendz.sav 1797113400 < "$tapes/wind-xp-tip-return.sky" > return.log
cp legendz.sav returned.sav
"$probe" "$rom" legendz.sav 1797113460 < "$tapes/continue.sky" > cold.log
cmp legendz.sav returned.sav
"$probe" "$rom" legendz.sav 1797113520 < "$tapes/wind-xp-tip-depart.sky" > second-depart.log
grep -q 'flash128=1 dirty=1 .* xp=176 active=1$' depart.log
grep -q 'flash128=1 dirty=1 .* xp=288 active=0$' return.log
grep -q 'flash128=1 dirty=0 .* xp=288 active=0$' cold.log
grep -q 'flash128=1 dirty=1 .* xp=288 active=1$' second-depart.log
sha256sum -c <<'HASHES'
14fab591a4c34d452c3a9b747daae031544e0a156882e1a1910fa0c5e93794b3  pending.sav
46dcf0d8c5bd3ecb7a97be822769e2e2327f57d2f648a859ba884da5f28f7fb1  returned.sav
db4efeea029588819ba184e58943716856dbb4153abec34c2fb6a46e55241be2  legendz.sav
HASHES
for f in pending.sav returned.sav legendz.sav; do
    test "$(stat -c %s "$f")" = 131072
    sha256sum "$f"
done
for f in depart return cold second-depart; do
    printf '\n%s\n' "$f"
    grep -E 'flash128|Saved:' "$f.log" | tail -3
done
