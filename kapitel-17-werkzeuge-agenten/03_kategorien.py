from typing import Literal
from ollama import chat
from pydantic import BaseModel

class Einordnung(BaseModel):
    kategorie: Literal["Reklamation", "Rechnung",
                       "Termin", "Sonstiges"]

MAILS = [  # (Text, erwartete Kategorie)
    ("Der gelieferte Stuhl hat einen Riss in der Lehne.",
     "Reklamation"),
    ("Anbei unsere Rechnung 4711, zahlbar bis 31.12.",
     "Rechnung"),
    ("Passt Ihnen Dienstag um 10 Uhr für ein Treffen?",
     "Termin"),
    ("Die Lampe flackert seit der Lieferung, bitte Ersatz.",
     "Reklamation"),
    ("Wir haben unsere Bankverbindung geändert.",
     "Sonstiges"),
    ("Können wir das Gespräch auf Donnerstag verschieben?",
     "Termin"),
    ("Mahnung: Rechnung 2026-117 ist seit "
     "10 Tagen fällig.", "Rechnung"),
]

for modell in ("llama3.2:3b", "qwen3.5:4b"):
    treffer = 0
    for text, soll in MAILS:
        frage = "Ordne die Mail ein: " + text
        a = chat(model=modell,
                 format=Einordnung.model_json_schema(),
                 think=False if "qwen" in modell else None,
                 options={"temperature": 0},
                 messages=[{"role": "user",
                            "content": frage}])
        ist = Einordnung.model_validate_json(
            a.message.content).kategorie
        treffer += ist == soll
        if ist != soll:
            print(f"  {modell}: {text[:40]!r} -> {ist} "
                  f"(erwartet {soll})")
    print(f"{modell}: {treffer} von {len(MAILS)} richtig")
