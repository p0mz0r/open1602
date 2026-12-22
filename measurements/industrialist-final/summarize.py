# Summarize bench runs: python -I summarize.py RUNS_DIR OUT_CSV
import sys, re, pathlib, csv
runs = pathlib.Path(sys.argv[1]); rows = []
NAMES = {"trader":1,"conqueror":2,"settler":3,"aggressor":4,"industrialist":5}
def read(p):
    b = p.read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8-sig", "replace")
for meta in sorted(runs.glob("*.meta")):
    stem = meta.with_suffix("")
    m = re.match(r"s(\d+)-m(\d+)-p(\d+)-i(\d)", stem.name)
    seed, minutes, phase, arm = m.groups()
    md = dict(kv.split("=") for kv in read(meta).split())
    out = read(stem.with_suffix(".out")); err = read(stem.with_suffix(".err"))
    chars = dict(re.findall(r"player (\d+): (\w[\w ]*)", read(stem.with_suffix(".chars"))))
    # last per-player block = end of run
    out = out.replace("\r", "")
    rowsm = list(re.finditer(r"^ +(\d+) +[\d.]+ ", out, re.M))
    lastmin = [r.group(1) for r in rowsm]
    last = out[rowsm[-1].end():] if rowsm else out
    peak = {}
    for p, inh in re.findall(r"player (\d+): \d+ cities, (\d+) inhabitants", out):
        peak[p] = max(peak.get(p, 0), int(inh))
    for p, c, inh, gold in re.findall(r"player (\d+): (\d+) cities, (\d+) inhabitants, (-?\d+) gold", last):
        rows.append(dict(seed=seed, minutes=minutes, phase=phase, industrialists=arm, player=p,
                         character=chars.get(p, "?").strip(), cities=c, residents=inh, gold=gold, peak=peak[p],
                         collapse=int(int(inh) < 0.7 * peak[p]),
                         end_minute=lastmin[-1] if lastmin else "", exit=md["exit"], wall_s=md["wall_s"],
                         sha256=md["sha256"], stderr_lines=len(err.strip().splitlines())))
w = csv.DictWriter(open(sys.argv[2], "w", newline=""), fieldnames=list(rows[0]))
w.writeheader(); w.writerows(rows)
