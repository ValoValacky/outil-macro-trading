# Remise en route MT5 : dimanche 13/12/2026 23h00 (Paris)
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$startup = "$env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup"
Copy-Item "$base\terminal64.exe - Raccourci.lnk" $startup -Force
Enable-ScheduledTask -TaskName 'Robot Executant (observation)' | Out-Null
Enable-ScheduledTask -TaskName 'Archive Historique MT5 Quotidienne' | Out-Null
if (-not (Get-Process terminal64 -ErrorAction SilentlyContinue)) { Start-Process 'C:\Program Files\FTMO Global Markets MT5 Terminal\terminal64.exe' }
"$(Get-Date -Format s) MT5 remis en route" | Out-File "$base\reactivation.log" -Append -Encoding utf8
