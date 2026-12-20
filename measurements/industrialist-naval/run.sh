#!/usr/bin/env bash
# Usage: run.sh WORKDIR   (WORKDIR holds o1602-tool-<sha>.exe and the 5-minute base saves <case>.o1602)
# Makes the start saves, then runs before and after from each in SEGMENT-minute bench calls with
# O1602_AI_LOG=1, and writes per segment: bench output, AI log, ship census (state tool).
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
. "$here/config.sh"
W=$1; cd "$W"
export PATH="/c/tmp/open1602-toolchain/llvm-mingw-20261202-ucrt-x86_64/bin:$PATH"
export ANNO1602_DIR='D:\GAMES\ANNO1602'
census() { "./o1602-tool-$AFTER_SHA.exe" state "$1" 2>/dev/null | grep -oE 'figure [0-9]+, owner [0-9]+' | sort | uniq -c; }
arm() {  # case start arm
  local c=$1 a=$2 d=runs/$1/$2
  mkdir -p "$d"; cp "start/$c.o1602" "$d/m0.o1602"; census "$d/m0.o1602" > "$d/m0.ships"
  for i in $(seq 1 "$SEGMENTS"); do
    local m=$((i * SEGMENT)) p=$(((i - 1) * SEGMENT))
    O1602_AI_LOG=1 "./o1602-tool-$a.exe" bench "$d/m$p.o1602" --minutes "$SEGMENT" --period "$SEGMENT" --per-player \
      --out "$d/m$m.o1602" > "$d/m$m.out" 2> "$d/m$m.log"
    census "$d/m$m.o1602" > "$d/m$m.ships"
    [ "$p" -gt 0 ] && rm -f "$d/m$p.o1602"
  done
}
mkdir -p start
for cs in $CASES; do
  c=${cs%%:*}; s=${cs##*:}
  [ -f "start/$c.o1602" ] || "./o1602-tool-$AFTER_SHA.exe" bench "$c.o1602" --minutes "$s" --period "$s" --out "start/$c.o1602" > "start/$c.out" 2>&1
  for a in $ARMS; do [ -d "runs/$c/$a" ] || arm "$c" "$a" & done
done
wait
# Tick cost: alone, one run at a time, wall clock, fastest of 3 per tick, the first 20 minutes from
# each start save (fleet defense acts in them in every case).
mkdir -p timing
for cs in $CASES; do c=${cs%%:*}; for a in $ARMS; do
  [ -f "timing/$c-$a.out" ] || "./o1602-tool-$a.exe" bench "start/$c.o1602" --minutes 20 --period 20 --wall --repeat 3 > "timing/$c-$a.out" 2>&1
done; done
sha256sum s11.o1602 s5.o1602 g11.o1602 start/*.o1602 o1602-tool-*.exe > hashes.sha256
