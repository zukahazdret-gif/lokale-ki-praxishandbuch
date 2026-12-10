# Befehle zu Kapitel 15 „Programmieren mit lokalen Modellen“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Kontext: die wichtigste Einstellung

```bash
OLLAMA_CONTEXT_LENGTH=64000 ollama serve
```

## Der bequeme Weg: ollama launch

```bash
ollama launch claude --model qwen3.5:4b
ollama launch codex --config
ollama launch codex --restore
```

## Codex mit lokalem Modell: der Test

```bash
npm install -g @openai/codex
```

```bash
codex exec --oss --local-provider ollama \
  -m qwen3.5:4b --skip-git-repo-check \
  -s workspace-write -c 'windows.sandbox="unelevated"' \
  -c 'web_search="disabled"' \
  "Schreibe in der Datei iban.py eine Funktion ..."
```

## Claude Code mit Ollama oder LM Studio

```bash
export ANTHROPIC_AUTH_TOKEN=ollama
export ANTHROPIC_API_KEY=""
export ANTHROPIC_BASE_URL=http://localhost:11434
claude --model qwen3.5:4b
```
