# The bench set of one build, 12 games at a time (Ryzen 9 5950X), finished ones skipped:
# python -I measurements/bench/queue.py ROOT SEEDS [ARMS, default 1,0 [PHASE OFFSET, default 0]], e.g. C:\tmp\base-main 17,18,19,20
# ROOT holds bin\o1602-tool.exe; the runs go to ROOT\runs.
import pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
root = pathlib.Path(sys.argv[1]); seeds = [int(s) for s in sys.argv[2].split(",")]
arms = [int(a) for a in (sys.argv[3] if len(sys.argv) > 3 else "1,0").split(",")]
offset = int(sys.argv[4]) if len(sys.argv) > 4 else 0  # 75: other start timings than the usual set
script = pathlib.Path(__file__).parents[1] / "wood-hold" / "run.ps1"
(root / "runs").mkdir(exist_ok=True)
def one(job):
    s, a, p = job
    if (root / "runs" / f"s{s}-m1200-p{p}-i{a}.meta").exists(): return
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), "-Root", str(root),
                    "-Arm", str(a), "-Phase", str(p), "-Seed", str(s), "-Minutes", "1200"])
with ThreadPoolExecutor(12) as pool:
    list(pool.map(one, [(s, a, p) for s in seeds for p in range(offset, 1200, 150) for a in arms]))
