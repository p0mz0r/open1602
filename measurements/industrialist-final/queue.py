# All games of the final build, two at a time, finished ones skipped: python -I queue.py [ROOT]
# seats-1200: run.ps1 per arm and phase; pairs: logged twins; giants: 9 Gigantes with/without an Industrialist.
import hashlib, os, pathlib, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else r"C:\tmp\industrialist-final-3")
EXE = ROOT / "bin" / "o1602-tool.exe"
SHA = "b54936cf1a64671db3e43188a7860fe17212295378e39edd1a9dc3c2464060f5"
ENV = dict(os.environ, ANNO1602_DIR=r"D:\GAMES\ANNO1602")
ENV["PATH"] = r"C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;" + ENV["PATH"]
ENV.pop("O1602_AI_LOG", None)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest().upper()
assert sha(EXE).lower() == SHA

def note(text):
    with open(ROOT / "queue.log", "a") as f: f.write(time.strftime("%H:%M:%S ") + text + "\n")

def seats(arm, phase):
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "run.ps1"),
                    "-Arm", str(arm), "-Phase", str(phase), "-Minutes", "1200"], env=ENV)

def save(stem, start, minutes, period, log, *more):
    env = dict(ENV, O1602_AI_LOG="1") if log else ENV
    t = time.time()
    with open(f"{stem}.out", "wb") as o, open(f"{stem}.err", "wb") as e:
        code = subprocess.run([str(EXE), "bench", str(start), "--minutes", str(minutes), "--period", str(period),
                               "--per-player", *more, "--out", f"{stem}.o1602"], stdout=o, stderr=e, env=env).returncode
    wall = int(time.time() - t); end = pathlib.Path(f"{stem}.o1602")
    with open(f"{stem}.chars", "wb") as o: subprocess.run([str(EXE), "aggressor", str(end)], stdout=o, stderr=o, env=env)
    pathlib.Path(f"{stem}.meta").write_text(f"exit={code} wall_s={wall} sha256={sha(end) if end.exists() else '-'}\n")

jobs = [(ROOT / "runs" / f"s17-m1200-p{p}-i{a}", seats, (a, p))
        for p in (0, 150, 300, 450, 600, 750, 900, 1050) for a in (1, 0)]
for n in ("s17-p0", "s17-p300", "s18-p0"):
    for c in (5, 3):
        stem = ROOT / "pairs" / f"{n}-c{c}"
        jobs.append((stem, save, (stem, ROOT / "pairs" / f"in-{n}-c{c}.o1602", 600, 10, True)))
for a in ("industrialist", "settler"):
    stem = ROOT / "giants" / a
    jobs.append((stem, save, (stem, ROOT / "giants" / f"in-{a}.o1602", 1200, 30, False, "--ai-phase", "0")))

def one(job):
    stem, run, args = job
    meta = pathlib.Path(f"{stem}.meta")
    if meta.exists(): return
    note(f"start {stem.name}")
    try: run(*args)
    except Exception as x: note(f"ERROR {stem.name}: {x!r}")
    note(f"end {stem.name} " + (meta.read_bytes().decode('utf-8-sig').strip() if meta.exists() else "NO META"))

with ThreadPoolExecutor(2) as pool: list(pool.map(one, jobs))
note("queue done")
