"""Per case/arm/player metrics from run.sh output. Usage: metrics.py RUNS_DIR > summary.jsonl"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

MERCHANT, WAR = {21, 23}, {25, 27}  # figure::kShips; types 2.. are warships
EPISODE_GAP = 60  # s between "fleet off" lines of one island that still count as one threat


def ships(path):
    c = Counter()
    for line in path.read_text().splitlines():
        n, fig, owner = map(int, re.findall(r"\d+", line))
        c[(owner, "war" if fig in WAR else "merchant" if fig in MERCHANT else "other")] += n
    return c


def episodes(times):
    """[(start, end)] of contiguous fleet-off lines (one logistics pass apart)."""
    out = []
    for t in sorted(times):
        if out and t - out[-1][1] <= EPISODE_GAP:
            out[-1][1] = t
        else:
            out.append([t, t])
    return out


def arm(d):
    segs = sorted(d.glob("m*.out"), key=lambda p: int(p.stem[1:]))
    p = defaultdict(lambda: defaultdict(float))
    lost = Counter()
    prev = ships(d / "m0.ships")
    first = prev
    ticks = []
    fleet = defaultdict(list)
    for s in segs:
        now = ships(s.with_suffix(".ships"))
        for k in set(prev) | set(now):
            lost[k] += max(0, prev[k] - now[k])
        prev = now
        out = s.read_text()
        ticks.append(float(re.search(r"all ticks: mean ([\d.]+) us", out).group(1)))
        cur = None
        for line in out.splitlines():
            if m := re.match(r"\s+player (\d+): (\d+) cities, (\d+) inhabitants, (-?\d+) gold", line):
                cur = int(m[1])
                p[cur]["cities"], p[cur]["inhabitants"], p[cur]["gold"] = int(m[2]), int(m[3]), int(m[4])
            elif cur is not None and (m := re.match(r"\s+taxes (-?\d+)/min, running costs (-?\d+)/min", line)):
                p[cur]["operating"] = int(m[1]) - int(m[2])
                p[cur]["operating_sum"] += int(m[1]) - int(m[2])
        for line in s.with_suffix(".log").read_text(errors="replace").splitlines():
            m = re.match(r"\[ai (\d+) (\d+)s\] (.*)", line)
            if not m:
                continue
            pl, t, msg = int(m[1]), int(m[2]), m[3]
            q = p[pl]
            if f := re.match(r"fleet off island (\d+): .* (meet it|lie at the Kontor)", msg):
                q["fleet_passes"] += 1
                q["meet_passes" if f[2] == "meet it" else "kontor_passes"] += 1
                fleet[(pl, int(f[1]))].append(t)
            elif re.match(r"ship \d+ ends its fleet defense of island \d+: clear", msg):
                q["defend_end_clear"] += 1
            elif re.match(r"ship \d+ ends its fleet defense of island \d+: damaged", msg):
                q["defend_end_damaged"] += 1
            elif msg.startswith("declares war") or msg.startswith("joins its ally"):
                q["wars"] += 1
            elif re.match(r"ship \d+ lands", msg):
                q["landings"] += 1
            elif msg.startswith("report city"):  # the computer's own food_short, per city every 10 min
                q["food_short_samples"] += msg.endswith("short 1")
            elif msg.startswith("track city"):
                for w, stock in re.findall(r" (\d+):\d+/\d+/\d+/\d+/(\d+)/\d+", msg):
                    if w == "22" and stock == "0":
                        q["tools_stockout_samples"] += 1
    for (pl, isl), ts in fleet.items():
        for a, b in episodes(ts):
            p[pl]["threat_episodes"] += 1
            p[pl]["threat_seconds"] += b - a + 10
    for (pl, kind), n in lost.items():
        p[pl][f"{kind}_ships_lost"] += n
    for (pl, kind), n in prev.items():
        p[pl][f"{kind}_ships_end"] += n
    for (pl, kind), n in first.items():
        p[pl][f"{kind}_ships_start"] += n
    return p, sum(ticks) / len(ticks), len(segs)


def timing(d):
    for f in sorted(Path(d).glob("*.out")):
        out = f.read_text()
        case, a = f.stem.split("-", 1)
        tick = float(re.search(r"all ticks: mean ([\d.]+) us", out).group(1))
        comp = float(re.search(r"computers\s+[\d.]+%\s+([\d.]+)", out).group(1))
        print(json.dumps({"timing": case, "arm": a, "wall_tick_mean_us": tick, "computers_step_mean_us": comp}))


def main(runs):
    if (Path(runs).parent / "timing").is_dir():
        timing(Path(runs).parent / "timing")
    for case in sorted(Path(runs).iterdir()):
        for a in sorted(case.iterdir()):
            players, tick, n = arm(a)
            print(json.dumps({"case": case.name, "arm": a.name, "segments": n, "tick_mean_us": round(tick, 1)}))
            for pl in sorted(players):  # 4 = free trader, 5 = pirates: ships only
                row = {k: (int(v) if float(v).is_integer() else v) for k, v in sorted(players[pl].items())}
                print(json.dumps({"case": case.name, "arm": a.name, "player": pl, **row}))


if __name__ == "__main__":
    assert episodes([0, 10, 20, 200, 210]) == [[0, 20], [200, 210]]
    main(sys.argv[1])
