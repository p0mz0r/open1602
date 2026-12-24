# Seeds apart and pooled, paired by (seed, phase): python -I pooled.py base.csv cand.csv base_runs cand_runs
# "Lost all": a seat whose .out shows no inhabitants at a 30-minute sample after its first 100.
import csv, pathlib, re, statistics as st, sys
B, C = (list(csv.DictReader(open(p))) for p in sys.argv[1:3])
def read(p):
    b = p.read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8-sig", "replace")
def razed(rows, runs):
    for r in rows:
        r["razed"] = 0
        peak = 0
        out = read(pathlib.Path(runs) / f"s{r['seed']}-m1200-p{r['phase']}-i{r['industrialists']}.out")
        for m in re.finditer(rf"player {r['player']}: (\d+) cities, (\d+) inhabitants", out):
            n = int(m[2]); peak = max(peak, n)
            if peak >= 100 and n == 0: r["razed"] = 1
razed(B, sys.argv[3]); razed(C, sys.argv[4])
K = ("residents", "gold", "collapse", "razed")
def stats(rs, games):
    g = [int(r["gold"]) for r in rs]
    return f"{len(rs)} | {sum(int(r['residents']) for r in rs)/games:.0f} | {sum(g)/games:.0f} | {sum(int(r['collapse']) for r in rs)} | {sum(r['razed'] for r in rs)} | {sum(x<0 for x in g)} | {sum(x<-50000 for x in g)} | {min(g)} |"
H = " | Seats | Mean residents | Mean gold | Collapses | Lost all | In debt | Below -50,000 | Lowest gold |\n|" + "---|" * 9
for seeds in (("17",), ("18",), ("17", "18")):
    print(f"\n### Seed {' and '.join(seeds)}\n\n| Arm, build" + H)
    for a in ("0", "1"):
        for n, X in (("base", B), ("candidate", C)):
            rs = [r for r in X if r["industrialists"] == a and r["seed"] in seeds]
            print(f"| {'on' if a=='1' else 'off'}, {n} | " + stats(rs, len({(r['seed'], r['phase']) for r in rs})))
    print("\n| Arm | " + " | ".join(K) + " |\n|" + "---|" * 5)
    for arms in ("0", "1", "01"):
        cells = []
        for k in K:
            tot = lambda X, g: sum(int(r[k]) for r in X if (r["seed"], r["phase"], r["industrialists"]) == g)
            d = [tot(C, g) - tot(B, g) for g in sorted({(r["seed"], r["phase"], r["industrialists"]) for r in B if r["industrialists"] in arms and r["seed"] in seeds})]
            cells.append(f"{st.mean(d):+,.2f} ± {st.stdev(d)/len(d)**.5:,.2f}")
        print(f"| {({'0':'off','1':'on','01':'both'})[arms]} | " + " | ".join(cells) + " |")
for a in ("0", "1"):
    print(f"\n### By character, {'on' if a=='1' else 'off'} arm, both seeds (per seat)\n\n| Character, build" + H)
    for ch in sorted({r["character"] for r in B + C if r["industrialists"] == a}):
        for n, X in (("base", B), ("candidate", C)):
            rs = [r for r in X if r["industrialists"] == a and r["character"] == ch]
            if rs: print(f"| {ch}, {n} | " + stats(rs, len(rs)))
