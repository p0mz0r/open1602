"""Collect paired 9 Gigantes runs after baseline/run.ps1. See sprawl-port.md."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import metrics

RUN = re.compile(r"\[ai (\d+) (\d+)s\] small tool run: ship \d+, (\d+) t from city (\d+/\d+) to (\d+/\d+)")
USE = re.compile(r"  construction ware (\d+): (\d+) units in (\d+) closed minutes, (\d+) free")
TOWN = re.compile(r"town of player \d+ island \d+ #\d+: .*?, (\d+) lacking services,")
DISTRICT = re.compile(r"\[ai (\d+) \d+s\] city (\d+/\d+): district at (\d+,\d+)")


def decisions(lines):
    sent, received, centres = {}, {}, set()
    runs = tonnes = batches = 0
    for line in lines:
        if m := RUN.match(line):
            runs += 1
            tonnes += int(m[3])
            sent[m[1], m[4]] = int(m[2])
            key = m[1], m[5]
            if key in sent and int(m[2]) > sent[key]:
                delay = int(m[2]) - sent[key]
                received[key] = min(received.get(key, delay), delay)
        if m := DISTRICT.match(line):
            centres.add(m.groups())
        if "district batch " in line and line.rstrip().endswith(": housing"):
            batches += 1
    return dict(small_runs=runs, tonnes=tonnes, donors=len(sent), centres=len(centres),
                housing_orders=batches, donor_receipts_seconds={f"{p}:{c}": d for (p, c), d in received.items()})


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def collect(root, before, after, tool):
    names = [f"{arm}-p{phase}" for arm in (before, after) for phase in (0, 300, 900)]
    if digest(root / f"{after}-p0.o1602") != digest(root / f"{after}-trace.o1602"):
        raise ValueError("tracing changed the end save")
    for name in names:
        players, minutes, tick = metrics.bench(root / f"{name}.log")
        if [m["minute"] for m in minutes] != list(range(5, 121, 5)) or not tick.get("state_hash"):
            raise ValueError(f"{name}: incomplete bench output")
        save = root / f"{name}.o1602"
        with tempfile.TemporaryDirectory() as tmp:
            state = Path(tmp) / "state.txt"
            with state.open("wb") as out:
                subprocess.run([Path(tool).resolve(), "state", save, "--city-metrics", "--towns"], stdout=out, check=True)
            cities = metrics.cities(state)
            lines = state.read_text(errors="replace").splitlines()
        lacking = [int(m[1]) for line in lines if (m := TOWN.match(line))]
        ledger = {}
        for line in lines:
            if m := USE.match(line):
                item = ledger.setdefault(m[1], dict(units=0, minutes=0, cities=0))
                item["units"] += int(m[2])
                item["minutes"] += int(m[3])
                item["cities"] += 1
        giants = [c for c in cities if c["island"] in metrics.GIANTS]
        if len(giants) != 9 or not lacking or len(ledger) != 3 or sum(c["houses"] for c in cities) != minutes[-1]["houses"]:
            raise ValueError(f"{name}: incomplete city data")
        yield dict(run=name, total=minutes[-1], players=players, tick=tick, giant_cities=giants,
                   unserved=sum(lacking), construction=ledger, sha256=digest(save))
    trace = root / f"{after}-trace.trace"
    with trace.open(errors="replace") as f:
        yield dict(run=trace.stem, **metrics.trace_counts(trace), **decisions(f))


if __name__ == "__main__":
    metrics.demo()
    test = decisions(["[ai 1 4s] small tool run: ship 3, 5 t from city 5/0 to 4/0",
                      "[ai 2 6s] small tool run: ship 4, 3 t from city 2/0 to 5/0",
                      "[ai 1 7s] small tool run: ship 5, 3 t from city 3/0 to 5/0"])
    assert test["donor_receipts_seconds"] == {"1:5/0": 3} and test["tonnes"] == 11
    for row in list(collect(Path(sys.argv[1]), *sys.argv[2:])):
        print(json.dumps(row, sort_keys=True))
