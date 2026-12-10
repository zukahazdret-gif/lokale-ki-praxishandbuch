from ollama import chat
from pydantic import BaseModel

class Rechnung(BaseModel):
    lieferant: str
    rechnungsnummer: str
    datum: str
    betrag_netto: float
    ust_satz: float
    betrag_brutto: float

text = """Malerbetrieb Huber GmbH, 4020 Linz
Rechnung Nr. 2026-117 vom 03.12.2026
Malerarbeiten Büro, 2 Räume      1.250,00 EUR
zzgl. 20 % USt.                    250,00 EUR
Gesamtbetrag                     1.500,00 EUR"""

antwort = chat(
    model="qwen3.5:4b",
    messages=[{"role": "user",
               "content": "Lies die Rechnung aus:\n"
                          + text}],
    format=Rechnung.model_json_schema(),
    think=False,
    options={"temperature": 0},
)
print(antwort.message.content)
r = Rechnung.model_validate_json(antwort.message.content)
soll = round(r.betrag_netto * (1 + r.ust_satz / 100), 2)
print("Brutto = Netto + USt:", soll == r.betrag_brutto)
