"""Collect serial 120-minute runs. Pass the raw output directory."""
import csv
import hashlib
import math
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "baseline"))
from metrics import bench

root = Path(sys.argv[1])
ticks = 144000
runs, summaries, reuse, scopes = [], [], [], []


def write(name, columns, rows):
    with (here / (name + ".tsv")).open("w", newline="") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow(columns.split())
        out.writerows(rows)


def identity(stem):
    log = stem.with_suffix(".log")
    _, minutes, result = bench(log)
    assert [m["minute"] for m in minutes] == list(range(5, 121, 5))
    # Keep every player line verbatim. Strip the four CPU timing columns.
    block = log.read_bytes().split(b"walkers", 1)[1].split(b"all ticks:", 1)[0]
    samples, count = re.subn(rb"(?m)^( +\d+) +[\d.]+ +\d+ +\d+ +\d+ ", rb"\1 ", block)
    assert count == 24 and samples.count(b" player ") == 240
    result["ships"] = float(re.search(rb"(?m)^ships +[\d.]+% +([\d.]+)", log.read_bytes())[1]) / 1000
    with stem.with_suffix(".o1602").open("rb") as f:
        save = hashlib.file_digest(f, "sha256").hexdigest()
    return result, [result["state_hash"], save, hashlib.sha256(samples).hexdigest()]


def profile(stem):
    walls, rows = [], []
    with stem.with_suffix(".tsv").open() as f:
        for line in f:
            kind, *v = line.split()
            if kind == "T":
                tick, wall = map(int, v[:2])
                assert tick == len(walls) + 1
                walls.append(wall)
                if 20_000_000 <= wall < 100_000_000:
                    rows.append((wall, {}))
            elif kind == "S":
                assert rows[-1][0] == wall
                rows[-1][1][v[0]] = tuple(map(int, v[1:4]))
            elif kind == "R":
                reuse.append([stem.name, *v])
    assert len(walls) == ticks
    assert all(sum(x[2] for x in data.values()) == w for w, data in rows)
    # The central one percentage point around p99, restricted to the same band.
    lo, hi = (sorted(walls)[int(ticks * q) - 1] for q in (.985, .995))
    for label, group in (("20-100", rows), ("p99", [(w, d) for w, d in rows if lo <= w <= hi])):
        totals = [Counter() for _ in range(3)]
        dominant = Counter()
        for w, data in group:
            dominant[max(data, key=lambda k: data[k][2])] += 1
            for key, values in data.items():
                for total, value in zip(totals, values):
                    total[key] += value
        for key in totals[2]:
            scopes.append([stem.name, label, len(group), key, *(c[key] for c in totals), dominant[key]])
    return walls


def stats(times):
    t = sorted(times)
    return [round(mean(t) / 1e6, 4), round(100 * sum(x > 6250000 for x in t) / len(t), 3),
            *(round(t[math.ceil(q * len(t)) - 1] / 1e6, 4) for q in (.95, .99, 1))]


for arm in ("giants", "industrialist"):
    baseline = {}
    for version in (sys.argv[2:] or ["base", "band", "fleet", "supply"]):
        pooled, cpu, ai, ships = [], [], [], []
        for phase in (0, 300, 900):
            stem = root / f"{version}-{arm}-{phase}"
            result, hashes = identity(stem)
            if version == "base":
                baseline[phase] = hashes
            assert hashes == baseline[phase], stem
            if version == "band":
                times = profile(stem)
            else:
                times = list(map(int, stem.with_suffix(".tsv").read_text().splitlines()))
            assert len(times) == ticks
            pooled.extend(times)
            cpu.append(result["mean_ms"])
            ai.append(result["computers"]["mean_ms"])
            ships.append(result["ships"])
            runs.append([stem.name, round(cpu[-1], 4), round(ai[-1], 4), round(ships[-1], 4), *stats(times), *hashes])
        summaries.append([arm, version, round(mean(cpu), 4), round(mean(ai), 4), round(mean(ships), 4), *stats(pooled)])

columns = "cpu_ms ai_ms ships_ms wall_ms over_pct p95_ms p99_ms max_ms"
write("runs", "run " + columns + " state_hash save_sha256 samples_sha256", runs)
write("summary", "arm version " + columns, summaries)
write("reuse", "run through_tick queries repeats", reuse)
write("scopes", "run band ticks scope calls inclusive_ns self_ns largest_self_ticks", scopes)
