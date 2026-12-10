# Befehle zu Kapitel 9 „Weitere Programme im Überblick“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## llama.cpp: der Motor unter der Haube

```powershell
irm https://llama.app/install.ps1 | iex
```

```bash
curl -LsSf https://llama.app/install.sh | sh
```

```bash
llama serve -hf ggml-org/Qwen3.5-0.8B-GGUF
```

```powershell
llama-server.exe -m models\7B\ggml-model.gguf -c 2048
```
