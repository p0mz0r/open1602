# Per arm and per character, base against candidate: python -I compare.py base.csv cand.csv
import csv, statistics as st, sys
load = lambda p: list(csv.DictReader(open(p)))
B, C = load(sys.argv[1]), load(sys.argv[2])
def line(name, rs, games):
    res = [int(r["residents"]) for r in rs]; gold = [int(r["gold"]) for r in rs]
    return (f"| {name} | {len(rs)} | {sum(res)/games:.0f} | {sum(gold)/games:.0f} | {sum(int(r['collapse']) for r in rs)} | "
            f"{sum(g < 0 for g in gold)} | {sum(g < -50000 for g in gold)} | {min(gold)} |")
head = "| {} | Seats | Mean residents | Mean gold | Collapses | In debt at the end | Below -50,000 | Lowest gold |\n|---|---|---|---|---|---|---|---|"
print("Per game (total of five seats)\n\n" + head.format("Arm, build"))
for a in "01":
    for n, X in (("base", B), ("candidate", C)):
        rs = [r for r in X if r["industrialists"] == a]
        print(line(f"{'on' if a == '1' else 'off'}, {n}", rs, len({r['phase'] for r in rs})))
for a in "01":
    print(f"\nArm {a}: paired by phase, candidate - base")
    for k in ("residents", "gold", "collapse"):
        tot = lambda X, p: sum(int(r[k]) for r in X if r["industrialists"] == a and r["phase"] == p)
        d = [tot(C, p) - tot(B, p) for p in sorted({r["phase"] for r in B}, key=int)]
        print(f"  {k}: mean {st.mean(d):+.1f}, se {st.stdev(d)/len(d)**.5:.1f}, {d}")
    print("\nPer seat\n\n" + head.format("Character, build"))
    for ch in sorted({r["character"] for r in B + C if r["industrialists"] == a}):
        for n, X in (("base", B), ("candidate", C)):
            rs = [r for r in X if r["industrialists"] == a and r["character"] == ch]
            if rs: print(line(f"{ch}, {n}", rs, len(rs)))
