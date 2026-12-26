export PATH="/c/tmp/open1602-toolchain/llvm-mingw-20261202-ucrt-x86_64/bin:$PATH" ANNO1602_DIR='D:\GAMES\ANNO1602'; unset O1602_AI_LOG
mkdir -p /c/tmp/grow/runs
one() { b=$1; save=C:/tmp/giant-capital/runs/industrialist-0780.o1602
for m in 0840 0900 0960 1020 1080 1140 1200; do s=C:/tmp/grow/runs/$b-$m
/c/tmp/grow/$b.exe bench $save --minutes 60 --period 30 --per-player --ai-phase 0 --out $s.o1602 > $s.out 2> $s.err || { echo "$b $m FAIL"; return; }
/c/tmp/grow/$b.exe state $s.o1602 --city-metrics > $s.metrics 2>&1; save=$s.o1602; echo "$b $m $(date +%T)"; done; }
one base & one cand & wait
