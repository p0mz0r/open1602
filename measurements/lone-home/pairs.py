# The three fixed-seat pairs with cand/bin: 600 minutes, logged to files. python -I pairs.py [out dir]
import hashlib, os, pathlib, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(r"C:\tmp\lone-home-wood"); IN = pathlib.Path(r"C:\tmp\industrialist-final-3\pairs")
OUT = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "pairs"); OUT.mkdir(exist_ok=True)
EXE = ROOT / "cand" / "bin" / "o1602-tool.exe"
ENV = dict(os.environ, ANNO1602_DIR=r"D:\GAMES\ANNO1602", O1602_AI_LOG="1")
ENV["PATH"] = r"C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;" + ENV["PATH"]
def one(n):
    stem = OUT / n; t = time.time()
    with open(f"{stem}.out", "wb") as o, open(f"{stem}.err", "wb") as e:
        code = subprocess.run([str(EXE), "bench", str(IN / f"in-{n}.o1602"), "--minutes", "600", "--period", "10",
                               "--per-player", "--out", f"{stem}.o1602"], stdout=o, stderr=e, env=ENV).returncode
    with open(f"{stem}.chars", "wb") as o: subprocess.run([str(EXE), "aggressor", f"{stem}.o1602"], stdout=o, stderr=o, env=ENV)
    sha = hashlib.sha256(pathlib.Path(f"{stem}.o1602").read_bytes()).hexdigest().upper()
    pathlib.Path(f"{stem}.meta").write_text(f"exit={code} wall_s={int(time.time()-t)} sha256={sha}\n")
with ThreadPoolExecutor(1) as pool:
    list(pool.map(one, [f"{s}-c{c}" for s in ("s17-p0", "s17-p300", "s18-p0") for c in (5, 3)]))
