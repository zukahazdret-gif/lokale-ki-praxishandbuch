# Befehle zu Kapitel 25 „Projekt 2: Offline-Protokoll und Übersetzer“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Was am Ende herauskommt

```powershell
python protokoll.py sitzung.wav en fr
```

## Am PC mit FFmpeg

```powershell
ffmpeg -hide_banner -list_devices true -f dshow -i dummy
```

```powershell
$mic = "NAME DEINES MIKROFONS AUS DER GERÄTELISTE"
ffmpeg -f dshow -i audio="$mic" sitzung.wav
```

## Starten

```powershell
python protokoll.py sitzung.wav en fr
```
