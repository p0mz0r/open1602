"""Extract food outcomes from one-minute o1602-tool bench logs for measure.py."""

import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean


def metrics(lines):
    cities = defaultdict(dict)
    orders = {}
    for line in lines:
        if line.startswith("food "):
            _, minute, owner, city, _, stock, _, asked, _, ate, _, landed, _, sent, _, upkeep = line.split()
            cities[owner, city][int(minute)] = tuple(map(int, (stock, asked, ate, landed, sent, upkeep)))
        match = re.match(r"\[ai (\d+) (\d+)s\] supply ship \d+: ware 14 .* to (\d+/\d+),", line)
        if match:
            owner, second, city = match.groups()
            orders.setdefault((owner, city), int(second))
    if not cities:
        raise ValueError("Missing food ledger. Use O1602_AI_LOG=1 and --per-player --period 1")

    unfilled = short = supplier_short = 0
    gaps, recovery, upkeep_delta, deliveries = [], [], [], []
    for key, samples in cities.items():
        risk = None
        last_export = None
        order = orders.get(key)
        for minute, (stock, asked, ate, landed, sent, upkeep) in sorted(samples.items()):
            if sent:
                last_export = minute
            if asked > ate:
                unfilled += asked - ate
                short += 1
                supplier_short += last_export is not None and minute - last_export < 60
            if order is not None and landed and minute * 60 > order:
                deliveries.append(minute - order / 60)
                order = None
            if risk is None and asked and stock < 30 * asked:
                risk = minute
        # A city lost and refounded leaves a gap. Judge only complete windows.
        if risk is None or any(risk + dt not in samples for dt in range(61)):
            continue
        window = [samples[risk + dt] for dt in range(60)]
        gaps.append(sum(max(0, asked - ate) for _, asked, ate, *_ in window))
        recovery.append(next((dt for dt, (stock, asked, ate, *_) in enumerate(window)
                              if asked and ate >= asked and stock >= 30 * asked), 60))
        upkeep_delta.append(samples[risk + 60][-1] - samples[risk][-1])

    def average(values):
        return round(mean(values), 4) if values else "n/a"

    return dict(unfilled_units=unfilled, short_minutes=short, supplier_short_minutes=supplier_short,
                gap60_units=average(gaps), recovery_minutes=average(recovery), upkeep_delta=average(upkeep_delta),
                delivery_minutes=average(deliveries), episodes=len(gaps), deliveries=len(deliveries))


if __name__ == "__main__":
    example = ["[ai 0 30s] supply ship 3: ware 14 (10 t) from city 2/0 to 1/0, 5 s away"]
    example += [f"food {m} 0 1/0 stock {0 if m == 1 else 60} asked 2 ate {1 if m == 1 else 2} "
                f"in {int(m == 2)} out 0 upkeep {m}" for m in range(1, 62)]
    assert metrics(example) == dict(unfilled_units=1, short_minutes=1, supplier_short_minutes=0, gap60_units=1,
                                    recovery_minutes=1, delivery_minutes=1.5, upkeep_delta=60, episodes=1, deliveries=1)
    gap = [line for line in example if not line.startswith("food 30 ")]
    assert metrics(gap)["episodes"] == 0
    for log in Path(sys.argv[1]).glob("*/*/*.err"):
        result = metrics(log.read_text(encoding="utf-8", errors="replace").splitlines())
        log.with_suffix(".metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
