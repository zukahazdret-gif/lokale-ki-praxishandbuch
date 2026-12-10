# Befehle zu Kapitel 13 „Bilder verstehen, Sprache hören und sprechen“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Welche Modelle sehen können

```powershell
ollama pull glm-ocr:q8_0
ollama show glm-ocr:q8_0
```

## Das erste Bild im Terminal

```powershell
cd $HOME\Desktop
ollama run qwen3.5:4b --think=false `
  "Was steht auf diesem Kassenbon? ./kassenbon.png"
```

## Bilder über die API

```powershell
python bild_frage.py rechnung.png "Wie hoch ist das Total?"
```

## Texterkennung mit glm-ocr

```powershell
ollama run glm-ocr:q8_0 "Text Recognition: ./kassenbon.png"
```

## Sprache abschreiben mit Whisper

```powershell
cd C:\whisper\Release
$hf = "https://huggingface.co/ggerganov/whisper.cpp"
$m = "ggml-large-v3-turbo-q5_0.bin"
curl.exe -L -o $m "$hf/resolve/main/$m"
```

```powershell
.\whisper-cli.exe -m ggml-large-v3-turbo-q5_0.bin `
  -f sitzung.wav -l de -otxt
```

```powershell
ffmpeg -i aufnahme.m4a -ar 16000 -ac 1 sitzung.wav
```

## Ton über Ollama: gemma4 hört mit

```powershell
curl.exe http://127.0.0.1:11434/v1/audio/transcriptions `
  -F "file=@sitzung.wav" -F "model=gemma4:e4b" `
  -F "language=de"
```

## Vorlesen lassen mit Piper

```powershell
python -m venv piper-env
.\piper-env\Scripts\python.exe -m pip install piper-tts
.\piper-env\Scripts\python.exe -m `
  piper_tts.download_voices de_DE-thorsten-medium
```

```powershell
.\piper-env\Scripts\python.exe -m piper_tts `
  -m de_DE-thorsten-medium -f hallo.wav `
  -- "Guten Morgen, die Sitzung beginnt um neun Uhr."
```
