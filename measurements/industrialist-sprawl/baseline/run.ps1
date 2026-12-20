# Giant-island runs: arms from the same 9 Gigantes save, 120 game minutes, all untraced runs at once,
# then (or, with -Concurrent, alongside) one traced phase-0 run per arm in -Trace.
# Run from the worktree root. Outputs (logs, traces, end saves) go to -Out, not into git.
# Baseline (step 0): .\run.ps1 -Concurrent   (defaults below)
# Mine chains (step 3): see ../mines/mines.toml
param(
    [hashtable]$Arms = @{ ind = 'build\giant\ind-bin\o1602-tool.exe'; spr = 'build\giant\sprawl-bin\o1602-tool.exe' },
    [string[]]$Trace = @('ind', 'spr'),
    [string]$Out = 'build\giant',
    [string]$Save = 'build\giant\giants.o1602',
    [switch]$Concurrent   # traced runs alongside the untraced ones (as the baseline did)
)
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
function Start-Bench($arm, $name, $phase) {
    Start-Process -PassThru -NoNewWindow -FilePath $Arms[$arm] -RedirectStandardOutput "$Out\$name.log" `
        -RedirectStandardError "$Out\$name.$(if ($name -like '*-trace') { 'trace' } else { 'err' })" `
        -ArgumentList "bench $Save --minutes 120 --period 5 --per-player --ai-phase $phase --out $Out\$name.o1602"
}
"start $(Get-Date -Format o)" | Add-Content "$Out\wall.txt"
$jobs = @()
foreach ($arm in $Arms.Keys) {
    foreach ($phase in 0, 300, 900) { $jobs += Start-Bench $arm "$arm-p$phase" $phase }
}
if (-not $Concurrent) { $jobs | Where-Object { -not $_.HasExited } | Wait-Process; "untraced done $(Get-Date -Format o)" | Add-Content "$Out\wall.txt" }
# Traced, phase 0: mechanism counts only; its ticks are slowed by the log.
$env:O1602_AI_LOG = '1'
foreach ($arm in $Trace) { $jobs += Start-Bench $arm "$arm-trace" 0 }
Remove-Item Env:O1602_AI_LOG
$jobs | Where-Object { -not $_.HasExited } | Wait-Process   # the traced runs take 2-3 h: launch detached, not under a 2 h runner timeout
"done $(Get-Date -Format o)" | Add-Content "$Out\wall.txt"
