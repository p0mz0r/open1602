# Lets a person play the Industrialist's seat on a bench map and keeps every autosave.
# powershell -ExecutionPolicy Bypass -File measurements\bench\play.ps1 -Seed 17 [-Resume]
# Needs build\game\bin\open1602.exe and C:\tmp\play-starts\seed<N>-start.o1602 (see docs\industrialist\human-games.md).
# The player's own lastgame.o1602 is put back at the end; the autosave interval is the game's own setting.
param([int]$Seed = 17, [switch]$Resume, [string]$Root = "C:\tmp\play-starts", [string[]]$GameArgs = @())
$ErrorActionPreference = "Stop"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$exe = "$PSScriptRoot\..\..\build\game\bin\open1602.exe"
$saves = "$env:APPDATA\Open1602\saves"
$last = "$saves\lastgame.o1602"
$rec = "$Root\seed$Seed"
$backup = "$Root\own-saves"
if (Test-Path $backup) { throw "$backup exists: an earlier run did not put your last game back. Copy its files to $saves, then delete it." }
New-Item -ItemType Directory -Force $rec | Out-Null
$load = "$Root\seed$Seed-start.o1602"
if ($Resume) { $load = (Get-ChildItem "$rec\*.o1602" | Sort-Object Name | Select-Object -Last 1).FullName }
if (-not $load -or -not (Test-Path $load)) { throw "nothing to load for seed $Seed" }
New-Item -ItemType Directory $backup | Out-Null
foreach ($f in "lastgame.o1602", "slots.cfg") { if (Test-Path "$saves\$f") { Copy-Item "$saves\$f" $backup } }
$script:seen = if (Test-Path $last) { (Get-Item $last).LastWriteTimeUtc } else { [datetime]::MinValue }
function Save-Copy {
    if (-not (Test-Path $last)) { return }
    $t = (Get-Item $last).LastWriteTimeUtc
    if ($t -eq $script:seen) { return }
    try { Copy-Item $last "$rec\$($t.ToString('yyyyMMdd-HHmmss')).o1602"; $script:seen = $t } catch { Write-Warning $_ }
}
try {
    $game = Start-Process $exe -ArgumentList (@("--load", "`"$load`"") + $GameArgs) -PassThru; $null = $game.Handle  # keeps ExitCode readable
    while (-not $game.HasExited) { Start-Sleep -Seconds 1; Save-Copy }
    Save-Copy
} finally {
    if ($game -and -not $game.HasExited) { Write-Warning "The game still runs; your last game stays in $backup." }
    else {
        foreach ($f in "lastgame.o1602", "slots.cfg") {
            if (Test-Path "$backup\$f") { Copy-Item "$backup\$f" $saves -Force } elseif (Test-Path "$saves\$f") { Remove-Item "$saves\$f" }
        }
        Remove-Item -Recurse $backup
    }
}
if ($game.ExitCode) { Write-Warning "open1602 ended with exit code $($game.ExitCode)" }
"kept $((Get-ChildItem "$rec\*.o1602").Count) saves in $rec"
