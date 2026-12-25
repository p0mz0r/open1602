# python -I collect.py OUT.csv : every seat at minute 1,200, columns as in industrialist-final/giants.csv
import csv, pathlib, re, sys
R = pathlib.Path(r"C:\tmp\giant-capital\runs"); old = pathlib.Path(__file__).parents[1] / "industrialist-final/giants.csv"
names = {(r["run"], r["player"]): r["character"] for r in csv.DictReader(open(old))}
seat = r"player (\d+): (\d+) cities, (\d+) inhabitants, (-?\d+) gold"
w = csv.writer(open(sys.argv[1], "w", newline=""))
w.writerow("run,player,character,cities,residents,gold,peak,collapse,end_minute,exit,wall_s,sha256".split(","))
for arm in ("industrialist", "settler"):
    outs = [f.read_text(errors="replace") for f in sorted(R.glob(arm + "-*.out"))]
    metas = [dict(x.split("=") for x in f.read_text().split()) for f in sorted(R.glob(arm + "-*.meta"))]
    assert len(outs) == len(metas) == 20 and all(m["exit"] == "0" for m in metas)
    peak = {}
    for o in outs:
        for p, _, n, _ in re.findall(seat, o): peak[p] = max(peak.get(p, 0), int(n))
    last = {m[0]: m for m in re.findall(seat, outs[-1])}
    for p, c, n, g in last.values():
        w.writerow([arm, p, names[arm, p], c, n, g, peak[p], int(int(n) < 0.7 * peak[p]), 1200, 0,
                    sum(int(m["wall_s"]) for m in metas), metas[-1]["sha256"].upper()])
