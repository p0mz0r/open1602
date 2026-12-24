# The 32 final games once the pairs are done and no o1602-tool has run for five minutes (checked every 30 s).
import pathlib, subprocess, sys, time
R = pathlib.Path(r"C:\tmp\rich-colony")
def running():
    return subprocess.run(["tasklist", "/FI", "IMAGENAME eq o1602-tool.exe"], capture_output=True, text=True).stdout.count("o1602-tool")
idle = 0
while idle < 10:
    idle = idle + 1 if running() == 0 else 0
    time.sleep(30)
sys.exit(subprocess.run([sys.executable, "-I", str(R / "queue.py"), sys.argv[1], "cand"]).returncode)
