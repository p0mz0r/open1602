# Each variant minus the merged build, Industrialist games paired by seed and phase, then the mean per seed:
# python -I ablation.py BASE.csv NAME=SEATS.csv ...
import csv, statistics as st, sys
sys.stdout.reconfigure(encoding="utf-8")
load = lambda p: [r for r in csv.DictReader(open(p)) if r["industrialists"] == "1"]
base = load(sys.argv[1])
def total(rows, key, only):
    d = {}
    for r in rows:
        if only and r["character"] != "industrialist": continue
        g = (r["seed"], r["phase"])
        d[g] = d.get(g, 0) + (int(int(r["gold"]) < 0) if key == "debt" else int(r[key]))
    return d
for only in (False, True):
    print("\nIndustrialist" if only else "All seats")
    for name, path in (a.split("=", 1) for a in sys.argv[2:]):
        rows, out = load(path), []
        for key in ("residents", "collapse", "debt"):
            b, c = total(base, key, only), total(rows, key, only)
            assert b.keys() == c.keys(), "different games"
            v = [c[g] - b[g] for g in b]
            seeds = " ".join(f"{st.mean(c[g] - b[g] for g in b if g[0] == s):+.2f}" for s in sorted({g[0] for g in b}))
            out.append(f"{key} {st.mean(v):+.2f} ± {st.stdev(v) / len(v) ** .5:.2f} [{seeds}]")
        print(f"{name}: " + " | ".join(out))
