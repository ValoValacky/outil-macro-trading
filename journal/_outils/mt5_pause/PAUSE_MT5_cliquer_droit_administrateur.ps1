# A lancer UNE SEULE FOIS : clic droit sur ce fichier > "Exécuter avec PowerShell" (en administrateur)
# Effet : le robot et l'archive ne rouvrent plus MT5 ; tout revient dimanche 13/12/2026 à 23h00 (Paris).
$ErrorActionPreference = 'Stop'
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
Disable-ScheduledTask -TaskName 'Robot Executant (observation)' | Out-Null
Disable-ScheduledTask -TaskName 'Archive Historique MT5 Quotidienne' | Out-Null
# la tâche de dimanche doit pouvoir réactiver les deux tâches ci-dessus : droits administrateur
$act = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$base\reactiver_mt5_dimanche.ps1`""
$trg = New-ScheduledTaskTrigger -Once -At ([datetime]'2026-12-13 23:00:00')
$set = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
$pri = New-ScheduledTaskPrincipal -UserId 'Tina' -LogonType Interactive -RunLevel Highest
Register-ScheduledTask -TaskName 'Remettre MT5 dimanche 23h' -Action $act -Trigger $trg -Settings $set -Principal $pri -Force | Out-Null
Get-ScheduledTask -TaskName 'Robot Executant (observation)','Archive Historique MT5 Quotidienne','Remettre MT5 dimanche 23h' |
  ForEach-Object { '{0} : {1}' -f $_.TaskName, $_.State }
Write-Host "`nTerminé. Tu peux fermer cette fenêtre."
Read-Host "Appuie sur Entrée"
