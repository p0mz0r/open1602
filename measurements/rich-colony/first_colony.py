# First 30-minute sample with a second city, per Industrialist seat: python -I first_colony.py OUT.csv base=RUNS cand=RUNS
import csv, pathlib, re, sys
def rd(p):
    b = p.read_bytes()
    return (b.decode("utf-16") if b[:2] == b"\xff\xfe" else b.decode("utf-8-sig", "replace")).replace("\r", "")
here = pathlib.Path(__file__).parent; res = {}
for name, root in (a.split("=", 1) for a in sys.argv[2:]):
    for r in csv.DictReader(open(here / f"seats-1200-{name}.csv")):
        if r["character"] != "industrialist": continue
        m = first = None
        for l in rd(pathlib.Path(root) / f"s{r['seed']}-m1200-p{r['phase']}-i{r['industrialists']}.out").split("\n"):
            if q := re.match(r"^ +(\d+) +[\d.]+ ", l): m = int(q[1])
            q = re.search(rf"player {r['player']}: (\d+) cities", l)
            if q and m is not None and int(q[1]) >= 2 and first is None: first = m
        res.setdefault((int(r["seed"]), int(r["phase"])), {})[name] = first or ""
with open(sys.argv[1], "w", newline="") as f:
    w = csv.writer(f); w.writerow(["seed", "phase", "base", "cand"])
    for k, v in sorted(res.items()): w.writerow([*k, v["base"], v["cand"]])
