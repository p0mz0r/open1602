#!/usr/bin/env python3
"""Prints one seat's samples from a bench stdout (UTF-8 or UTF-16) as CSV.

Usage: python -I seat.py RUN.out SEAT [MINUTE ...]
"""
import re
import sys

raw = open(sys.argv[1], "rb").read()
text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "replace")
seat = int(sys.argv[2])
want = {int(m) for m in sys.argv[3:]}
minute = None
rows = []
lines = text.splitlines()
for i, line in enumerate(lines):
    m = re.match(r"\s+(\d+)\s+[\d.]+\s", line)
    if m and "player" not in line:
        minute = int(m.group(1))
        continue
    m = re.match(rf"\s+player {seat}: (\d+) cities, (\d+) inhabitants, (-?\d+) gold, (\d+) units", line)
    if m and minute is not None and (not want or minute in want):
        nxt = lines[i + 1]
        t = re.search(r"taxes (\d+)/min, running costs (\d+)/min, sales (\d+)/min, purchases (\d+)/min", nxt)
        classes = " ".join(f"{k}:{n}({s})" for k, n, s in re.findall(r"(\d+):(\d+) \(content (\d+)", nxt))
        rows.append([minute, *m.groups(), *(t.groups() if t else ("",) * 4), classes])
print("minute,cities,residents,gold,units,tax,running_costs,sales,purchases,classes(content)")
for r in rows:
    print(",".join(str(x) for x in r))
