"""Trade-cart metrics per case/arm from run.sh output. Usage: carts.py RUNS_DIR > carts.jsonl

carts_lost: figure 37 sink lines. cart_runs: "trade cart N fetches" lines; a run ends at the cart's next
run; runs_lost: those in which the cart sank, runs_turned: those in which it turned home ("turns
home"); runs_done = cart_runs - runs_lost - runs_turned (home with the load, or on the way at the end).
goods_t: the tons ordered by the runs done (the fetch line's "N t"; absent in exes before it: null).
restarts: turns home after which the same cart ran again. wait_passes: logistics passes in which a city's
cart waited for enemies: the per-pass "trade cart waits" lines (714cf31c), or the passes of the
"waits: ... clear again after N passes" episodes (later), an episode open at the end counted to the
last log line. wait_episodes: how often a wait began.
stockouts: track samples with 0 t of a ware the city's carts fetched (in either arm) at a city of an
island the player ran carts on. Gold and inhabitants: all computers at the end (metrics.arm)."""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from metrics import arm  # noqa: E402

LINE = re.compile(r"\[ai (\d+) (\d+)s\] (.*)")


def scan(d):
    fetch, sink, turn = defaultdict(list), defaultdict(list), defaultdict(list)
    wares, track = defaultdict(set), []
    old_waits, episodes, open_wait, last_t = 0, [], {}, 0
    for log in sorted(d.glob("m*.log"), key=lambda p: int(p.stem[1:])):
        for line in log.read_text(errors="replace").splitlines():
            if not (m := LINE.match(line)):
                continue
            pl, t, msg = int(m[1]), int(m[2]), m[3]
            last_t = max(last_t, t)
            if f := re.match(r"trade cart (\d+) fetches ware (\d+) from city (\d+)/\d+, gift \d+(?:, (\d+) t)?", msg):
                fetch[int(f[1])].append((t, int(f[4]) if f[4] else None))
                wares[(pl, int(f[3]))].add(f[2])
            elif f := re.match(r"ship (\d+) sinks: figure 37,", msg):
                sink[int(f[1])].append(t)
            elif f := re.match(r"trade cart (\d+) turns home", msg):
                turn[int(f[1])].append(t)
            elif msg.startswith("trade cart waits"):
                old_waits += 1
            elif f := re.match(r"trade cart of city (\S+) waits", msg):
                open_wait[(pl, f[1])] = t
            elif f := re.match(r"trade cart of city (\S+): a road is clear again after (\d+) passes", msg):
                open_wait.pop((pl, f[1]), None)
                episodes.append(int(f[2]))
            elif f := re.match(r"track city (\d+)/\d+ .*? goods (.*)", msg):
                track.append((pl, int(f[1]), re.findall(r"(\d+):\d+/\d+/\d+/\d+/(\d+)/\d+", f[2])))
    runs = lost = turned = restarts = 0
    goods = 0
    known = True
    for cid, rs in fetch.items():
        rs = sorted(rs)
        ends = [r[0] for r in rs[1:]] + [float("inf")]
        restarts += sum(any(r[0] > x for r in rs) for x in turn[cid])
        for (a, amount), b in zip(rs, ends):
            runs += 1
            if any(a <= s < b for s in sink[cid]):
                lost += 1
            elif any(a <= x < b for x in turn[cid]):
                turned += 1
            elif amount is None:
                known = False
            else:
                goods += amount
    wait_passes = old_waits + sum(episodes) + sum((last_t - t) // 10 for t in open_wait.values())
    return {"carts_lost": sum(len(v) for v in sink.values()), "cart_runs": runs, "runs_lost": lost,
            "runs_turned": turned, "runs_done": runs - lost - turned, "goods_t": goods if known else None,
            "turn_backs": sum(len(v) for v in turn.values()), "restarts": restarts,
            "wait_passes": wait_passes, "wait_episodes": len(episodes) + len(open_wait)}, wares, track


def main(runs):
    for case in sorted(Path(runs).iterdir()):
        arms = {a.name: scan(a) for a in sorted(case.iterdir()) if a.is_dir()}
        wanted = defaultdict(set)
        for _, w, _ in arms.values():
            for k, v in w.items():
                wanted[k] |= v
        for name, (row, _, track) in arms.items():
            row["stockouts"] = sum(stock == "0" and w in wanted[(pl, isl)] for pl, isl, goods in track
                                   for w, stock in goods if (pl, isl) in wanted)
            players, tick, _ = arm(case / name)
            row["gold"] = sum(q["gold"] for q in players.values())
            row["inhabitants"] = sum(q["inhabitants"] for q in players.values())
            row["tick_mean_us"] = round(tick, 1)
            print(json.dumps({"case": case.name, "arm": name, **row}))


if __name__ == "__main__":
    main(sys.argv[1])
