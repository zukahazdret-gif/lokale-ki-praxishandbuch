# Befehle zu Kapitel 20 „Sicherheit“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Schritt 1: die Adresse ansehen

```powershell
netstat -ano | findstr :11434
```

```powershell
Get-NetTCPConnection -LocalPort 11434 -State Listen |
  Select-Object LocalAddress, LocalPort, OwningProcess
```

```bash
# macOS
grep "Listening on" ~/.ollama/logs/server.log
# Linux mit systemd
journalctl -u ollama --no-pager | grep "Listening on"
```

```powershell
$log = "$env:LOCALAPPDATA\Ollama\server*.log"
Select-String -Path $log -Pattern "Listening on" `
  -CaseSensitive | Select-Object -Last 1 |
  ForEach-Object { $_.Line }
```

## Prüfung des Host-Namens

```powershell
curl.exe -s -i -H "Host: angreifer.example" `
  http://127.0.0.1:11434/api/version
```

## Prüfung der Herkunft im Browser

```powershell
curl.exe -s -i -H "Origin: https://fremde.example" `
  http://127.0.0.1:11434/api/version
```

## Updates und bekannte Lücken 2025 und 2026

```powershell
ollama -v
```

## Modelle aus fremden Quellen

```powershell
ollama show llama3.2:3b --license
```
