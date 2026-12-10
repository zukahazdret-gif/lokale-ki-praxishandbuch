# Befehle zu Kapitel 19 „Ein KI-Server für Familie, Büro oder Team“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Open WebUI im Heimnetz öffnen

```powershell
docker run -d -p 3000:8080 `
  --add-host=host.docker.internal:host-gateway `
  -v open-webui:/app/backend/data `
  -e WEBUI_SECRET_KEY=$key `
  --name open-webui --restart always `
  ghcr.io/open-webui/open-webui:main
```

## Die Adresse des Servers finden

```powershell
ipconfig
```

```bash
hostname -I
```

## Autostart: nach dem Neustart wieder da

```bash
sudo systemctl enable ollama
sudo systemctl status ollama
```

```powershell
docker inspect open-webui |
  Select-String RestartPolicy -Context 0,1
```

## Ollama selbst ins Heimnetz

```bash
launchctl setenv OLLAMA_HOST "0.0.0.0:11434"
```

## Wenn mehrere gleichzeitig fragen

```powershell
$env:OLLAMA_HOST = "127.0.0.1:11530"
$env:OLLAMA_NUM_PARALLEL = "3"
ollama serve
```

```powershell
$env:OLLAMA_HOST = "127.0.0.1:11530"
ollama run qwen3.5:0.8b --think=false `
  "Erkläre in drei Sätzen, was ein Router ist."
```
