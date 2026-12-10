# Befehle zu Kapitel 14 „Bilder erzeugen auf dem eigenen Rechner“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch. Die Skripte und Dateien des Kapitels liegen daneben in diesem Ordner.

## ComfyUI installieren

```powershell
cd $HOME
git clone https://github.com/Comfy-Org/ComfyUI.git
cd ComfyUI
git checkout v0.47.0
python -m venv venv
$py = ".\venv\Scripts\python.exe"
```

```powershell
& $py -m pip install torch torchvision torchaudio `
  --index-url https://download.pytorch.org/whl/cu130
& $py -m pip install -r requirements.txt
& $py -c "import torch as t; print(t.__version__)"
& $py -c "import torch as t; print(t.cuda.is_available())"
```

## Die Modelle laden

```powershell
$hf = "https://huggingface.co"
$k = "$hf/Comfy-Org/Flux-2-Klein-4B/resolve/main"
$s = "$k/split_files"
$b = "$hf/black-forest-labs/FLUX.2-klein-4b-fp8"
cd models\vae
curl.exe -L -O "$s/vae/flux2-vae.safetensors"
cd ..\text_encoders
curl.exe -L -O "$s/text_encoders/qwen_3_4b.safetensors"
cd ..\diffusion_models
$f = "flux-2-klein-4b-fp8.safetensors"
curl.exe -L -O "$b/resolve/main/$f"
cd ..\..
```

## Das erste Bild in der Oberfläche

```powershell
& $py main.py
```

## Bilder per Skript

```powershell
python bild.py "Ein Korb mit Äpfeln, Morgenlicht, Foto"
python bild.py "Ein Korb mit Äpfeln, Morgenlicht, Foto" 7
```
