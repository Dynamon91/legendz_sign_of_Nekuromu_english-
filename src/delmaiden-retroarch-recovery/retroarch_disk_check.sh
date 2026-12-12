#!/usr/bin/env bash
# Real headless RetroArch frontend; each test imports from a disposable .srm.
set -euo pipefail
ra="$(realpath "$1")"
stock="$(realpath "$2")"
patched="$(realpath "$3")"
rom="$(realpath "$4")"
old128="$(realpath "$5")"
old64="$(realpath "$6")"
clean="$(realpath "$7")"
d="$(mktemp -d "$PWD/ra-check-XXXXXX")"
echo "$d"
run() {
    local label=$1 core=$2 seed=$3 image=$4
    local x="$d/$label"
    mkdir -p "$x/home" "$x/save"
    cp "$seed" "$x/save/legendz.srm"
    ln -s "$image" "$x/legendz.gba"
    cat > "$x/retroarch.cfg" <<EOF
video_driver = "null"
audio_driver = "null"
input_driver = "null"
input_joypad_driver = "null"
menu_driver = "rgui"
video_vsync = "false"
audio_sync = "false"
audio_enable = "false"
savefile_directory = "$x/save"
savestate_directory = "$x/save"
system_directory = "$x/home"
save_file_compression = "false"
savestate_auto_save = "false"
savestate_auto_load = "false"
config_save_on_exit = "false"
sort_savefiles_enable = "false"
sort_savestates_enable = "false"
pause_nonactive = "false"
savefiles_in_content_dir = "false"
EOF
    HOME="$x/home" XDG_CONFIG_HOME="$x/home" timeout 20 "$ra" -v --max-frames=120 -c "$x/retroarch.cfg" -L "$core" "$x/legendz.gba" > "$x/log" 2>&1
    test -f "$x/save/legendz.srm"
    printf '%s: %s bytes\n' "$label" "$(stat -c '%s' "$x/save/legendz.srm")"
    grep -iE 'partial load|Saved RAM|save ram|Updating flash chip' "$x/log" || :
}
run stock-128 "$stock" "$old128" "$rom"
run fixed-128 "$patched" "$old128" "$rom"
run stock-64 "$stock" "$old64" "$rom"
run fixed-64 "$patched" "$old64" "$rom"
run retail-control "$patched" "$old64" "$clean"
cmp "$old128" "$d/fixed-128/save/legendz.srm"
cmp -n 65536 "$old128" "$d/stock-128/save/legendz.srm"
cmp -n 65536 "$old64" "$d/fixed-64/save/legendz.srm"
cmp -n 65536 "$old64" "$d/stock-64/save/legendz.srm"
cmp "$old64" "$d/retail-control/save/legendz.srm"
python - "$old128" "$old64" "$d" <<'PY'
from pathlib import Path
import sys
a,b,out=map(Path,sys.argv[1:])
old,new=a.read_bytes(),b.read_bytes()
assert len(old)==131072 and len(new)==65536
assert old[0x1d000:0x1d004]==b'DQR1' and old[0x1d100:0x1d104]==b'DQT1'
def saved(w): return (out/w/'save/legendz.srm').read_bytes()
assert saved('stock-128')==old[:65536]+b'\xff'*65536
assert saved('fixed-128')==old
assert saved('stock-64')==saved('fixed-64')==new+b'\xff'*65536
assert saved('retail-control')==new
assert a.read_bytes()==old and b.read_bytes()==new
assert 'truncating 131072 bytes to 65536' in (out/'stock-128/log').read_text()
assert 'doing partial load' not in (out/'fixed-128/log').read_text()
print('PASS: actual RetroArch save loading and writeback verified over all five copies')
PY
