# Slice C counts of one seat in logged pair runs: python -I pairs.py PAIRS_DIR SEAT OUT_CSV
# Prints the event lists; writes one CSV row per run. Log figures come every 10 game minutes.
import csv, pathlib, re, sys
root, seat, out = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
CROP = {0: "any land", 2: "ore", 3: "gold", 45: "grain", 46: "tobacco", 47: "spices", 48: "sugar", 49: "cotton", 50: "wine", 51: "cocoa"}
MINE = {"22401": "ore", "22403": "deep ore", "22405": "gold", "22407": "quarry"}
CLASS = ["pioneers", "settlers", "citizens", "merchants", "aristocrats"]
PRICE = {}
src = pathlib.Path(__file__).resolve().parents[2] / "engine/assets/include/o1602/assets/game_data.hpp"
nums = re.search(r"kBasePrices = \{(.*?)\};", src.read_text(encoding="utf-8"), re.S)[1]
PRICE = [int(n) for n in re.findall(r"\d+", re.sub(r"//.*", "", nums))]
rows = []
for err in sorted(root.glob("s*-c?.err")):
    run = err.stem; now = None; people = {}; mix = {}; first = {}; found = []; mines = []; wars = []; lost = []
    money = []; churn = {}; day = {}; sold = bought = 0; land = {}
    def close():
        for w, (b, s) in day.items():
            if b and s: churn[w] = churn.get(w, 0) + min(b, s)
        day.clear()
    for line in err.open(encoding="utf-8", errors="replace"):
        m = re.match(r"\[ai (\d+) (\d+)s\] (.*)", line)
        if not m: continue
        who, sec, t = m[1], int(m[2]), m[3]; minute = sec // 60
        if who != seat:
            if re.search(rf"(declares war on|ends the war on|starts the war on) player {seat}\b", t): wars.append(f"{minute} by {who}: {t[:60]}")
            continue
        if re.match(r"(declares war|ends the war|attack starts the war|joins its ally|signs peace)", t): wars.append(f"{minute}: {t[:75]}")
        elif r := re.match(r"found a city on island (\d+) .*: (\w+)", t):
            if r[2] == "built": found.append([minute, r[1], "?"])
        elif r := re.match(r"found from plan \d+ crop (\d+)", t): found[-1][2] = CROP.get(int(r[1]), r[1])
        elif r := re.match(r"value found city (\S+) kind (\w+)", t): found[-1][2] += f" ({r[2]})"
        elif r := re.match(r"mine (\d+) at (\d+,\d+) with", t): mines.append(f"{minute} {MINE.get(r[1], r[1])}")
        elif "gives up city" in t or "given up" in t or "ran out" in t or "its war freed" in t: lost.append(f"{minute}: {t[:80]}")
        elif r := re.match(r"track money .* sold (\d+) bought (\d+)", t):
            close(); sold += int(r[1]); bought += int(r[2]); now = minute
        elif r := re.match(r"track city (\S+) people (\d+) .* classes (.*)", t):
            c = [int(x.split("/")[0]) for x in r[3].split()]
            people.setdefault(r[1], {})[minute] = int(r[2]); mix.setdefault(r[1], {})[minute] = c
            for k, n in enumerate(c):
                if n and k not in first: first[k] = (minute, r[1])
        elif r := re.match(r"track flows (\S+)(.*)", t):
            for w, kinds in re.findall(r" (\d+):(\S+)", r[2]):
                f = dict((k, int(v)) for k, v in (x.split("=") for x in kinds.split(",")))
                b, s = day.get(int(w), (0, 0)); day[int(w)] = (b + f.get("bought", 0), s + f.get("sold", 0))
    close()
    # Colonies: founded after minute 60 (the first city comes before); one replacing a razed home counts too.
    # The capital here: the city with the most people at any sample (the engine's land rule is not logged).
    cap = max(people, key=lambda c: max(people[c].values())); peak = max(people[cap].values())
    at = next(m for m, n in people[cap].items() if n == peak); near = next(m for m, n in people[cap].items() if n >= 0.95 * peak)
    last = max(m for c in people.values() for m in c); total = {}
    for c in people.values():
        for m, n in c.items(): total[m] = total.get(m, 0) + n
    t_churn = sum(churn.values()) / 32
    loss = sum(q / 32 * PRICE[w] * 0.25 for w, q in churn.items())  # bought at 3/4 or full, sold at half the base price
    bench = re.findall(rf"player {seat}: (\d+) cities, (\d+) inhabitants, (-?\d+) gold", (root / f"{run}.out").read_text())[-1]
    row = dict(run=run, character="industrialist" if run.endswith("c5") else "settler", cities=bench[0], residents=bench[1], gold=bench[2],
               peak_empire=max(total.values()), capital=cap, capital_peak=peak, capital_peak_min=at, capital_95pct_min=near,
               capital_end=people[cap].get(last, 0), capital_peak_mix="/".join(map(str, mix[cap][at])),
               first_settlers=first.get(1, ("",))[0], first_citizens=first.get(2, ("",))[0], first_merchants=first.get(3, ("",))[0],
               first_aristocrats=first.get(4, ("",))[0], colonies=sum(m >= 60 for m, _, _ in found), colony_order="; ".join(f"{m} i{i} {k}" for m, i, k in found),
               mines="; ".join(mines), sales_gold=sold, purchases_gold=bought, resold_t=round(t_churn), min_resale_loss=round(loss),
               wars="; ".join(wars), losses="; ".join(lost), sha256=re.search(r"sha256=(\S+)", (root / f"{run}.meta").read_text())[1])
    rows.append(row); print(); [print(f"{k}: {v}") for k, v in row.items()]
    print("resold t by ware", {w: round(q / 32) for w, q in sorted(churn.items(), key=lambda x: -x[1])})
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
