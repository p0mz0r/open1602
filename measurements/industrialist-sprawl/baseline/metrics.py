"""Giant-island baseline: one summary line per run from the bench log, the end save's city metrics
(`o1602-tool state END.o1602 --city-metrics > NAME.cities.txt`) and, for traced runs, the AI trace.

usage: python metrics.py RUN_DIR [UNTIL_GAME_SECOND] > summary.jsonl
RUN_DIR holds start-metrics.txt (city metrics of the start save) and per run NAME.log, NAME.cities.txt
and optionally NAME.trace. "Giant" cities are those on islands 0-8, the save's nine 1000x1000 islands
(`o1602-tool islands giants.o1602` lists them first); each holds one player's home, player 12 has none.
"Content" is the per-class content value bench prints: a supplied-resident proxy, not fulfilment.
"""
import json
import re
import sys
from pathlib import Path

PLAYER = re.compile(r"player (\d+): (\d+) cities, (\d+) inhabitants, (-?\d+) gold")
MONEY = re.compile(r"taxes (\d+)/min, running costs (\d+)/min, sales (\d+)/min, purchases (\d+)/min; classes (.*)")
CLASS = re.compile(r"(\d+):(\d+) \(content (\d+), tax (\d+)\)")
MINUTE = re.compile(r"^\s+(\d+) +[\d.]+ +\d+ +\d+ +\d+ +(\d+) +(\d+)")
CITY = re.compile(r"^city of player (\d+), island (\d+) #(\d+): (\d+) houses, (\d+) inhabitants; (\d+) houses on a road; (\d+) without market")
BUILT = re.compile(r"^  (?:use|reach) \d+ ([a-z_0-9]+)[^:]*: (\d+) built")
# Trace lines "[ai PLAYER SECONDSs] ...". A count is of distinct keys (the groups), so that a district
# batch logged on every visit counts once per city and batch.
TRACE = {
    "mine_sites": r"\[ai (\d+) \d+s\] mine (\d+ at \d+,\d+) with",  # sprawl develop_mine: site and road
    "mine_markets": r"\[ai (\d+) \d+s\] mine \d+: (market at \d+,\d+)",
    "frontier_markets": r"\[ai (\d+) \d+s\] (frontier: city \S+ expands towards \S+)",
    "district_batches": r"\[ai (\d+) \d+s\] city (\S+): district batch (\d+)",
    "mines_built_base": r"\[ai (\d+) \d+s\] mine at (\d+,\d+): built",  # the base mine path
}


MINE_KEYS = ("mine_sites", "mine_markets")


def on_giant(line):
    """A mine line carries no island, only island-local coordinates "at X,Y". Every island but the
    nine giants is 100x90 (`o1602-tool islands giants.o1602`), so X >= 100 or Y >= 90 is a giant;
    a site in a giant's top-left 100x90 corner counts as off it."""
    x, y = map(int, re.search(r" at (\d+),(\d+)", line).groups())
    return x >= 100 or y >= 90


def trace_counts(path, until=None):
    """Distinct keys per pattern, from lines up to game second `until`; for the mine patterns
    also per player and on the giant islands."""
    keys = {k: set() for k in TRACE}
    giant = {k: set() for k in MINE_KEYS}
    for line in path.read_text(errors="replace").splitlines():
        if until is not None and (t := re.match(r"\[ai \d+ (\d+)s\]", line)) and int(t[1]) > until:
            break
        for k, v in TRACE.items():
            if m := re.match(v, line):
                keys[k].add(m.groups())
                if k in MINE_KEYS and on_giant(line):
                    giant[k].add(m.groups())
    out = {k: len(v) for k, v in keys.items()}
    for k in MINE_KEYS:
        per = {}
        for g in keys[k]:
            per[g[0]] = per.get(g[0], 0) + 1
        out[k + "_by_player"] = per
        out[k + "_giant"] = len(giant[k])
    return out


