"""Run from the worktree root with the directory holding the serial bench outputs."""
import csv
import hashlib
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "baseline"))
from metrics import bench

root = Path(sys.argv[1])
ticks = 144000


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def write(name, columns, rows):
    with (here / (name + ".tsv")).open("w", newline="") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow(columns.split())
        out.writerows(rows)


def run(name):
    path = root / (name + ".log")
    _, minutes, result = bench(path)
    assert [m["minute"] for m in minutes] == list(range(5, 121, 5))
    over = re.search(r"ticks over 6.25 ms .*?: (\d+)", path.read_text())[1]
    result_hash = digest(root / (name + ".o1602"))
    rows.append([name, minutes[-1]["inhabitants"], minutes[-1]["houses"], round(result["mean_ms"], 4),
                 result["max_ms"], over, round(result["computers"]["mean_ms"], 4), result["peak_mb"],
                 result["state_hash"], result_hash])
    return result_hash, result["state_hash"], minutes


def profile(name):
    times, totals, slow_self = [], {}, {}
    multi = reviews = 0
    city = None
    with (root / (name + "-timed.tsv")).open() as f:
        for line in f:
            kind, *vals = line.split()
            if kind == "T":
                tick, wall, cpu, mask, ai, colony, project, survey, strategy = vals
                assert int(tick) == len(times) + 1
                times.append(int(wall))
                bits = int(mask).bit_count()
                multi += bits > 1
                reviews += bits
                if int(wall) > 100000000 or float(cpu) > 100000:
                    slow.append([name, *vals])
                    slow_self[int(tick)] = 0
            elif kind in ("S", "A"):
                scope, calls, incl, own, peak = vals
                assert 0 <= int(own) <= int(incl)
                if kind == "A":
                    totals[scope] = list(map(int, vals[1:]))
                    averages.append([name, *vals])
                else:
                    slow_self[int(tick)] += int(own)
                    breakdown.append([name, tick, *vals])
            elif kind == "C":
                city = list(map(int, vals))
            else:
                raise ValueError(line)
    assert len(times) == ticks and totals["Simulation::tick_timed"][:2] == [ticks, sum(times)]
    assert sum(v[2] for v in totals.values()) == sum(times)
    assert all(v == times[k-1] for k, v in slow_self.items())
    assert reviews == totals["Engine::plan_strategy"][0] and city
    times.sort()
    percentiles.append([name, sum(t > 6250000 for t in times),
                        *[times[ticks * p // 1000 - 1] for p in (500, 950, 990, 999, 1000)],
                        reviews, multi, *city])


rows, averages, slow, breakdown, percentiles, detail, checks = [], [], [], [], [], [], []
for phase in (0, 300, 900):
    for arm in ("settler", "industrialist"):
        name = f"{arm}-{phase}"
        plain = run(name + "-plain")
        timed = run(name + "-timed")
        assert plain == timed
        profile(name)

for arm in ("giants", "industrialist"):
    sha = digest(root / (arm + "-plain.o1602"))
    assert sha == digest(root / (arm + "-detail.o1602"))
    with (root / (arm + "-detail.diag")).open() as f:
        for line in f:
            vals = line.split()
            if vals[0] == "supply":
                checks.append([arm, *vals[1:], sha])
            else:
                assert len(vals) == 43
                detail.append([arm, *vals])
assert len(checks) == 2

write("runs", "run inhabitants houses cpu_mean_ms cpu_max_ms cpu_over_budget ai_wall_mean_ms peak_mb state_hash save_sha256", rows)
fields = "scope calls inclusive_ns self_ns max_call_ns"
write("scopes", "run " + fields, averages)
write("slow", "run tick wall_ns cpu_us strategy_mask ai_ns colony_ns projection_ns survey_ns strategy_ns", slow)
write("slow-scopes", "run tick " + fields, breakdown)
write("distribution", "run wall_over_budget p50_ns p95_ns p99_ns p999_ns max_ns reviews simultaneous_ticks city_calls samples sampled_ns empty_ns", percentiles)
keys = "wide_sea_joined open_sea_ahead market_tower way_out army_target war_party_lacking intruder_strength staging_city hostile_fleet island_threat best_armed_ship guard_post unused12 queue_unit execute army_budget flood plan_build producers unused19"
write("detail", "save tick task total_ns " + " ".join(f"{key}_calls {key}_ns" for key in keys.split()), detail)
write("short", "save supply_calls repeated_calls save_sha256", checks)
