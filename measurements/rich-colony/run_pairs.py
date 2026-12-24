# The fixed-seat pairs, logged, one at a time, only while fewer than three o1602-tool run.
import os, pathlib, subprocess, time, hashlib
R = pathlib.Path(r"C:\tmp\rich-colony"); IN = pathlib.Path(r"C:\tmp\industrialist-final-3\pairs")
ENV = dict(os.environ, ANNO1602_DIR=r"D:\GAMES\ANNO1602", O1602_AI_LOG="1")
ENV["PATH"] = r"C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;" + ENV["PATH"]
def running():
    return subprocess.run(["tasklist", "/FI", "IMAGENAME eq o1602-tool.exe"], capture_output=True, text=True).stdout.count("o1602-tool")
jobs = [(x, n) for x in ("diag", "candiag") for n in ("s18-p0-c5", "s17-p0-c5", "s18-p0-c3", "s17-p0-c3")]
for exe, n in jobs:
    stem = R / "pairs" / f"{exe}-{n}"
    if pathlib.Path(f"{stem}.meta").exists(): continue
    free = 0
    while free < 12:  # a slot free for a minute, not one between two games of another queue
        free = free + 1 if running() < 3 else 0
        time.sleep(5)
    t = time.time()
    with open(f"{stem}.out", "wb") as o, open(f"{stem}.err", "wb") as e:
        c = subprocess.run([str(R / exe / "o1602-tool.exe"), "bench", str(IN / f"in-{n}.o1602"), "--minutes", "600", "--period", "10", "--per-player", "--out", f"{stem}.o1602"], stdout=o, stderr=e, env=ENV).returncode
    sha = hashlib.sha256(pathlib.Path(f"{stem}.o1602").read_bytes()).hexdigest() if c == 0 else "-"
    pathlib.Path(f"{stem}.meta").write_text(f"exit={c} wall_s={int(time.time()-t)} sha256={sha}\n")
