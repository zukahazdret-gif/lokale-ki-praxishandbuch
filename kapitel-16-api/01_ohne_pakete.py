import json
import urllib.request

URL = "http://127.0.0.1:11434/api/chat"

daten = {
    "model": "qwen3.5:4b",
    "stream": False,
    "think": False,
    "messages": [
        {"role": "system",
         "content": "Du schreibst kurz und höflich."},
        {"role": "user",
         "content": "Betreffzeile für eine freundliche "
                    "Zahlungserinnerung, bitte."},
    ],
    "options": {"temperature": 0.3},
}

anfrage = urllib.request.Request(
    URL,
    data=json.dumps(daten).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)
with urllib.request.urlopen(anfrage) as antwort:
    ergebnis = json.load(antwort)

print(ergebnis["message"]["content"])
print("Tokens Antwort:", ergebnis["eval_count"])
