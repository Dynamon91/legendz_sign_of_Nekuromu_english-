#!/usr/bin/env bash
# The previous capture must already be in sky-renamed/28990.sav.
set -euo pipefail
mkdir -p sky-renamed-cold
cd sky-renamed-cold
{
  printf 'run 375 0\nrun 15 1024\nrun 260 0\nrun 15 1024\nrun 185 0\nrun 8 1\nrun 442 0\n'
  for _ in {1..3}; do printf 'run 7 1\nrun 148 0\n'; done
  printf 'shot reopened.ppm\nram reopened.ram\nsave reopened.sav\n'
} | ../sky-reclaim ../reclaim-final.gba ../sky-renamed/28990.sav 1797111200 > log
