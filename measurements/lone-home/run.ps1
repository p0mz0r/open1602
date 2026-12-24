# Usage: powershell -File run.ps1 -Arm 0|1 -Phase N [-Seed 17] [-Minutes 600]
param([string]$Root = "C:\tmp\lone-home-wood\cand", [switch]$Log, [int]$Arm, [int]$Phase, [int]$Seed = 17, [int]$Minutes = 600)
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
Remove-Item Env:O1602_AI_LOG -ErrorAction SilentlyContinue
if ($Log) { $env:O1602_AI_LOG = "1" }
$stem = "$Root\runs\s$Seed-m$Minutes-p$Phase-i$Arm$(if ($Log) { "-log" })"
$t = Get-Date
& "$Root\bin\o1602-tool.exe" bench --players 5 --seed $Seed --minutes $Minutes --period 30 --level 2 --ai open1602 --ai-phase $Phase --per-player --industrialists $Arm --out "$stem.o1602" > "$stem.out" 2> "$stem.err"
$code = $LASTEXITCODE
$wall = ((Get-Date) - $t).TotalSeconds
& "$Root\bin\o1602-tool.exe" aggressor "$stem.o1602" > "$stem.chars" 2>&1
$sha = (Get-FileHash "$stem.o1602" -Algorithm SHA256).Hash
"exit=$code wall_s=$([int]$wall) sha256=$sha" | Out-File -Encoding utf8 "$stem.meta"
