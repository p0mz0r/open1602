# Slice A mechanism run: serial, logged, 120 game minutes per run. Settler then Industrialist per phase.
$env:PATH = "C:\tmp\open1602-toolchain\llvm-mingw-20261202-ucrt-x86_64\bin;$env:PATH"
$env:ANNO1602_DIR = 'D:\GAMES\ANNO1602'
$env:O1602_AI_LOG = '1'
Set-Location C:\tmp\slice-a\runs
foreach ($phase in 0, 300) {
    foreach ($arm in 'settler', 'industrialist') {
        $stem = "$arm-p$phase"
        "start $stem $(Get-Date -Format o)" | Add-Content wall.txt
        cmd /c "C:\tmp\slice-a\bin\o1602-tool.exe bench $arm.o1602 --minutes 120 --period 5 --per-player --ai-phase $phase --out $stem-end.o1602 > $stem.txt 2> $stem.err"
        "end $stem rc=$LASTEXITCODE $(Get-Date -Format o)" | Add-Content wall.txt
    }
}
"done $(Get-Date -Format o)" | Add-Content wall.txt
