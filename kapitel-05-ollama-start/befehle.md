# Befehle zu Kapitel 5 „Ollama installieren und das erste Modell starten“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Was dein Rechner mitbringen muss

```powershell
nvidia-smi --query-gpu=name,driver_version --format=csv
```

## Installation unter Windows

```powershell
.\OllamaSetup.exe /DIR="D:\Ollama"
```

```powershell
irm https://ollama.com/install.ps1 | iex
```

## Prüfen, ob alles läuft

```powershell
ollama --version
```

```powershell
curl.exe -s http://127.0.0.1:11434
```

```powershell
irm http://127.0.0.1:11434/api/version
```

## Installation unter macOS und Linux

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

```bash
ollama --version
curl http://127.0.0.1:11434
```

## Das erste Modell herunterladen

```powershell
ollama pull qwen3.5:4b
```

## Das erste Gespräch

```powershell
ollama run qwen3.5:4b `
  "Erkläre in zwei Sätzen, was ein Sprachmodell ist."
```

```powershell
ollama run qwen3.5:4b
```

## Rechnet die Grafikkarte mit?

```powershell
Select-String -Pattern "inference compute" `
  -Path "$env:LOCALAPPDATA\Ollama\server.log"
```

```powershell
nvidia-smi --query-compute-apps=pid,process_name `
  --format=csv
```

## Modelle aus dem Speicher nehmen und löschen

```powershell
ollama stop llama3.2:3b
ollama ps
```

```powershell
ollama cp llama3.2:3b buchtest-kopie
```

```powershell
ollama rm buchtest-kopie
```

## Wenn es nicht klappt

```powershell
curl.exe -s -m 5 http://[::1]:11434/api/version
$LASTEXITCODE
```
