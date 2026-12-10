# Befehle zu Kapitel 7 „LM Studio: KI mit Oberfläche“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Installation

```powershell
lms ls
```

## Ein Modell finden und herunterladen

```powershell
lms get qwen/qwen3.5-4b@q4_k_m
```

## Passt das Modell? Speicher schätzen

```powershell
lms load --estimate-only qwen/qwen3.5-4b
```

```powershell
lms load --estimate-only qwen/qwen3.5-4b `
  --context-length 32768
```

## Laden: GPU Offload und Kontext

```powershell
lms load qwen/qwen3.5-4b
```

## Chatten in der App und im Terminal

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8
lms chat qwen/qwen3.5-4b --reasoning off `
  -p "Nenne drei Vorteile eines Kassenbuchs."
```

## Der lokale Server

```powershell
lms server start
```

```powershell
curl.exe http://127.0.0.1:1234/v1/models
```

```powershell
$body = @{
  model = "qwen/qwen3.5-4b"
  reasoning_effort = "none"
  messages = @(
    @{ role = "user"
       content = "Was ist eine Rechnungsnummer? Ein Satz." }
  )
} | ConvertTo-Json -Depth 5
$antwort = Invoke-RestMethod -Method Post `
  -Uri http://127.0.0.1:1234/v1/chat/completions `
  -ContentType "application/json; charset=utf-8" `
  -Body ([Text.Encoding]::UTF8.GetBytes($body))
$antwort.choices[0].message.content
```

```bash
curl http://localhost:1234/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen/qwen3.5-4b",
       "reasoning_effort": "none",
       "messages": [{"role": "user",
       "content":
       "Was ist eine Rechnungsnummer? Ein Satz."}]}'
```

## Mitlesen mit `lms log stream`

```powershell
lms log stream
```
