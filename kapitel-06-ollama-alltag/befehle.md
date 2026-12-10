# Befehle zu Kapitel 6 „Ollama im Alltag“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Der Steckbrief eines Modells: `ollama show`

```powershell
ollama show qwen3.5:4b
```

## Mehr aus `ollama run` herausholen

```powershell
ollama run qwen3.5:4b --think=false `
  "Nenne drei Vorteile lokaler KI in Stichpunkten."
```

```powershell
ollama run qwen3.5:4b --think=false --format json `
  "Gib Firma und Ort als JSON aus: Bäckerei Huber in Graz"
```

## Texte aus einer Datei übergeben

```powershell
Get-Content -Raw -Encoding UTF8 .\notiz.txt |
  ollama run llama3.2:3b `
  "Wiederhole den Text wörtlich, ohne Zusatz."
```

```powershell
$OutputEncoding = [Text.Encoding]::UTF8
```

```powershell
$text = Get-Content -Raw -Encoding UTF8 .\protokoll.txt
ollama run qwen3.5:4b --think=false `
  "Fasse in einem Satz zusammen: $text"
```

## Umgebungsvariablen: Einstellungen für den Server

```powershell
Get-Content "$env:LOCALAPPDATA\Ollama\server.log" `
  -TotalCount 1
```

```bash
launchctl setenv OLLAMA_CONTEXT_LENGTH "8192"
```

```powershell
$env:OLLAMA_HOST = "127.0.0.1:11500"
$env:OLLAMA_CONTEXT_LENGTH = "8192"
$env:OLLAMA_NO_CLOUD = "1"
ollama serve
```

```powershell
$env:OLLAMA_HOST = "127.0.0.1:11500"
ollama run llama3.2:3b --keepalive 30m `
  "Antworte nur mit: Bereit."
ollama ps
```

## Wo die Modelle liegen und wie du sie umziehst

```powershell
(Get-ChildItem "$env:USERPROFILE\.ollama\models" -Recurse |
  Measure-Object Length -Sum).Sum / 1GB
```

## Modelle von Hugging Face einbinden

```powershell
ollama create buchtest-gguf -f Modelfile
```
