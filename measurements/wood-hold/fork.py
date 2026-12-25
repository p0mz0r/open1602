# Pair 17/0 Industrialist from the middle of its stall: the base game to minute 440, then 160 minutes with each build.
import os, pathlib, subprocess, time, hashlib
W = pathlib.Path(r"C:\tmp\wood-hold"); F = W / "fork"; F.mkdir(exist_ok=True)
BASE = r"C:\tmp\rich-colony\cand\bin\o1602-tool.exe"; HOLD = str(W / "hold" / "o1602-tool.exe")
ENV = dict(os.environ, ANNO1602_DIR=r"D:\GAMES\ANNO1602", O1602_AI_LOG="1")
ENV["PATH"] = r"C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;" + ENV["PATH"]
def running():
    return subprocess.run(["tasklist", "/FI", "IMAGENAME eq o1602-tool.exe"], capture_output=True, text=True).stdout.count("o1602-tool")
def play(exe, start, minutes, name):
    stem = F / name
    if pathlib.Path(f"{stem}.meta").exists(): return
    free = 0
    while free < 12:
        free = free + 1 if running() < 3 else 0
        time.sleep(5)
    with open(f"{stem}.out", "wb") as o, open(f"{stem}.err", "wb") as e:
        c = subprocess.run([exe, "bench", str(start), "--minutes", str(minutes), "--period", "10", "--per-player", "--out", f"{stem}.o1602"], stdout=o, stderr=e, env=ENV).returncode
    pathlib.Path(f"{stem}.meta").write_text(f"exit={c} sha256={hashlib.sha256(pathlib.Path(f'{stem}.o1602').read_bytes()).hexdigest()}\n")
play(BASE, r"C:\tmp\industrialist-final-3\pairs\in-s17-p0-c5.o1602", 440, "start440")
play(str(W / "lock" / "o1602-tool.exe"), F / "start440.o1602", 160, "lock2")
