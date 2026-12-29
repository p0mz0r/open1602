"""Tools, iron and ore of the Industrialist over logged games, by two hours.

python -I measurements/bench/tool_ledger.py C:/tmp/tools-439144bc/runs
Reads s<seed>-m<minutes>-p<phase>-i1-log.err (O1602_AI_LOG=1). Gold covers the Kontors, not purchases
by own ships at foreign ports.
"""

import collections
import pathlib
import re
import sys

MINUTES = 120
WARES = {"22": "tools", "10": "iron", "2": "ore"}

for path in sorted(pathlib.Path(sys.argv[1]).glob("s*-log.err")):
    raw = path.read_bytes()
    text = raw.decode("utf-16" if raw[:2] == b"\xff\xfe" else "utf-8", "replace").replace("\r", "")
    text = re.sub(r"\n(?!\[ai )", "", text)  # PowerShell wraps long lines
    seats = re.findall(r"\[ai (\d+) \d+s\] track tool gold", text)  # logged for the Industrialist only
    if not seats:
        print(path.name, "no tool trade logged")
        continue
    seat = seats[0]
    flows, gold = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
    balance, history = 0, []
    for s, body in re.findall(rf"\[ai {seat} (\d+)s\] track flows \d+/\d+ ([^\n]*)", text):
        for ware, data in re.findall(r"\b(\d+):(\S+)", body):
            for name, value in re.findall(r"(\w+)=(\d+)", data) if ware in WARES else ():
                flows[(int(s) // 60 - 1) // MINUTES][ware, name] += int(value) / 32
    for s, sold, bought in re.findall(rf"\[ai {seat} (\d+)s\] track tool gold \S+ sold (\d+) bought (\d+)", text):
        gold[(int(s) // 60 - 1) // MINUTES].update(sold=int(sold), bought=int(bought))
        balance += int(sold) - int(bought)
        history.append((int(s) // 60, balance))
    print(f"\n{path.stem} seat {seat}: tool balance {balance:+}, lowest {min(b for _, b in history)}")
    print("minutes    " + "".join(f"{w + ' made/bought/sold t':>28}" for w in WARES.values()) + "   gold sold - bought")
    for k in sorted(flows):
        cells = ("/".join(f"{flows[k][w, n]:.0f}" for n in ("made", "bought", "sold")) for w in WARES)
        print(f"{k * MINUTES:4}-{(k + 1) * MINUTES:4}  " + "".join(f"{c:>28}" for c in cells)
              + f"   {gold[k]['sold'] - gold[k]['bought']:+}")
