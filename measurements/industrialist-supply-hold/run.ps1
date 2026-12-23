# Usage: powershell -File run.ps1 -Phase N [-Bin bin] [-Runs runs] [-Period 30] [-Log 0|1]  (frozen tool in C:\tmp\industrialist-fix1\<Bin>)
param([int]$Phase, [string]$Bin = "bin", [string]$Runs = "runs", [int]$Period = 30, [int]$Log = 0, [int]$Seed = 17, [int]$Minutes = 600)
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
if ($Log) { $env:O1602_AI_LOG = '1' } else { Remove-Item Env:O1602_AI_LOG -ErrorAction SilentlyContinue }
$stem = "C:\tmp\industrialist-fix1\$Runs\s$Seed-m$Minutes-p$Phase-i1" + $(if ($Log) { "-log" } else { "" }) + $(if ($Period -ne 30) { "-t$Period" } else { "" })
$exe = "C:\tmp\industrialist-fix1\$Bin\o1602-tool.exe"
$t = Get-Date
$pr = Start-Process -Wait -PassThru -NoNewWindow $exe -ArgumentList "bench --players 5 --seed $Seed --minutes $Minutes --period $Period --level 2 --ai open1602 --ai-phase $Phase --per-player --industrialists 1 --out $stem.o1602" -RedirectStandardOutput "$stem.out" -RedirectStandardError "$stem.err"
$wall = ((Get-Date) - $t).TotalSeconds
Start-Process -Wait -NoNewWindow $exe -ArgumentList "aggressor $stem.o1602" -RedirectStandardOutput "$stem.chars" -RedirectStandardError "$stem.chars.err"
$sha = (Get-FileHash "$stem.o1602" -Algorithm SHA256).Hash
"exit=$($pr.ExitCode) wall_s=$([int]$wall) sha256=$sha" | Out-File -Encoding ascii "$stem.meta"
