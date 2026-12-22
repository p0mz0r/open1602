"""Slice A mechanism counts for one seat from logged bench runs (O1602_AI_LOG=1).

usage: python -I summarize.py RUN_DIR [PLAYER] > summary.tsv
Reads RUN_DIR/{arm}-p{phase}.err (AI log) and .txt (bench stdout with --per-player).
"""
import re
import sys
from collections import Counter
from pathlib import Path

run_dir = Path(sys.argv[1])
seat = sys.argv[2] if len(sys.argv) > 2 else "9"
prefix = re.compile(r"^\[ai (\d+) (\d+)s\] (.*)$")
cols = ["run", "goal_changes", "goal_land", "goal_military", "goal_economy", "goal_gold", "wars_declared",
        "wars_on_seat", "colonies_founded", "colony_crops", "partner_stances", "pressure_stances", "hostile_stances",
        "partners_at_end", "end_cities", "end_inhabitants", "end_gold"]
print("\t".join(cols))
for err in sorted(run_dir.glob("*-p*.err")):
    goals, stances, final = Counter(), Counter(), {}
    wars = wars_on = founded = 0
    crops = []
    with err.open(encoding="utf-8", errors="replace") as f:
        for line in f:
            m = prefix.match(line)
            if not m:
                continue
            who, text = m.group(1), m.group(3)
            if who != seat:
                if re.match(rf"(declares war on|attack starts the war on) player {seat}\b", text):
                    wars_on += 1
                continue
            if text.startswith("goal: "):
                goals[text[6:].strip()] += 1
            elif text.startswith("declares war on player") or text.startswith("attack starts the war on player"):
                wars += 1
            elif re.match(r"found a city on island \d+ at .*: built", text):
                founded += 1
            elif (fc := re.match(r"found from plan \d+ crop (\d+)", text)):
                crops.append(fc.group(1))  # 255: any crop (land)
            elif (s := re.match(r"stance towards player (\d+): (\d)", text)):
                stances[s.group(2)] += 1
                final[s.group(1)] = s.group(2)
    end = ("", "", "")
    txt = err.with_suffix(".txt")
    if txt.exists():
        for line in txt.read_text(encoding="utf-8", errors="replace").splitlines():
            if (e := re.match(rf"\s+player {seat}: (\d+) cities, (\d+) inhabitants, (-?\d+) gold", line)):
                end = e.groups()  # the last sample is minute 120
    row = [err.stem, sum(goals.values()), goals["land"], goals["military"], goals["economy"], goals["gold"], wars,
           wars_on, founded, ",".join(crops) or "-", stances["1"], stances["2"], stances["3"], sum(v == "1" for v in final.values()), *end]
    print("\t".join(str(v) for v in row))
