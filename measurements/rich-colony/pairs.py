# Seat 3 of the logged pairs: python -I pairs.py PAIRS_DIR OUT.csv
import csv, pathlib, re, sys
rows = []
for f in sorted(pathlib.Path(sys.argv[1]).glob("*.err")):
    r = dict(build=f.stem.split("-")[0], pair=f.stem.split("-", 1)[1]); short = {}; samples = 0; ppl = {}; verdicts = 0; plan = founded = None; cities = 0
    for l in open(f, encoding="latin1"):
        m = re.match(r"\[ai 3 (\d+)s\] (.*)", l)
        if not m: continue
        t, x = int(m[1]) // 60, m[2]
        verdicts += "verdict refused: not positive" in x
        if plan is None and re.match(r"colony plan: crop (46|47|48|50|51) ", x): plan = t
        if q := re.match(r"found from plan \d+ crop (\d+)", x):
            if founded is None and int(q[1]) in (46, 47, 48, 50, 51): founded = t
        if x.startswith("track gold") and t <= 601: gold = int(x.split()[2])
        if x.startswith("track city"):
            p = re.match(r"track city (\S+) people (\d+)", x); ppl.setdefault(t, []).append((int(p[2]), p[1], "/".join(re.findall(r" (\d+)/\d+/\d+", x.split("classes")[1]))))
            g = {int(a): b.split("/") for a, b in re.findall(r" (\d+):(\S+)", x.split("classes")[0])}
            for w in (15, 16, 17, 18, 20):
                if w in g and int(g[w][3]) > 0 and int(g[w][5]) < 128: short[w] = short.get(w, 0) + 1
    last = ppl[max(ppl)]; big = max(last)
    r.update(first_crop_plan=plan, first_crop_colony=founded, not_positive_lines=verdicts, end_gold=gold, end_cities=len(last), end_residents=sum(p[0] for p in last),
             largest_city=big[1], largest_residents=big[0], classes=big[2], **{f"short_samples_{w}": short.get(w, 0) for w in (15, 16, 17, 18, 20)},
             sha256=re.search(r"sha256=(\S+)", f.with_suffix(".meta").read_text())[1])
    rows.append(r)
w = csv.DictWriter(open(sys.argv[2], "w", newline=""), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
