"""Per case/arm/player metrics from run.sh output. Usage: metrics.py RUNS_DIR > summary.jsonl"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

MERCHANT, WAR = {21, 23}, {25, 27}  # figure::kShips; types 2.. are warships
CART = 37  # figure::kTradeCart, a trade cart on land (counted as "other" by the census)
EPISODE_GAP = 60  # s between "fleet off" lines of one island that still count as one threat


def ships(path):
    c = Counter()
    for line in path.read_text().splitlines():
        n, fig, owner = map(int, re.findall(r"\d+", line))
        c[(owner, "war" if fig in WAR else "merchant" if fig in MERCHANT else "other")] += n
    return c


# A ship's job by its last line naming it (within JOB_S before it sank; else "idle").
JOB_S = 900
JOBS = [(cat, re.compile(rx)) for cat, rx in [
    ("freight", r"supply ship (\d+):"),
    ("troops", r"ship (\d+) (?:has \d+ soldiers aboard and no mission|fetches|has fetched)"),
    ("attack", r"(?:attack on city \S+ of player \d+ with ship (\d+)|ship (\d+) (?:lands|stages|storms|joins the attack|calls"
               r" its attack off|withdraws|waits for the soldiers))"),
    ("defense", r"ship (\d+) (?:defends island|holds at the Kontor|ends its fleet defense)"),
    ("guard", r"ship (\d+) has no job: guards"),
    ("scout", r"scouting island \d+ with ship (\d+)"),
    ("yard", r"ship (\d+): (?:repair at the yard|no material at the yard)"),
]]
PASS_S = 10  # one logistics pass, the fleet defense's period
FLIP_S = 300  # a clear end followed by ships sent to the same island within this counts as a flip


def fleet_stats(p, states, gones, clears, wars):
    """Passes, threat time, flips and war share from the fleet lines. `states`: (player, island, t,
    ships, meet, segment end, owner of the nearest hostile ship or None, log line); the fixed exe logs a state
    only when it changes, so it holds until the next line of that island, its "gone" line or the
    segment's end; the earlier exes log every pass. `wars`: (t, start|end|treaty, a, b, log line); a pass is
    outside a declared war when its pair (or, without an owner, its player) is in none, and "never"
    when that pair had no war or treaty line at all before it (no peace since the game began)."""
    changes_only = bool(gones)
    events = defaultdict(list)
    order = {}  # (player, island, t) -> log line, to order a pass and a war line of the same second
    for pl, isl, t, n, meet, end, owner, seq in states:
        events[(pl, isl)].append((t, n, meet, end, owner))
        order[(pl, isl, t)] = seq
    stops = defaultdict(list)
    for pl, isl, t in gones:
        stops[(pl, isl)].append(t)
    active = set()  # declared wars as pairs, replayed in time order with the passes
    seen = set()  # pairs with any war or treaty line so far
    timeline = sorted([(t, seq, a, b, kind) for t, kind, a, b, seq in wars])
    intervals = defaultdict(list)
    passes = []
    for key, evs in events.items():
        evs.sort()
        for i, (t, n, meet, end, owner) in enumerate(evs):
            if changes_only:
                nxt = [e[0] for e in evs[i + 1:i + 2]] + [g for g in stops[key] if g > t] + [end]
                stop = min(x for x in nxt if x > t) if any(x > t for x in nxt) else t + PASS_S
            else:
                stop = t + PASS_S
            k = max(1, round((stop - t) / PASS_S))
            passes.append((t, key[0], key[1], k, n, meet, owner))
            intervals[key].append((t, stop))
    for t, pl, isl, k, n, meet, owner in sorted(passes, key=lambda x: x[:6]):
        while timeline and timeline[0][:2] <= (t, order.get((pl, isl, t), float("inf"))):
            _, _, a, b, kind = timeline.pop(0)
            seen.add(frozenset((a, b)))
            if kind != "treaty":
                (active.add if kind == "start" else active.discard)(frozenset((a, b)))
        q = p[pl]
        q["fleet_passes"] += k
        q["meet_passes" if meet else "kontor_passes"] += k
        q["no_ship_passes"] += k if n == 0 else 0
        pair = frozenset((pl, owner)) if owner is not None else None
        outside = pair not in active if pair else not any(pl in w for w in active)
        q["passes_outside_declared_war"] += k if outside else 0
        q["passes_never_at_peace"] += k if outside and pair and pair not in seen else 0
    for (pl, isl), iv in intervals.items():
        merged = []
        for a, b in sorted(iv):
            if merged and a - merged[-1][1] <= EPISODE_GAP:
                merged[-1][1] = max(merged[-1][1], b)
            else:
                merged.append([a, b])
        p[pl]["threat_episodes"] += len(merged)
        p[pl]["threat_seconds"] += sum(b - a for a, b in merged)
    for pl, isl, t in sorted(set(clears)):  # one per island and pass, however many ships it freed
        if any(e[0] > t and e[0] <= t + FLIP_S and e[1] > 0 for e in events[(pl, isl)]):
            p[pl]["clear_recommit_flips"] += 1


def arm(d):
    segs = sorted(d.glob("m*.out"), key=lambda p: int(p.stem[1:]))
    p = defaultdict(lambda: defaultdict(float))
    lost = Counter()
    prev = ships(d / "m0.ships")
    first = prev
    ticks = []
    states, gones, clears, wars = [], [], [], []
    seq = 0  # log line number across the segments
    last_job = {}  # (player, ship) -> (t, job) of its last job line, for the sink lines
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
        lines = [m for m in (re.match(r"\[ai (\d+) (\d+)s\] (.*)", x) for x in
                             s.with_suffix(".log").read_text(errors="replace").splitlines()) if m]
        end = max((int(m[2]) for m in lines), default=0) + 1
        for m in lines:
            seq += 1
            pl, t, msg = int(m[1]), int(m[2]), m[3]
            q = p[pl]
            for cat, rx in JOBS:
                if j := rx.match(msg):
                    last_job[(pl, int(next(g for g in j.groups() if g)))] = (t, cat)
                    q["supply_runs"] += cat == "freight"
                    break
            if f := re.match(r"fleet off island (\d+): strength \d+, own \d+, (\d+) ships (meet it|lie at the Kontor)"
                             r"(?: \(nearest of player (\d+)\))?", msg):
                owner = int(f[4]) if f[4] else None
                states.append((pl, int(f[1]), t, int(f[2]), f[3] == "meet it", end, owner, seq))
            elif f := re.match(r"fleet off island (\d+) gone after", msg):
                gones.append((pl, int(f[1]), t))
            elif f := re.match(r"ship \d+ ends its fleet defense of island (\d+): clear", msg):
                q["defend_end_clear"] += 1
                clears.append((pl, int(f[1]), t))
            elif re.match(r"ship \d+ ends its fleet defense of island \d+: damaged", msg):
                q["defend_end_damaged"] += 1
            elif (f := re.match(r"ship (\d+) sinks: figure (\d+)", msg)) and int(f[2]) == CART:
                q["carts_lost"] += 1  # a trade cart on land, destroyed (Fleet::sink takes carts too)
            elif f := re.match(r"ship (\d+) sinks: figure (\d+)", msg):  # exes with the sink line only
                q["sunk_logged"] += 1
                q["war_sunk_logged"] += int(f[2]) in WAR
                jt, job = last_job.get((pl, int(f[1])), (None, "idle"))
                job = job if jt is not None and t - jt <= JOB_S else "idle"
                q[f"sunk_{job}"] += 1
                q[f"war_sunk_{job}"] += int(f[2]) in WAR
            elif msg.startswith("supply waits: "):  # ship safety: no ship outguns the danger
                q["supply_wait_passes"] += 1
            elif re.match(r"ship \d+ waits with \d+ soldiers aboard: a danger", msg):
                q["troop_wait_passes"] += 1
            elif re.match(r"ship \d+ holds at the Kontor of island \d+", msg):
                q["defend_holds"] += 1
            elif msg.startswith("ship ") and " defends island " in msg:
                q["defend_starts"] += 1
            elif f := re.match(r"(declares war on|takes up the open war on|joins its ally \d+ in the war on|attack starts the war on) player (\d+)", msg):
                q["wars"] += 1
                wars.append((t, "start", pl, int(f[2]), seq))
            elif f := re.match(r"ends the war on player (\d+)", msg):
                wars.append((t, "end", pl, int(f[1]), seq))
            elif f := re.match(r"(signs peace with|offers peace to) computer (\d+)", msg):
                wars.append((t, "treaty", pl, int(f[2]), seq))
            elif re.match(r"ship \d+ lands", msg):
                q["landings"] += 1
            elif msg.startswith("report city"):  # the computer's own food_short, per city every 10 min
                q["food_short_samples"] += msg.endswith("short 1")
            elif msg.startswith("track city"):
                for w, stock in re.findall(r" (\d+):\d+/\d+/\d+/\d+/(\d+)/\d+", msg):
                    if w == "22" and stock == "0":
                        q["tools_stockout_samples"] += 1
    fleet_stats(p, states, gones, clears, wars)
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
    # Every-pass lines (earlier exes): 3 passes, one without a ship, outside any war; a clear end at
    # 25 s recommitted at 30 s is a flip. Change-only lines (fixed exe): a state from 0 to the gone
    # line at 50 s is 5 passes, inside a declared war.
    q = defaultdict(lambda: defaultdict(float))
    fleet_stats(q, [(1, 0, 0, 0, False, 99, None, 1), (1, 0, 10, 1, True, 99, None, 2), (1, 0, 30, 1, True, 99, None, 3)],
                [],
                [(1, 0, 25)], [])
    assert (q[1]["fleet_passes"], q[1]["no_ship_passes"], q[1]["clear_recommit_flips"]) == (3, 1, 1)
    assert q[1]["passes_outside_declared_war"] == 3 and q[1]["threat_seconds"] == 40
    q = defaultdict(lambda: defaultdict(float))
    fleet_stats(q, [(1, 0, 0, 0, False, 99, 2, 2)], [(1, 0, 50)], [], [(-5, "start", 2, 1, 1)])
    assert (q[1]["fleet_passes"], q[1]["passes_outside_declared_war"]) == (5, 0)
    q = defaultdict(lambda: defaultdict(float))  # the war ends in the pass's second, on a later line
    fleet_stats(q, [(1, 0, 0, 0, False, 99, 2, 2)], [(1, 0, 50)], [], [(-5, "start", 2, 1, 1), (0, "end", 2, 1, 3)])
    assert q[1]["passes_outside_declared_war"] == 0
    q = defaultdict(lambda: defaultdict(float))  # the threat is player 3's, no line ever about 1 and 3
    fleet_stats(q, [(1, 0, 0, 0, False, 99, 3, 2)], [(1, 0, 50)], [], [(-5, "start", 2, 1, 1)])
    assert (q[1]["passes_outside_declared_war"], q[1]["passes_never_at_peace"]) == (5, 5)
    main(sys.argv[1])
