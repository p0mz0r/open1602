# Markdown tables per arm from the summary CSV: python -I tables.py seats.csv
import sys, csv, collections
rows = list(csv.DictReader(open(sys.argv[1])))
runs = collections.OrderedDict()
for r in rows: runs.setdefault((r["industrialists"], int(r["phase"])), []).append(r)
seats = sorted({int(r["player"]) for r in rows})
for arm in ("0", "1"):
    print(f"\n### Industrialists {'on' if arm == '1' else 'off'} (`--industrialists {arm}`)\n")
    print("| Phase | " + " | ".join(f"Seat {s}" for s in seats) + " | Total | Wall s | End save SHA-256 |")
    print("|---|" + "---|" * (len(seats) + 3))
    for (a, ph), rs in sorted(runs.items(), key=lambda kv: kv[0][1]):
        if a != arm: continue
        by = {int(r["player"]): r for r in rs}
        def cell(s):
            r = by[s]; c = f"{r['character']}: {r['residents']} / {r['gold']} / {r['cities']}" + (" (collapse, peak " + r["peak"] + ")" if r["collapse"] == "1" else "")
            return f"**{c}**" if r["character"] == "industrialist" else c
        tot = [sum(int(r[k]) for r in rs) for k in ("residents", "gold", "cities")]
        print(f"| {ph} | " + " | ".join(cell(s) for s in seats) +
              f" | {tot[0]} / {tot[1]} / {tot[2]} | {rs[0]['wall_s']} | `{rs[0]['sha256'][:16]}` |")