def bench(path):
    players, minutes, tick, step = {}, [], {}, {}
    current = None
    in_final = False
    lines = path.read_text(errors="replace").splitlines()
    for line in lines:
        if m := MINUTE.match(line):
            minutes.append({"minute": int(m[1]), "houses": int(m[2]), "inhabitants": int(m[3])})
            in_final, players = True, {}
        elif in_final and (m := PLAYER.search(line)):
            current = int(m[1])
            players[current] = {"cities": int(m[2]), "inhabitants": int(m[3]), "gold": int(m[4])}
        elif in_final and current is not None and (m := MONEY.search(line)):
            players[current].update(taxes=int(m[1]), running_costs=int(m[2]), sales=int(m[3]), purchases=int(m[4]),
                                    classes={c[1]: {"n": int(c[2]), "content": int(c[3])} for c in CLASS.finditer(m[5])})
        elif m := re.match(r"all ticks: mean ([\d.]+) us, max (\d+) us", line):
            tick.update(mean_ms=float(m[1]) / 1000, max_ms=int(m[2]) / 1000)
        elif m := re.match(r"(\w[\w ]*?) +([\d.]+)% +([\d.]+) +(\d+)$", line):
            step[m[1]] = {"share": float(m[2]), "mean_ms": float(m[3]) / 1000, "max_ms": int(m[4]) / 1000}
        elif m := re.match(r"state hash (\w+)", line):
            tick["state_hash"] = m[1]
        elif m := re.match(r"peak memory (\d+) MB", line):
            tick["peak_mb"] = int(m[1])
    tick["computers"] = step.get("computers")
    return players, minutes, tick


def cities(path):
    out, city = [], None
    for line in path.read_text(errors="replace").splitlines():
        if m := CITY.match(line):
            city = {"player": int(m[1]), "island": int(m[2]), "city": int(m[3]), "houses": int(m[4]),
                    "inhabitants": int(m[5]), "on_road": int(m[6]), "no_market": int(m[7]), "built": {}}
            out.append(city)
        elif city and (m := BUILT.match(line)):
            city["built"][m[1]] = int(m[2])
        elif not line.startswith("  "):
            city = None
    for c in out:
        b = c.pop("built")
        c["markets"] = b.get("marketplace", 0)
        c["mines"] = sum(n for k, n in b.items() if k.endswith("_mine"))
    return out


GIANTS = range(9)


def main(run_dir, until=None):
    run_dir = Path(run_dir)
    start = [c for c in cities(run_dir / "start-metrics.txt") if c["island"] in GIANTS]
    print(json.dumps({"run": "start", "giant_cities": start}, ensure_ascii=False))
    for log in sorted(run_dir.glob("*.log")):
        name = log.stem
        players, minutes, tick = bench(log)
        row = {"run": name, "arm": name.split("-")[0], "phase": name.split("-")[1], "tick": tick,
               "total": minutes[-1] if minutes else None, "players": players}
        city_file = run_dir / f"{name}.cities.txt"
        if city_file.exists():
            row["giant_cities"] = [c for c in cities(city_file) if c["island"] in GIANTS]
        trace = run_dir / f"{name}.trace"
        if trace.exists():
            row["trace"] = trace_counts(trace, until)
        print(json.dumps(row, ensure_ascii=False))


def demo():
    line = "         player 9: 5 cities, 4387 inhabitants, -225182 gold, 75 units, 4 castles"
    assert PLAYER.search(line).groups() == ("9", "5", "4387", "-225182")
    c = CITY.match("city of player 0, island 1 #0: 169 houses, 6663 inhabitants; 161 houses on a road; 0 without market, x")
    assert c[5] == "6663" and c[7] == "0"
    assert BUILT.match("  use 22403 deep_ore_mine: 8 built, 93% mean")[1] == "deep_ore_mine"
    d = re.match(TRACE["district_batches"], "[ai 9 31508s] city 486/0: district batch 12 food 420/537 pioneers 9: food")
    assert d.groups() == ("9", "486/0", "12")
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp) / "t.trace"
        t.write_text("[ai 2 1s] mine 7: market at 101,2 towards 3,4\n[ai 4 2s] mine 7 at 5,5 with 2 road tiles\n"
                     "[ai 2 2s] mine 7: market at 101,2 towards 3,4\n[ai 2 2s] mine 7: market at 1,2 towards 3,95\n")
        n = trace_counts(t)
        assert n["mine_markets"] == 2 and n["mine_markets_giant"] == 1 and n["mine_markets_by_player"] == {"2": 2}
        assert n["mine_sites"] == 1 and n["mine_sites_giant"] == 0


if __name__ == "__main__":
    demo()
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
