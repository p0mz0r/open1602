# The final set, 12 games at a time, finished ones skipped:
# python -I queue.py [seeds, default 17] [builds under C:\tmp\wood-hold, default cand base]
# e.g. python -I queue.py 17,18 cand; build ind: Industrialist games, and phase 0 without them
import pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(r"C:\tmp\wood-hold")
seeds = [int(s) for s in (sys.argv[1] if len(sys.argv) > 1 else "17").split(",")]
builds = sys.argv[2:] or ["cand", "base"]
jobs = [(b, s, a, p) for s in seeds for p in (750, 0, 150, 300, 450, 600, 900, 1050) for a in (1, 0) for b in builds
        if b != "ind" or a or p == 0]
def one(job):
    b, s, a, p = job
    if (ROOT / b / "runs" / f"s{s}-m1200-p{p}-i{a}.meta").exists(): return
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "run.ps1"),
                    "-Root", str(ROOT / b), "-Arm", str(a), "-Phase", str(p), "-Seed", str(s), "-Minutes", "1200"])
with ThreadPoolExecutor(12) as pool: list(pool.map(one, jobs))
