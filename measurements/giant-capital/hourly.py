# python -I hourly.py : the capital 7/0 at every hour's save, one line each
import pathlib, re
R = pathlib.Path(r"C:\tmp\giant-capital\runs")
for arm in ("industrialist", "settler"):
    print(arm, "min seat_res gold cities | houses res c0 c1 c2 c3 c4 | smiths smelters | free tools wood bricks t | used tools/h")
    for f in sorted(R.glob(f"{arm}-*.metrics")):
        s = f.read_text(errors="replace").split("city of player 9, island 7 #0:")
        if len(s) < 2: print(f.name, "no capital"); continue
        s = s[1].split("city of player")[0]
        o = f.with_suffix(".out").read_text(errors="replace")
        seat = re.findall(r"player 9: (\d+) cities, (\d+) inhabitants, (-?\d+) gold", o)[-1]
        h, i = re.search(r"(\d+) houses, (\d+) inh", s).groups()
        cl = [(re.search(rf"needs of class {k} \((\d+)", s) or [0, "0"])[1] for k in range(5)]
        b = lambda n: (re.search(rf"supply {n} \S+ \(raw \d+\): (\d+)", s) or [0, "0"])[1]
        w = {m[0]: m[1:] for m in re.findall(r"construction ware (\d+): (\d+) units in 60 closed minutes, (\d+) free", s)}
        t = lambda n, k: int(w.get(n, (0, 0))[k]) // 32
        print(f.stem[-4:], seat[1], seat[2], seat[0], "|", h, i, *cl, "|", b(20515), b(20521), "|", t("22", 1), t("23", 1), t("24", 1), "|", t("22", 0))
