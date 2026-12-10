"""Aufnahme -> Abschrift -> Protokoll -> Übersetzung.

Aufruf: python protokoll.py AUFNAHME [en fr it sq]
Ergebnis neben der Aufnahme: NAME.txt (Abschrift),
NAME.json, NAME.md und je Sprache NAME.en.md usw.
"""
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

HIER = pathlib.Path(__file__).resolve().parent
WHISPER = HIER / "whisper-cli.exe"
MODELL_W = HIER / "ggml-large-v3-turbo-q5_0.bin"
URL = "http://127.0.0.1:11434/api/chat"
MODELL = "qwen3.5:4b"
SPRACHEN = {"en": "Englische", "fr": "Französische",
            "it": "Italienische", "sq": "Albanische"}

TEXT = {"type": "string"}
LISTE = {"type": "array", "items": TEXT}
AUFGABE = {"type": "object",
           "properties": {"wer": TEXT, "was": TEXT,
                          "termin": TEXT},
           "required": ["wer", "was", "termin"]}
PUNKT = {"type": "object",
         "properties": {"titel": TEXT, "beschluss": TEXT,
                        "aufgaben": {"type": "array",
                                     "items": AUFGABE}},
         "required": ["titel", "beschluss", "aufgaben"]}
FELDER = {"thema": TEXT,
          "datum": TEXT,
          "teilnehmende": LISTE,
          "punkte": {"type": "array", "items": PUNKT},
          "naechste_sitzung": TEXT}
SCHEMA = {"type": "object", "properties": FELDER,
          "required": list(FELDER)}

PROMPT = """Erstelle aus der Abschrift einer Sitzung ein
Protokoll. Die Abschrift nennt nicht, wer spricht.
Antworte nur mit JSON. Schreib Daten und Zeiten in
den Worten der Abschrift und ergänze kein Jahr.
thema: Name der Sitzung oder der Firma
datum: Datum der Sitzung
teilnehmende: Vornamen aller Anwesenden; wer fehlt,
  gehört nicht dazu
punkte: jedes besprochene Thema, der Reihe nach
  titel: das Thema in wenigen Wörtern
  beschluss: was die Runde dazu festlegt, etwa mit
    "beschlossen", "einverstanden" oder "machen wir
    sofort", mit Datum oder Betrag, sonst "keiner";
    ein Vorschlag ohne Entscheid ist kein Beschluss
  aufgaben: jede Zusage, etwas zu erledigen
    wer: Vorname, nur wenn er bei dieser Zusage
      fällt, sonst "unklar"
    was: die Tätigkeit ohne Termin
    termin: etwa "bis 18. Dezember" oder "am
      Mittwoch", sonst "offen"
naechste_sitzung: Datum und Zeit, sonst "offen"
Erfinde nichts, was nicht in der Abschrift steht."""

UEBERSETZEN = """Übersetze das Protokoll ins {}.
Behalte die Markdown-Formatierung, alle Namen, Daten,
Uhrzeiten und Beträge bei. Gib nur die Übersetzung
aus, ohne Kommentar."""


def abschreiben(aufnahme, stamm):
    wav = pathlib.Path(f"{stamm}-16k.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error",
                    "-i", str(aufnahme), "-ar", "16000",
                    "-ac", "1", str(wav)], check=True)
    subprocess.run([str(WHISPER), "-m", str(MODELL_W),
                    "-f", str(wav), "-l", "de", "-np",
                    "-otxt", "-of", str(stamm)],
                   stdout=subprocess.DEVNULL, check=True)
    wav.unlink()
    return pathlib.Path(f"{stamm}.txt").read_text("utf-8")


def fragen(auftrag, text, schema=None):
    daten = {"model": MODELL, "stream": False,
             "think": False,
             "options": {"temperature": 0,
                         "num_ctx": 16384},
             "messages": [
                 {"role": "system", "content": auftrag},
                 {"role": "user", "content": text}]}
    if schema:
        daten["format"] = schema
    anfrage = urllib.request.Request(
        URL, data=json.dumps(daten).encode("utf-8"),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(anfrage) as antwort:
        return json.load(antwort)["message"]["content"]


def markdown(p):
    z = [f"# Protokoll: {p['thema']}", "",
         f"Datum: {p['datum']}", "",
         "Teilnehmende: " + ", ".join(p["teilnehmende"])]
    for punkt in p["punkte"]:
        b = punkt["beschluss"].strip() or "keiner"
        if b == "keiner" and not punkt["aufgaben"]:
            continue
        z += ["", f"## {punkt['titel']}", "",
              f"Beschluss: {b}"]
        if punkt["aufgaben"]:
            z += ["", "| Wer | Was | Termin |",
                  "|---|---|---|"]
        z += [f"| {a['wer']} | {a['was']} | {a['termin']} |"
              for a in punkt["aufgaben"]]
    z += ["", f"Nächste Sitzung: {p['naechste_sitzung']}"]
    return "\n".join(z) + "\n"


def pruefen(p):
    for punkt in p["punkte"]:
        for a in punkt["aufgaben"]:
            if a["wer"] not in p["teilnehmende"]:
                print("Prüfen, wer:", a["was"])
            if a["termin"].strip().lower() in ("", "offen"):
                print("Prüfen, bis wann:", a["was"])


def zahlen(text):
    return sorted(re.findall(r"\d+", text))


def main():
    aufnahme = pathlib.Path(sys.argv[1]).resolve()
    stamm = aufnahme.parent / aufnahme.stem
    sprachen = sys.argv[2:]
    for code in sprachen:
        if code not in SPRACHEN:
            sys.exit(f"Unbekanntes Sprachkürzel: {code}")
    print("Abschrift ...", flush=True)
    text = abschreiben(aufnahme, stamm)
    print("Protokoll ...", flush=True)
    p = json.loads(fragen(PROMPT, text, SCHEMA))
    pathlib.Path(f"{stamm}.json").write_text(
        json.dumps(p, ensure_ascii=False, indent=1),
        encoding="utf-8")
    md = markdown(p)
    pathlib.Path(f"{stamm}.md").write_text(
        md, encoding="utf-8")
    pruefen(p)
    for code in sprachen:
        print("Übersetzung", code, "...", flush=True)
        auftrag = UEBERSETZEN.format(SPRACHEN[code])
        ueb = fragen(auftrag, md)
        pathlib.Path(f"{stamm}.{code}.md").write_text(
            ueb + "\n", encoding="utf-8")
        if zahlen(ueb) != zahlen(md):
            print("Prüfen, andere Zahlen in:", code)
    print("Fertig:", f"{stamm.name}.md")


if __name__ == "__main__":
    main()
