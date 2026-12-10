import json
from ollama import chat

text = """Malerbetrieb Huber GmbH, 4020 Linz
Rechnung Nr. 2026-117 vom 03.12.2026
Malerarbeiten Büro, 2 Räume      1.250,00 EUR
zzgl. 20 % USt.                    250,00 EUR
Gesamtbetrag                     1.500,00 EUR"""

antwort = chat(
    model="qwen3.5:4b",
    messages=[{"role": "user",
               "content": "Gib als JSON aus: lieferant, "
                          "rechnungsnummer, "
                          "betrag_brutto.\n" + text}],
    think=False,
    options={"temperature": 0},
)
print(antwort.message.content)
try:
    print(json.loads(antwort.message.content))
except json.JSONDecodeError as fehler:
    print("Kein gültiges JSON:", fehler)
