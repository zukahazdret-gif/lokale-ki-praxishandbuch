import json, sys, time, urllib.request

URL = "http://127.0.0.1:8188"
DATEI = "flux2_klein_api.json"

def hole(pfad):
    with urllib.request.urlopen(URL + pfad) as r:
        return json.load(r)

wf = json.load(open(DATEI, encoding="utf-8"))
text = sys.argv[1]
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 42
for knoten in wf.values():
    art = knoten["class_type"]
    if art == "PrimitiveStringMultiline":
        knoten["inputs"]["value"] = text
    if art == "RandomNoise":
        knoten["inputs"]["noise_seed"] = seed

daten = json.dumps({"prompt": wf}).encode()
anfrage = urllib.request.Request(
    URL + "/prompt", data=daten,
    headers={"Content-Type": "application/json"})
with urllib.request.urlopen(anfrage) as r:
    pid = json.load(r)["prompt_id"]

while True:
    h = hole("/history/" + pid)
    if pid in h:
        st = h[pid]["status"]
        if st["status_str"] == "error":
            sys.exit("Fehler, siehe ComfyUI-Fenster")
        if st["completed"]:
            break
    time.sleep(1)

for aus in h[pid]["outputs"].values():
    for bild in aus.get("images", []):
        print("output/" + bild["filename"])
