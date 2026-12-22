param([int]$Arm)
while (-not (Test-Path "C:\tmp\industrialist-final\runs\s17-m600-p0-i$Arm.meta")) { Start-Sleep 5 }
foreach ($p in 300,600,900) { & C:\tmp\industrialist-final\run.ps1 -Arm $Arm -Phase $p }
