# Befehle zu Kapitel 3 „Die richtige Hardware“

Alle Befehle des Kapitels in der Reihenfolge des Buches, zum Kopieren statt Abtippen. Was sie tun, was du vorher brauchst und was sie ausgeben, steht im Buch.

## Den eigenen Rechner prüfen

```powershell
nvidia-smi --query-gpu=name,memory.total --format=csv
```

```powershell
$cs = Get-CimInstance Win32_ComputerSystem
$cs.TotalPhysicalMemory / 1GB
```

## Strom

```powershell
nvidia-smi --query-gpu=power.draw --format=csv
```
