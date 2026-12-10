# Befehle zu Kapitel 4 „Das passende Modell finden“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Die Lizenz selbst prüfen

```powershell
ollama show --license qwen2.5:3b |
  Select-String "commercial"
```

```bash
ollama show --license qwen2.5:3b | grep -i commercial
```
