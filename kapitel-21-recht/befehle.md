# Befehle zu Kapitel 21 „Datenschutz, Berufsgeheimnis und EU-KI-Verordnung“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Ist dein lokales System wirklich lokal?

```powershell
$log = "$env:LOCALAPPDATA\Ollama\server.log"
Select-String -Path $log -Pattern "cloud disabled" |
  Select-Object -Last 1 | ForEach-Object { $_.Line }
```

```bash
# macOS
grep "cloud disabled" ~/.ollama/logs/server.log
# Linux mit systemd
journalctl -u ollama --no-pager | grep "cloud disabled"
```
