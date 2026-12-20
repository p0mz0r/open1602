# From the worktree root, with giants.o1602 and the three baseline ind-p*.o1602 saves in build/giant.
$ErrorActionPreference = 'Stop'
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$out = 'build\giant'
$tool = 'build\mingw\bin\o1602-tool.exe'
$jobs = @()
foreach ($phase in 'trace', 0, 300, 900) {
    if ($jobs.Count -eq 3) {
        while (!($jobs | Where-Object HasExited)) { Start-Sleep -Seconds 30 }
    }
    $name = "district-p$phase"
    $err = "$out\$name.err"
    Remove-Item Env:O1602_AI_LOG -ErrorAction SilentlyContinue
    if ($phase -eq 'trace') {
        $env:O1602_AI_LOG = '1'
        $name = 'district-trace'
        $err = "$out\$name.trace"
        $phase = 0
    }
    $jobs += Start-Process -WindowStyle Hidden -PassThru -FilePath $tool -RedirectStandardOutput "$out\$name.log" `
        -RedirectStandardError $err -ArgumentList "bench $out\giants.o1602 --minutes 120 --period 5 --per-player --ai-phase $phase --out $out\$name.o1602"
    $null = $jobs[-1].Handle  # Windows PowerShell needs an open handle to retain ExitCode after WaitForExit.
}
foreach ($job in $jobs) {
    $job.WaitForExit()
    if ($job.ExitCode -ne 0) { throw "bench failed: $($job.Id)" }
}
foreach ($name in 'giants','ind-p0','ind-p300','ind-p900','district-p0','district-p300','district-p900','district-trace') {
    $process = Start-Process -WindowStyle Hidden -Wait -PassThru -FilePath $tool -RedirectStandardOutput "$out\$name.cities.txt" `
        -ArgumentList "state $out\$name.o1602 --towns --city-metrics"
    if ($process.ExitCode -ne 0) { throw "state failed: $name" }
}
