"""Slice B mechanism counts for one seat from logged bench runs (O1602_AI_LOG=1).

usage: python -I summarize.py RUN.err [PLAYER]
Colony plans and foundings with the last logged `earned` (earned_income, per minute) before
them, and each war of the seat with its start, end and reason.
"""
import re
import sys

err, seat = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "9"
prefix = re.compile(r"^\[ai (\d+) (\d+)s\] (.*)$")
earned = None
plans = founded = founded_neg = plans_neg = 0
wars, open_war = [], None
with open(err, encoding="utf-8", errors="replace") as f:
    for line in f:
        m = prefix.match(line)
        if not m or m.group(1) != seat:
            continue
        t, text = int(m.group(2)), m.group(3)
        if (r := re.match(r"report: gold -?\d+, civil -?\d+, net -?\d+, earned (-?\d+)", text)):
            earned = int(r.group(1))
        elif text.startswith("colony plan: crop"):
            plans += 1
            plans_neg += earned is not None and earned < 0
            print(f"{t}s plan  earned {earned}: {text}")
        elif re.match(r"found a city on island \d+ at .*: built", text):
            founded += 1
            founded_neg += earned is not None and earned < 0
            print(f"{t}s found earned {earned}: {text}")
        elif re.match(r"(declares war on|attack starts the war on|takes up the open war on|joins its ally \d+ in the war on) player", text):
            open_war = (t, text)
        elif text.startswith("ends the war on player"):
            start = open_war[0] if open_war else None
            wars.append((start, t, text))
            open_war = None
print(f"plans {plans} (earned < 0: {plans_neg}), founded {founded} (earned < 0: {founded_neg})")
for start, end, text in wars:
    print(f"war {start}s - {end}s ({(end - start) // 60 if start else '?'} min): {text}")
if open_war:
    print(f"war open at the end since {open_war[0]}s: {open_war[1]}")
