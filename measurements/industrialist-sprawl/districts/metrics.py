"""Run python measurements/industrialist-sprawl/districts/metrics.py build/giant after run.ps1."""
import json
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "baseline"))
import metrics as baseline

TOWN = re.compile(r"^town of player (\d+) island (\d+) #(\d+): .*?, (\d+) lacking services,")
DISTRICT = re.compile(r"^\[ai (\d+) \d+s\] city (\d+/\d+): district at (\d+,\d+)")


def coverage(path):
    towns = {}
    for line in path.read_text(errors="replace").splitlines():
        if m := TOWN.match(line):
            towns[tuple(map(int, m.groups()[:3]))] = int(m[4])
    cities = baseline.cities(path)
    for c in cities:
        c["unserved"] = towns[c["player"], c["island"], c["city"]] if c["houses"] else 0
    giants = [c for c in cities if c["island"] in baseline.GIANTS]
    assert len(giants) == 9
    return dict(giant_cities=giants, unserved=sum(c["unserved"] for c in cities))


def main(root):
    yield {"run": "start", **coverage(root / "giants.cities.txt")}
    for line in (here.parent / "baseline/summary.jsonl").read_text().splitlines():
        row = json.loads(line)
        if row.get("arm") == "ind" and row["phase"] != "trace":
            info = coverage(root / (row["run"] + ".cities.txt"))
            assert [{k: v for k, v in c.items() if k != "unserved"} for c in info["giant_cities"]] == row["giant_cities"]
            yield {"run": row["run"], "unserved": info["unserved"],
                   "giant_unserved": sum(c["unserved"] for c in info["giant_cities"])}
    for log in sorted(root.glob("district-*.log")):
        name = log.stem
        players, minutes, tick = baseline.bench(log)
        assert minutes[-1]["minute"] == 120
        row = dict(run=name, arm="district", phase=name.split("-")[1], tick=tick,
                   total=minutes[-1], players=players, **coverage(root / (name + ".cities.txt")))
        if name == "district-trace":
            with log.with_suffix(".trace").open(errors="replace") as trace:
                sites = {m.groups() for line in trace if (m := DISTRICT.match(line))}
            row["trace"] = dict(districts=len(sites), cities=len({s[:2] for s in sites}),
                                giant_districts=sum(int(s[1].split("/")[0]) in baseline.GIANTS for s in sites))
        yield row


if __name__ == "__main__":
    assert TOWN.match("town of player 1 island 4 #0: 12 houses, 2 lacking services,").groups() == ("1", "4", "0", "2")
    assert DISTRICT.match("[ai 9 31508s] city 4/0: district at 12,13").groups() == ("9", "4/0", "12,13")
    for result in main(Path(sys.argv[1])):
        print(json.dumps(result))
