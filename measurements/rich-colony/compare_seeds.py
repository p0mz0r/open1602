# Base against candidate, paired by seed, phase and arm: python -I compare_seeds.py base.csv cand.csv
import csv, statistics as st, sys
B, C = (list(csv.DictReader(open(p))) for p in sys.argv[1:3])
sys.stdout.reconfigure(encoding="utf-8")
KEYS = ("residents", "gold", "collapse", "debt", "cities")
val = lambda r, k: int(int(r["gold"]) < 0) if k == "debt" else int(r[k])
games = sorted({(r["seed"], int(r["phase"]), r["industrialists"]) for r in C})
assert games == sorted({(r["seed"], int(r["phase"]), r["industrialists"]) for r in B}), "different games"
def row(name, sel, test):
    out = []
    for k in KEYS:
        tot = lambda X, g: sum(val(r, k) for r in X if (r["seed"], int(r["phase"]), r["industrialists"]) == g and test(r))
        b, c = [tot(B, g) for g in sel], [tot(C, g) for g in sel]
        d = [y - x for x, y in zip(b, c)]
        se = st.stdev(d) / len(d) ** .5
        out.append(f"{st.mean(b):.2f} → {st.mean(c):.2f} ({st.mean(d):+.2f} ± {se:.2f})" if k in ("collapse", "debt", "cities")
                   else f"{st.mean(b):.0f} → {st.mean(c):.0f} ({st.mean(d):+.0f} ± {se:.0f})")
    print(f"| {name} | {len(sel)} | " + " | ".join(out) + " |")
def head(what): print(f"\n| {what} | Games | Residents | Gold | Collapses | In debt | Cities |\n|---|---|---|---|---|---|---|")
print("Per game, base → candidate (paired difference ± standard error)")
seeds = sorted({g[0] for g in games})
head("Arm, seed")
for a in "10":
    for s in [[x] for x in seeds] + ([seeds] if len(seeds) > 1 else []):
        row(f"{'on' if a == '1' else 'off'}, {'+'.join(s)}", [g for g in games if g[2] == a and g[0] in s], lambda r: True)
row("both, pooled", games, lambda r: True)
head("Arm, character, seed")
for a in "10":
    for ch in sorted({r["character"] for r in B + C if r["industrialists"] == a}):
        for s in [[x] for x in seeds] + ([seeds] if len(seeds) > 1 else []):
            row(f"{'on' if a == '1' else 'off'}, {ch}, {'+'.join(s)}", [g for g in games if g[2] == a and g[0] in s], lambda r: r["character"] == ch)
