# Per seat, baseline (tables-1200-off runs) against the surplus fix, from the bench --per-player output:
#   python -I compare.py BASE_RUNS FIX_RUNS PHASE [PHASE ...]
# Prints one markdown row per seat and the first period whose per-player block differs.
import pathlib, re, sys


def read(p):
    b = p.read_bytes()
    return (b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8-sig", "replace")).replace("\r", "")


def periods(text):
    """[(minute, block text)] per 30-minute period."""
    marks = list(re.finditer(r"^ +(\d+) +[\d.]+ .*$", text, re.M))
    return [(int(m.group(1)), text[m.end():marks[i + 1].start() if i + 1 < len(marks) else len(text)])
            for i, m in enumerate(marks)]


def seats(text):
    out = {}
    for minute, block in periods(text):
        for p, cities, inh, gold, rest in re.findall(
                r"player (\d+): (\d+) cities, (\d+) inhabitants, (-?\d+) gold.*\n(.*)", block):
            content = [int(c) for c in re.findall(r"content (\d+)", rest)]
            s = out.setdefault(p, dict(min_gold=None, min_at=0, peak=0, broke_at=None, debt_at=None, low_content=0))
            g = int(gold)
            if s["min_gold"] is None or g < s["min_gold"]:
                s["min_gold"], s["min_at"] = g, minute
            if g < 0 and s["broke_at"] is None:
                s["broke_at"] = minute
            if g < -1000 and s["debt_at"] is None:  # the lean threshold (kLeanMoney)
                s["debt_at"] = minute
            s["peak"] = max(s["peak"], int(inh))
            s["low_content"] += 1 if content and min(content) < 128 else 0
            s.update(end_gold=g, residents=int(inh), cities=int(cities), periods=s.get("periods", 0) + 1)
    return out


def chars(path):
    return dict(re.findall(r"player (\d+): (\w[\w ]*)", read(path))) if path.exists() else {}


def first_diff(a, b):
    pa, pb = periods(a), periods(b)
    for (ma, ba), (mb, bb) in zip(pa, pb):
        strip = lambda t: [l for l in t.splitlines() if "player " in l or "taxes " in l]  # not the timings
        if strip(ba) != strip(bb):
            return ma
    return None


base, fix = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
print("| Phase | Seat | Character | Residents base / fix | Peak base / fix | Collapse base / fix "
      "| Min gold base / fix (minute) | End gold base / fix | First minute < 0 base / fix "
      "| First minute < -1000 base / fix | Periods with a class below full content base / fix |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for phase in sys.argv[3:]:
    stem = f"s17-m1200-p{phase}-i0"
    a, b = read(base / f"{stem}.out"), read(fix / f"{stem}.out")
    sa, sb = seats(a), seats(b)
    ch = chars(fix / f"{stem}.chars")
    for p in sorted(sa, key=int):
        x, y = sa[p], sb.get(p, {})
        col = lambda s: "yes" if s and s["residents"] < 0.7 * s["peak"] else "no"
        print(f"| {phase} | {p} | {ch.get(p, '?').strip()} | {x['residents']} / {y.get('residents')} | {x['peak']} / {y.get('peak')} "
              f"| {col(x)} / {col(y)} | {x['min_gold']} ({x['min_at']}) / {y.get('min_gold')} ({y.get('min_at')}) "
              f"| {x['end_gold']} / {y.get('end_gold')} | {x['broke_at'] or '-'} / {y.get('broke_at') or '-'} "
              f"| {x['debt_at'] or '-'} / {y.get('debt_at') or '-'} | {x['low_content']} / {y.get('low_content')} |")
    sha = lambda d: re.search(r"sha256=(\w+)", read(d / f"{stem}.meta")).group(1)
    debts = [s["debt_at"] for s in sa.values() if s["debt_at"]]
    print(f"<!-- phase {phase}: first differing period minute {first_diff(a, b)}; first base sample below -1000: "
          f"{min(debts) if debts else '-'}; end save {'same' if sha(base) == sha(fix) else 'differs'} -->")
