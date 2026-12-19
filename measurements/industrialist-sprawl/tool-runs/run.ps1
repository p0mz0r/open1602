# Step 2b (small tool runs) on the 9 Gigantes save: the baseline's commands with this build, 4 runs at once.
# Run from the worktree root. Outputs (logs, traces, end saves) go to build/giant/, not into git.
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$out = 'build\giant'
$tool = "$out\tool-bin\o1602-tool.exe"
$jobs = @()
foreach ($phase in 0, 300, 900) {
    $name = "tool-p$phase"
    $jobs += Start-Process -PassThru -NoNewWindow -FilePath $tool -RedirectStandardOutput "$out\$name.log" `
        -RedirectStandardError "$out\$name.err" -ArgumentList "bench $out\giants.o1602 --minutes 120 --period 5 --per-player --ai-phase $phase --out $out\$name.o1602"
}
# Traced, phase 0: mechanism counts only; its ticks are slowed by the log.
$env:O1602_AI_LOG = '1'
$jobs += Start-Process -PassThru -NoNewWindow -FilePath $tool -RedirectStandardOutput "$out\tool-trace.log" `
    -RedirectStandardError "$out\tool-trace.trace" -ArgumentList "bench $out\giants.o1602 --minutes 120 --period 5 --per-player --ai-phase 0 --out $out\tool-trace.o1602"
Remove-Item Env:O1602_AI_LOG
$jobs | Wait-Process   # the traced run takes 2-3 h: launch detached, not under a 2 h runner timeout
