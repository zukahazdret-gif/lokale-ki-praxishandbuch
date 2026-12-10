# Befehle zu Kapitel 8 „Open WebUI: dein eigenes ChatGPT“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Installation mit Docker

```powershell
$b = New-Object byte[] 32
$z = [Security.Cryptography.RandomNumberGenerator]
$z::Create().GetBytes($b)
$key = -join ($b | ForEach-Object { $_.ToString("x2") })
$key.Length
```

```bash
key=$(openssl rand -hex 32)
echo "$key"
```

```powershell
docker run -d -p 127.0.0.1:3000:8080 `
  --add-host=host.docker.internal:host-gateway `
  -v open-webui:/app/backend/data `
  -e WEBUI_SECRET_KEY=$key `
  --name open-webui --restart always `
  ghcr.io/open-webui/open-webui:main
```

```bash
docker run -d -p 127.0.0.1:3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data \
  -e WEBUI_SECRET_KEY=$key \
  --name open-webui --restart always \
  ghcr.io/open-webui/open-webui:main
```

```powershell
curl.exe http://127.0.0.1:3000/health
curl.exe http://127.0.0.1:3000/api/version
```

## Ohne Docker: pip oder uv

```powershell
python -m pip install open-webui
open-webui serve
```

```powershell
$env:DATA_DIR="C:\open-webui\data"
uvx --python 3.12 open-webui@latest serve
```

## Sichern und aktualisieren

```powershell
docker run --rm -v open-webui:/data:ro `
  -v "${PWD}:/backup" --entrypoint tar `
  ghcr.io/open-webui/open-webui:main `
  czf /backup/openwebui-sicherung.tar.gz /data
```

```powershell
docker rm -f open-webui
docker pull ghcr.io/open-webui/open-webui:main
```
