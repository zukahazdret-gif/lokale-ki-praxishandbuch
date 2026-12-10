# Schickt die 18 Testnachrichten an ein Ollama-Modell und zaehlt, was stimmt.
# Aufruf: python bewerten.py MODELL KENNUNG [--system]
# Liest test.jsonl im aktuellen Ordner, schreibt nach ergebnisse/.
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

BASIS = Path.cwd()
URL = "http://127.0.0.1:11434/api/chat"
modell, kennung = sys.argv[1], sys.argv[2]
mit_system = "--system" in sys.argv

SYSTEM = """Du beantwortest Kundenanfragen für die Firma Rohr & Rinne GmbH (Sanitär und Heizung, Aarau).
Antworte immer genau in diesem Format, ohne Markdown und ohne weitere Zeilen:
Kategorie: <Notfall, Termin, Offerte, Rechnung oder Reklamation>
Dringlichkeit: <hoch, normal oder tief>
Antwort: Guten Tag <Frau oder Herr> <Nachname>, vielen Dank für Ihre Nachricht. <zwei feste Sätze>
Freundliche Grüsse
Ihr Kundendienst von Rohr & Rinne

Regeln:
- Notfall: Wasser tritt aus, ein Rohr ist gebrochen, Heizung oder Warmwasser ist ganz ausgefallen. Dringlichkeit hoch.
- Reklamation: eine Arbeit von Rohr & Rinne ist mangelhaft. Dringlichkeit normal.
- Termin: Wartung, Service oder Kontrolle vereinbaren, verschieben oder absagen. Dringlichkeit normal.
- Offerte: Preisanfrage für neue Arbeiten. Dringlichkeit tief.
- Rechnung: Fragen zu Rechnung, Zahlung oder Mahnung. Dringlichkeit tief.
- Den Nachnamen und Frau oder Herr nimmst du aus der Unterschrift der Nachricht.
- Schreibe "Grüsse" mit ss, wie in der Schweiz.

Die zwei festen Sätze je Kategorie:
- Notfall: Unser Pikettdienst ruft Sie innerhalb von 30 Minuten zurück. Bitte schliessen Sie bei Wasseraustritt sofort den Haupthahn.
- Termin: Wir haben Ihre Anfrage für <Anliegen> erfasst. Unsere Disposition schlägt Ihnen bis morgen um 12 Uhr zwei Termine vor.
- Offerte: Gerne erstellen wir Ihnen eine Offerte für <Anliegen>. Dafür besichtigt unser Projektleiter Ihre Liegenschaft kostenlos.
- Rechnung: Wir prüfen Ihre Frage zur Rechnung <Nummer> und melden uns innerhalb von drei Arbeitstagen. Bis zur Klärung ist die Zahlungsfrist aufgehoben.
- Reklamation: Es tut uns leid, dass <Problem> nicht in Ordnung ist. Wir beheben den Mangel kostenlos und melden uns heute noch für einen Termin.

Beispiel:
Nachricht: "Unsere Heizung geht nicht mehr. Gruss Anna Meier"
Kategorie: Notfall
Dringlichkeit: hoch
Antwort: Guten Tag Frau Meier, vielen Dank für Ihre Nachricht. Unser Pikettdienst ruft Sie innerhalb von 30 Minuten zurück. Bitte schliessen Sie bei Wasseraustritt sofort den Haupthahn.
Freundliche Grüsse
Ihr Kundendienst von Rohr & Rinne"""

DRING = {"Notfall": "hoch", "Reklamation": "normal", "Termin": "normal",
         "Offerte": "tief", "Rechnung": "tief"}
KERN = {"Notfall": "Pikettdienst ruft Sie innerhalb von 30 Minuten zurück",
        "Termin": "schlägt Ihnen bis morgen um 12 Uhr zwei Termine vor",
        "Offerte": "besichtigt unser Projektleiter Ihre Liegenschaft kostenlos",
        "Rechnung": "melden uns innerhalb von drei Arbeitstagen",
        "Reklamation": "Wir beheben den Mangel kostenlos"}
SIGN = "Freundliche Grüsse\nIhr Kundendienst von Rohr & Rinne"

def frage(text):
    msgs = ([{"role": "system", "content": SYSTEM}] if mit_system else [])
    msgs.append({"role": "user", "content": text})
    daten = {"model": modell, "messages": msgs, "stream": False, "think": False,
             "options": {"temperature": 0, "num_ctx": 4096, "seed": 1}}
    req = urllib.request.Request(URL, data=json.dumps(daten).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)

def pruefen(antwort, t):
    a = antwort.strip()
    zeilen = [z.rstrip() for z in a.split("\n")]
    form = (len(zeilen) == 5
            and re.fullmatch(r"Kategorie: (Notfall|Termin|Offerte|Rechnung|Reklamation)", zeilen[0]) is not None
            and re.fullmatch(r"Dringlichkeit: (hoch|normal|tief)", zeilen[1]) is not None
            and zeilen[2].startswith("Antwort: ")
            and zeilen[3] == "Freundliche Grüsse"
            and zeilen[4] == "Ihr Kundendienst von Rohr & Rinne")
    k = re.search(r"Kategorie:\s*\**\s*([A-Za-zäöü]+)", a)
    d = re.search(r"Dringlichkeit:\s*\**\s*([A-Za-zäöü]+)", a)
    return {
        "format": form,
        "kategorie": bool(k and k.group(1) == t["kategorie"]),
        "dringlichkeit": bool(d and d.group(1) == DRING[t["kategorie"]]),
        "anrede": f"Guten Tag {t['anrede']}" in a,
        "kernsatz": KERN[t["kategorie"]] in a,
        "signatur": a.endswith(SIGN),
    }

tests = [json.loads(z) for z in open(BASIS / "test.jsonl", encoding="utf-8")]
ergebnisse = []
summe = {}
t0 = time.time()
for t in tests:
    r = frage(t["nachricht"])
    antwort = r["message"]["content"]
    p = pruefen(antwort, t)
    p["alles"] = all(p.values())
    for k, v in p.items():
        summe[k] = summe.get(k, 0) + int(v)
    ergebnisse.append({"id": t["id"], "antwort": antwort, "pruefung": p,
                       "eval_count": r.get("eval_count"),
                       "prompt_eval_count": r.get("prompt_eval_count")})
dauer = time.time() - t0
aus = {"modell": modell, "kennung": kennung, "systemprompt": mit_system,
       "zeit": time.strftime("%Y-%m-%d %H:%M:%S"), "dauer_s": round(dauer, 1),
       "summe": summe, "anzahl": len(tests), "ergebnisse": ergebnisse}
(BASIS / "ergebnisse").mkdir(exist_ok=True)
with open(BASIS / "ergebnisse" / f"{kennung}.json", "w", encoding="utf-8") as f:
    json.dump(aus, f, ensure_ascii=False, indent=1)
print(kennung, modell, "System:", mit_system, "| je von", len(tests), "|",
      " ".join(f"{k}={v}" for k, v in summe.items()), "| Dauer", round(dauer), "s")
