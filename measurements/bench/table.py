# Means per seat by arm and character of one build: python -I table.py SEATS.csv
import csv, statistics as st, sys
sys.stdout.reconfigure(encoding="utf-8")
R = list(csv.DictReader(open(sys.argv[1])))
print("| Arm | Character | Seats | Residents (± SE) | Gold | Cities | Collapsed | In debt |\n|---|---|---|---|---|---|---|---|")
for a in sorted({r["industrialists"] for r in R}, reverse=True):
    for c in sorted({r["character"] for r in R if r["industrialists"] == a}) + [None]:
        x = [r for r in R if r["industrialists"] == a and c in (None, r["character"])]
        v = [int(r["residents"]) for r in x]; n = len(x)
        print(f"| {'on' if a == '1' else 'off'} | {c or 'all'} | {n} | {st.mean(v):.0f} ± {st.stdev(v) / n ** .5:.0f} | {st.mean(int(r['gold']) for r in x):.0f} | "
              f"{st.mean(int(r['cities']) for r in x):.2f} | {sum(int(r['collapse']) for r in x)} ({sum(int(r['collapse']) for r in x) / n:.0%}) | {sum(int(r['gold']) < 0 for r in x)} |")
