# Befehle zu Kapitel 12 „Mit eigenen Dokumenten arbeiten (RAG)“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Welches Embedding-Modell für deutsche Texte?

```powershell
ollama pull bge-m3
```

## Ein eigenes RAG mit Python

```powershell
python rag.py index
python rag.py Ist ein Holzkohlegrill `
  auf der Terrasse erlaubt?
```

```powershell
pdftotext -enc UTF-8 reisekostenrichtlinie.pdf
```
