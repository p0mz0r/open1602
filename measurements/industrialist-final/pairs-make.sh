set -e
E=../bin/o1602-tool.exe
for sp in "17 0" "17 300" "18 0"; do set -- $sp; n=s$1-p$2
 $E bench --players 5 --seed $1 --minutes 1 --period 1 --level 2 --ai open1602 --ai-phase $2 --industrialists 1 --out start-$n.o1602 >start-$n.out 2>&1
 cp start-$n.o1602 cast-$n.o1602
 for a in "0 1" "1 4" "2 2" "7 3"; do set -- $a; $E aggressor cast-$n.o1602 cast-$n.o1602 --overwrite --player $1 --character $2 >/dev/null; done
 for c in 5 3; do $E aggressor cast-$n.o1602 in-$n-c$c.o1602 --player 3 --character $c >/dev/null; echo "in-$n-c$c: $($E aggressor in-$n-c$c.o1602 | tr '\n' ' ')"; done
done
