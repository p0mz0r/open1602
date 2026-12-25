# One logged minute from each hourly save: the gate's inputs for the capital.
cd /c/tmp/giant-capital; export PATH="/c/tmp/open1602-toolchain/llvm-mingw-20261202-ucrt-x86_64/bin:$PATH" ANNO1602_DIR='D:\GAMES\ANNO1602' O1602_AI_LOG=1
until grep -q " done" queue.log; do sleep 60; done
for s in industrialist-0300 industrialist-0480 industrialist-0600 industrialist-0660 industrialist-0720 industrialist-0780 industrialist-0900 industrialist-1020 industrialist-1200 settler-0600 settler-0720 settler-0780 settler-0900 settler-0960 settler-1080 settler-1200; do
/c/tmp/debt-recovery/cand/bin/o1602-tool.exe bench "C:\\tmp\\giant-capital\\runs\\$s.o1602" --minutes 1 --period 1 --ai-phase 0 > /dev/null 2> log/$s.err
echo "$s | $(grep -m1 "\[ai 9 .*report goods 7/0" log/$s.err | grep -o "food [0-9/]*\|content [0-9/]*\|short (.*" | tr '\n' ' ') | $(grep -m1 "\[ai 9 .*track city 7/0" log/$s.err | grep -oE " (14|15|16|17|18|19|20|21):[0-9/]+" | sed -E 's#:.*/([0-9]+)$#:\1#' | tr -d '\n')"
done
tail -3 queue.log; python -I hourly.py | awk '/^1[12]/'
