# Befehle zu Kapitel 26 „Projekt 3: Belege und Rechnungen automatisch auslesen“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Was du brauchst

```powershell
$env:Path = "C:\poppler-26.09.0\Library\bin;" + $env:Path
```

```powershell
pdftotext -v
```

## Speichern und starten

```powershell
python belege.py belege
```
