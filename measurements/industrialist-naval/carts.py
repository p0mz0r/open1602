"""Trade-cart metrics per case/arm from run.sh output. Usage: carts.py RUNS_DIR > carts.jsonl

carts_lost: figure 37 sink lines. cart_runs: "trade cart N fetches" lines; runs_lost: those whose cart
sank before its next run; runs_done = cart_runs - runs_lost (the cart came home with the load, or is
still on its way at the end). waits: "trade cart waits" lines (passes held by the fix).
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
    fetch, sink = defaultdict(list), defaultdict(list)
    wares, waits, track = defaultdict(set), 0, []
    for log in sorted(d.glob("m*.log")):
        for line in log.read_text(errors="replace").splitlines():
            if not (m := LINE.match(line)):
                continue
            pl, t, msg = int(m[1]), int(m[2]), m[3]
            if f := re.match(r"trade cart (\d+) fetches ware (\d+) from city (\d+)/", msg):
                fetch[int(f[1])].append(t)
                wares[(pl, int(f[3]))].add(f[2])
            elif f := re.match(r"ship (\d+) sinks: figure 37,", msg):
                sink[int(f[1])].append(t)
            elif msg.startswith("trade cart waits"):
                waits += 1
            elif f := re.match(r"track city (\d+)/\d+ .*? goods (.*)", msg):
                track.append((pl, int(f[1]), re.findall(r"(\d+):\d+/\d+/\d+/\d+/(\d+)/\d+", f[2])))
    runs = sum(len(v) for v in fetch.values())
    lost = 0
    for cid, ts in fetch.items():
        ts = sorted(ts) + [float("inf")]
        lost += sum(any(a <= s < b for s in sink[cid]) for a, b in zip(ts, ts[1:]))
    return {"carts_lost": sum(len(v) for v in sink.values()), "cart_runs": runs, "runs_lost": lost,
            "runs_done": runs - lost, "waits": waits}, wares, track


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
