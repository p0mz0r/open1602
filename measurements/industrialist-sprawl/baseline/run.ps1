# Giant-island baseline: both arms from the same 9 Gigantes save, 120 game minutes, all runs at once.
# Run from the worktree root. Outputs (logs, traces, end saves) go to build/giant/, not into git.
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$out = 'build\giant'
$arms = @{ ind = "$out\ind-bin\o1602-tool.exe"; spr = "$out\sprawl-bin\o1602-tool.exe" }
$jobs = @()
foreach ($arm in $arms.Keys) {
    foreach ($phase in 0, 300, 900) {
        $name = "$arm-p$phase"
        $jobs += Start-Process -PassThru -NoNewWindow -FilePath $arms[$arm] -RedirectStandardOutput "$out\$name.log" `
            -RedirectStandardError "$out\$name.err" -ArgumentList "bench $out\giants.o1602 --minutes 120 --period 5 --per-player --ai-phase $phase --out $out\$name.o1602"
    }
    # Traced, phase 0: mechanism counts only; its ticks are slowed by the log.
    $env:O1602_AI_LOG = '1'
    $jobs += Start-Process -PassThru -NoNewWindow -FilePath $arms[$arm] -RedirectStandardOutput "$out\$arm-trace.log" `
        -RedirectStandardError "$out\$arm-trace.trace" -ArgumentList "bench $out\giants.o1602 --minutes 120 --period 5 --per-player --ai-phase 0 --out $out\$arm-trace.o1602"
    Remove-Item Env:O1602_AI_LOG
}
$jobs | Wait-Process   # the traced runs take 2-3 h: launch detached, not under a 2 h runner timeout
