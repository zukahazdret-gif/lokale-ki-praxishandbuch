import base64
import json
import sys
import urllib.request

URL = "http://127.0.0.1:11434/api/chat"
with open(sys.argv[1], "rb") as f:
    bild = base64.b64encode(f.read()).decode("ascii")
daten = {
    "model": "qwen3.5:4b",
    "messages": [{"role": "user",
                  "content": sys.argv[2],
                  "images": [bild]}],
    "stream": False,
    "think": False,
    "options": {"temperature": 0, "num_ctx": 8192},
}
anfrage = urllib.request.Request(
    URL, data=json.dumps(daten).encode("utf-8"),
    headers={"Content-Type": "application/json"})
with urllib.request.urlopen(anfrage) as antwort:
    print(json.load(antwort)["message"]["content"])
