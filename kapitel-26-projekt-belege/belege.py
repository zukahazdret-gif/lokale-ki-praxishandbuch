"""Belege auslesen: Bild oder PDF -> Modell -> JSON -> CSV.

Aufruf: python belege.py ORDNER [MODELL]
Ergebnis: belege.csv und belege.json im aktuellen Ordner
"""
import base64
import csv
import datetime
import json
import pathlib
import subprocess
import sys
import urllib.request

URL = "http://127.0.0.1:11434/api/chat"
MODELL = sys.argv[2] if len(sys.argv) > 2 else "qwen3.5:4b"
ENDUNGEN = {".png", ".jpg", ".jpeg", ".pdf"}

# Erlaubte Sätze in Prozent (CH: ESTV, DE: § 12 UStG,
# AT: § 10 UStG 1994), Stand Dezember 2026
SAETZE = {"CHF": {0, 2.6, 3.8, 8.1},
          "EUR": {0, 4.9, 7, 10, 13, 19, 20}}

ZAHL = {"type": "number"}
TEXT = {"type": "string"}
POSTEN = {"type": "object",
          "properties": {"text": TEXT, "betrag": ZAHL},
          "required": ["text", "betrag"]}
FELDER = {"lieferant": TEXT,
          "datum": TEXT,
          "belegnummer": TEXT,
          "waehrung": {"type": "string",
                       "enum": ["CHF", "EUR"]},
          "positionen": {"type": "array", "items": POSTEN},
          "mwst_saetze": {"type": "array", "items": ZAHL},
          "mwst_betrag": ZAHL,
          "total": ZAHL}
SCHEMA = {"type": "object", "properties": FELDER,
          "required": list(FELDER)}

PROMPT = """Lies diesen Beleg aus. Antworte nur mit JSON.
lieferant: Firma, die den Beleg ausgestellt hat
datum: Belegdatum im Format TT.MM.JJJJ, auch wenn der
  Beleg es anders schreibt (aus 2026-01-15 wird
  15.01.2026, aus 7.3.26 wird 07.03.2026)
belegnummer: Beleg- oder Rechnungsnummer
waehrung: CHF oder EUR
positionen: nur Artikel- und Leistungszeilen; betrag
  ist der Zeilenbetrag (Menge mal Preis), nicht der
  Einzelpreis; Rabatt als eigene Zeile mit Minus;
  keine Zwischensumme, kein Total, keine MWST-Zeile
mwst_saetze: alle MWST- oder USt-Sätze in Prozent,
  zum Beispiel 8.1 oder 19; leer, wenn keine MWST
mwst_betrag: MWST oder USt in der Währung, sonst 0
total: Endbetrag, den der Kunde bezahlt"""


def fragen(text, bild=None):
    nachricht = {"role": "user", "content": text}
    if bild:
        b64 = base64.b64encode(bild).decode("ascii")
        nachricht["images"] = [b64]
    daten = {"model": MODELL, "messages": [nachricht],
             "stream": False, "format": SCHEMA,
             "think": False,
             "options": {"temperature": 0,
                         "num_ctx": 8192}}
    anfrage = urllib.request.Request(
        URL, data=json.dumps(daten).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(anfrage) as antwort:
        inhalt = json.load(antwort)["message"]["content"]
    return json.loads(inhalt)


def lesen(pfad):
    if pfad.suffix.lower() != ".pdf":
        return fragen(PROMPT, pfad.read_bytes())
    # PDF mit Textebene: Text genügt
    text = subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8",
         str(pfad), "-"],
        capture_output=True, check=True).stdout
    text = text.decode("utf-8").strip()
    if len(text) > 20:
        return fragen(PROMPT + "\n\nBelegtext:\n" + text)
    # Scan ohne Text: erste Seite als Bild
    bild = subprocess.run(
        ["pdftoppm", "-png", "-r", "150",
         "-f", "1", "-l", "1", str(pfad)],
        capture_output=True, check=True).stdout
    return fragen(PROMPT, bild)


def pruefen(b):
    fehler = []
    total, mwst = b["total"], b["mwst_betrag"]
    summe = sum(p["betrag"] for p in b["positionen"])
    # Positionen mit MWST (Bon) oder ohne (Rechnung)
    if (abs(summe - total) > 0.05
            and abs(summe + mwst - total) > 0.05):
        fehler.append(f"Summe {summe:.2f} ≠ {total:.2f}")
    erlaubt = SAETZE.get(b["waehrung"], set())
    saetze = set(b["mwst_saetze"])
    for satz in saetze - erlaubt:
        fehler.append(f"Satz {satz} % unbekannt")
    if len(saetze) == 1:
        satz = saetze.pop()
        soll = total - total / (1 + satz / 100)
        if abs(soll - mwst) > 0.05:
            fehler.append(f"MWST {mwst:.2f} statt "
                          f"{soll:.2f}")
    elif len(saetze) > 1:
        fehler.append("mehrere Sätze: MWST prüfen")
    elif mwst:
        fehler.append("MWST ohne Satz")
    try:
        tag = datetime.datetime.strptime(
            b["datum"], "%d.%m.%Y").date()
        if tag > datetime.date.today():
            fehler.append("Datum in der Zukunft")
    except ValueError:
        fehler.append(f"Datum {b['datum']!r} ungültig")
    return fehler


def main():
    ordner = pathlib.Path(sys.argv[1])
    alle, zeilen = {}, []
    for pfad in sorted(ordner.iterdir()):
        if pfad.suffix.lower() not in ENDUNGEN:
            continue
        print(pfad.name, end=" ... ", flush=True)
        try:
            b = lesen(pfad)
            fehler = pruefen(b)
        except Exception as e:
            print("FEHLER:", e)
            zeilen.append([pfad.name] + [""] * 7
                          + [f"nicht gelesen: {e}"])
            continue
        alle[pfad.name] = b
        pruefung = "; ".join(fehler) or "ok"
        print(pruefung)
        saetze = " ".join(f"{s:g}" for s in
                          sorted(set(b["mwst_saetze"])))
        zeilen.append([pfad.name, b["datum"],
                       b["lieferant"], b["belegnummer"],
                       b["waehrung"], f"{b['total']:.2f}",
                       f"{b['mwst_betrag']:.2f}", saetze,
                       pruefung])
    with open("belege.csv", "w", newline="",
              encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["datei", "datum", "lieferant",
                    "belegnummer", "waehrung", "total",
                    "mwst_betrag", "mwst_saetze",
                    "pruefung"])
        w.writerows(zeilen)
    with open("belege.json", "w",
              encoding="utf-8") as f:
        json.dump(alle, f, ensure_ascii=False, indent=1)
    print(len(zeilen), "Belege, siehe belege.csv")


if __name__ == "__main__":
    main()
