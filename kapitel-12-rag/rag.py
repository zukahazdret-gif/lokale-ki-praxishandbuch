# rag.py: eigene Dokumente durchsuchen und befragen
import json, math, pathlib, sys, urllib.request

OLLAMA = "http://127.0.0.1:11434"
EMBED = "bge-m3"
CHAT = "qwen3.5:4b"
ORDNER = pathlib.Path("dokumente")
INDEX = pathlib.Path("index.json")
GROESSE, UEBERLAPP, TOP_K = 800, 100, 4

def api(pfad, daten):
    req = urllib.request.Request(
        OLLAMA + pfad, json.dumps(daten).encode(),
        {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)

def einbetten(texte):
    d = api("/api/embed", {"model": EMBED, "input": texte})
    return d["embeddings"]

def zerlegen(text):
    stuecke, aktuell = [], ""
    for zeile in text.splitlines():
        zeile = zeile.strip()
        if not zeile:
            continue
        if aktuell and len(aktuell) + len(zeile) > GROESSE:
            stuecke.append(aktuell)
            aktuell = aktuell[-UEBERLAPP:]
        aktuell = (aktuell + "\n" + zeile).strip()
    if aktuell:
        stuecke.append(aktuell)
    return stuecke

def indexieren():
    eintraege = []
    for datei in sorted(ORDNER.iterdir()):
        if datei.suffix not in (".txt", ".md"):
            continue
        text = datei.read_text(encoding="utf-8")
        for nr, s in enumerate(zerlegen(text), 1):
            eintraege.append(
                {"quelle": datei.name, "nr": nr, "text": s})
    vektoren = einbetten([e["text"] for e in eintraege])
    for e, v in zip(eintraege, vektoren):
        e["vektor"] = v
    INDEX.write_text(json.dumps(eintraege), "utf-8")
    print(len(eintraege), "Abschnitte gespeichert")

def kosinus(a, b):
    s = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return s / (na * nb)

def suchen(frage):
    eintraege = json.loads(INDEX.read_text("utf-8"))
    q = einbetten([frage])[0]
    for e in eintraege:
        e["wert"] = kosinus(q, e["vektor"])
    eintraege.sort(key=lambda e: e["wert"], reverse=True)
    return eintraege[:TOP_K]

SYSTEM = ("Beantworte die Frage in ganzen Sätzen und nur "
          "mit den Quellen. Setze hinter jede Aussage die "
          "Nummer der Quelle in eckigen Klammern, "
          "etwa [2]. Steht die Antwort nicht in den "
          "Quellen, sag: Das steht nicht in den "
          "Unterlagen.")

def fragen(frage):
    treffer = suchen(frage)
    kontext = "\n\n".join(
        f"[{i}] {t['quelle']}, Abschnitt {t['nr']}:\n"
        f"{t['text']}" for i, t in enumerate(treffer, 1))
    d = api("/api/chat", {
        "model": CHAT, "stream": False, "think": False,
        "options": {"num_ctx": 8192, "temperature": 0},
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content":
             f"Quellen:\n{kontext}\n\nFrage: {frage}"}]})
    print(d["message"]["content"], "\n")
    for i, t in enumerate(treffer, 1):
        print(f"[{i}] {t['quelle']}, Abschnitt {t['nr']}"
              f" ({t['wert']:.2f})")

if __name__ == "__main__":
    if sys.argv[1:] == ["index"]:
        indexieren()
    else:
        fragen(" ".join(sys.argv[1:]))
