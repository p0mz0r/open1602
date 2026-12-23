param([string]$Phases)
foreach ($p in $Phases.Split(',')) { & C:\tmp\surplus-fix\run.ps1 -Arm 0 -Phase ([int]$p) }
