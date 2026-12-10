# Befehle zu Kapitel 23 „Modelle anpassen: Feintuning und LoRA“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## Einen LoRA-Adapter selbst trainieren

```powershell
mkdir $HOME\lora-test
cd $HOME\lora-test
python -m venv venv
$py = ".\venv\Scripts\python.exe"
& $py -m pip install torch transformers peft `
  accelerate safetensors sentencepiece gguf protobuf
& $py -c "import torch as t; print(t.__version__)"
$env:HF_HOME = "$PWD\hf-home"
```

```powershell
& $py lora_training.py
```

## Der Adapter und Ollama

```powershell
tar -xf llama.cpp-b12973.zip
& $py llama.cpp-b12973\convert_hf_to_gguf.py `
  eingebacken --outtype q8_0 `
  --outfile kap23-q8_0.gguf
```

```powershell
ollama create kap23-test -f Modelfile
ollama show kap23-test
ollama run kap23-test --think=false `
  "Seit heute kein Warmwasser mehr. Gruss Eva Imhof"
```

## Aufräumen

```powershell
ollama rm kap23-test
cd $HOME
Remove-Item -Recurse -Force $HOME\lora-test
```
