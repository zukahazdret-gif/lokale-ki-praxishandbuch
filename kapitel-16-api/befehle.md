# Befehle zu Kapitel 16 „Die API: lokale KI in eigenen Programmen“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Ein Server, drei Schnittstellen

```powershell
Invoke-RestMethod http://localhost:11434/api/version
```

```bash
curl http://localhost:11434/api/version
```

## Die erste Anfrage: generate und chat

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "qwen3.5:4b",
  "prompt": "Nenne drei Kantone der Schweiz.",
  "think": false,
  "stream": false
}'
```

```bash
curl http://localhost:11434/api/chat -d '{
  "model": "qwen3.5:4b",
  "stream": false,
  "think": false,
  "messages": [
    {"role": "system",
     "content": "Du antwortest knapp auf Deutsch."},
    {"role": "user",
     "content": "Was ist Skonto? Ein Satz."}
  ],
  "options": {"temperature": 0}
}'
```

```powershell
$body = @{
  model    = "qwen3.5:4b"
  stream   = $false
  think    = $false
  messages = @(
    @{ role = "user"
       content = "Erkläre Vorsteuer in einem Satz." }
  )
} | ConvertTo-Json -Depth 5

$antwort = Invoke-RestMethod -Method Post `
  -Uri "http://localhost:11434/api/chat" `
  -ContentType "application/json; charset=utf-8" `
  -Body $body

$antwort.message.content
```

## Antworten als Strom

```bash
curl http://localhost:11434/api/chat -d '{
  "model": "qwen3.5:4b",
  "think": false,
  "messages": [
    {"role": "user",
     "content": "Nenne drei Farben, nur die Namen."}
  ]
}'
```

## Python mit der Bibliothek ollama

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install ollama
.\venv\Scripts\python.exe mein_skript.py
```

## Einstellungen pro Anfrage

```bash
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:3b",
  "keep_alive": "10m"
}'
curl http://localhost:11434/api/ps
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:3b",
  "keep_alive": 0
}'
```

## Die Anthropic-kompatible Schnittstelle

```bash
curl http://localhost:11434/v1/messages \
  -H "Content-Type: application/json" \
  -H "x-api-key: ollama" \
  -H "anthropic-version: 2023-06-01" \
  -d '{
  "model": "qwen3.5:4b",
  "max_tokens": 2000,
  "messages": [
    {"role": "user",
     "content": "Antworte nur mit dem Wort: bereit"}
  ]
}'
```
