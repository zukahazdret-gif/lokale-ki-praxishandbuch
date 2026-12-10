# Befehle zu Kapitel 22 „Leistung messen und verbessern“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Messen mit `--verbose`

```powershell
ollama stop qwen3.5:4b
ollama run qwen3.5:4b --verbose --think=false "Sag Hallo."
```

## Was im Speicher liegt: `ollama ps` und `nvidia-smi`

```powershell
nvidia-smi --query-gpu=memory.used --format=csv
```

```powershell
Select-String -Pattern "offloaded" `
  -Path "$env:LOCALAPPDATA\Ollama\server.log" |
  Select-Object -Last 1
```

## Flash Attention und KV-Cache

```powershell
$env:OLLAMA_HOST = "127.0.0.1:11530"
$env:OLLAMA_FLASH_ATTENTION = "1"
$env:OLLAMA_KV_CACHE_TYPE = "q8_0"
ollama serve
```

```bash
OLLAMA_HOST=127.0.0.1:11530 \
OLLAMA_FLASH_ATTENTION=1 \
OLLAMA_KV_CACHE_TYPE=q8_0 ollama serve
```
