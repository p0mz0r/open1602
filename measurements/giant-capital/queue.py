# Waits for a free machine, then plays both 9 Gigantes games side by side, 20 x 60 minutes each: every
# hour's save starts the next, so the capital can be read each hour without logging.
# python -I queue.py [now]
import hashlib, os, pathlib, subprocess, sys, threading, time
ROOT = pathlib.Path(r"C:\tmp\giant-capital"); RUNS = ROOT / "runs"
EXE = r"C:\tmp\debt-recovery\cand\bin\o1602-tool.exe"
IN = pathlib.Path(r"C:\tmp\industrialist-final-3\giants")
env = {k: v for k, v in os.environ.items() if k != "O1602_AI_LOG"}
env["PATH"] = r"C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;" + env["PATH"]
env["ANNO1602_DIR"] = r"D:\GAMES\ANNO1602"
sha = lambda p: hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def log(s):
    with open(ROOT / "queue.log", "a") as f: f.write(time.strftime("%m-%d %H:%M:%S ") + s + "\n")
def busy():
    r = subprocess.run(["tasklist", "/FI", "IMAGENAME eq o1602-tool.exe", "/NH"], capture_output=True, text=True)
    return r.returncode != 0 or "o1602-tool" in r.stdout
def finished(d):
    d = pathlib.Path("C:/tmp") / d
    if len(list((d / "cand" / "runs").glob("*.meta"))) >= 32: return True
    newest = max((p.stat().st_mtime for p in d.rglob("*")), default=0)
    return time.time() - newest > 3600
def play(arm):
    save = IN / f"in-{arm}.o1602"
    for end in range(60, 1201, 60):
        stem = RUNS / f"{arm}-{end:04d}"
        t = time.time()
        with open(f"{stem}.out", "w") as o, open(f"{stem}.err", "w") as e:
            code = subprocess.run([EXE, "bench", str(save), "--minutes", "60", "--period", "30", "--per-player",
                                   "--ai-phase", "0", "--out", f"{stem}.o1602"], stdout=o, stderr=e, env=env).returncode
        ok = code == 0 and pathlib.Path(f"{stem}.o1602").exists()
        meta = f"exit={code} wall_s={time.time() - t:.0f} sha256={sha(f'{stem}.o1602') if ok else '-'}"
        pathlib.Path(f"{stem}.meta").write_text(meta + "\n"); log(f"{arm} {end} {meta}")
        if not ok: return
        with open(f"{stem}.metrics", "w") as o:
            subprocess.run([EXE, "state", f"{stem}.o1602", "--city-metrics"], stdout=o, stderr=subprocess.STDOUT, env=env)
        save = pathlib.Path(f"{stem}.o1602")
if "now" not in sys.argv:
    log("waiting"); idle = None
    while True:
        if busy() or not (finished("lone-home") and finished("rich-colony")): idle = None
        else: idle = idle or time.time()
        if idle and time.time() - idle >= 600: break
        time.sleep(60)
log(f"start exe={sha(EXE)} in={sha(IN / 'in-industrialist.o1602')[:8]},{sha(IN / 'in-settler.o1602')[:8]}")
ts = [threading.Thread(target=play, args=(a,)) for a in ("industrialist", "settler")]
[t.start() for t in ts]; [t.join() for t in ts]
log("done")
