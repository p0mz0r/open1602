# The final set, three games at a time, finished ones skipped: python -I queue.py
import pathlib, subprocess
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(r"C:\tmp\debt-recovery")
jobs = [(b, a, p) for p in (750, 0, 150, 300, 450, 600, 900, 1050) for a in (1, 0) for b in ("cand", "base")]
def one(job):
    b, a, p = job
    if (ROOT / b / "runs" / f"s17-m1200-p{p}-i{a}.meta").exists(): return
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "run.ps1"),
                    "-Root", str(ROOT / b), "-Arm", str(a), "-Phase", str(p), "-Minutes", "1200"])
with ThreadPoolExecutor(3) as pool: list(pool.map(one, jobs))
