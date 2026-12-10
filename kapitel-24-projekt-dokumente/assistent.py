# assistent.py: Fragen an einen ganzen Ordner
import hashlib, html, json, math, pathlib, re
import subprocess, sys, urllib.request, zipfile

OLLAMA = "http://127.0.0.1:11434"
EMBED, CHAT = "bge-m3", "qwen3.5:4b"
ORDNER = pathlib.Path("unterlagen")
INDEX = pathlib.Path("index.json")
ENDUNGEN = {".txt", ".md", ".pdf", ".docx"}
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


def seiten(datei):
    """Text einer Datei als Liste von (Seite, Text)."""
    art = datei.suffix.lower()
    if art == ".pdf":
        aus = subprocess.run(
            ["pdftotext", "-enc", "UTF-8",
             str(datei), "-"],
            capture_output=True, check=True).stdout
        teile = aus.decode("utf-8").split("\f")
        return list(enumerate(teile, 1))
    if art == ".docx":
        with zipfile.ZipFile(datei) as z:
            xml = z.read("word/document.xml").decode()
        xml = xml.replace("</w:p>", "\n")
        text = html.unescape(re.sub("<[^>]+>", "", xml))
        return [(0, text)]
    text = datei.read_text(encoding="utf-8",
                           errors="replace")
    return [(0, text)]


def lesen(datei, name):
    stuecke = [{"quelle": name, "seite": s, "text": t}
               for s, text in seiten(datei)
               for t in zerlegen(text)]
    if stuecke:
        vektoren = einbetten([s["text"] for s in stuecke])
        for s, v in zip(stuecke, vektoren):
            s["vektor"] = v
    return stuecke


def laden():
    if INDEX.exists():
        return json.loads(INDEX.read_text("utf-8"))
    return {"dateien": {}, "abschnitte": []}


def indexieren():
    alt = laden()
    neu = {"dateien": {}, "abschnitte": []}
    gesehen, gleich = set(), 0
    for datei in sorted(ORDNER.rglob("*")):
        if (datei.suffix.lower() not in ENDUNGEN
                or datei.name.startswith("~$")):
            continue
        name = datei.relative_to(ORDNER).as_posix()
        gesehen.add(name)
        pruef = hashlib.sha256(datei.read_bytes())
        pruef = pruef.hexdigest()
        if alt["dateien"].get(name) == pruef:
            neu["abschnitte"] += [
                a for a in alt["abschnitte"]
                if a["quelle"] == name]
            neu["dateien"][name] = pruef
            gleich += 1
            continue
        try:
            stuecke = lesen(datei, name)
        except Exception as e:
            print("übersprungen:", name, e)
            continue
        neu["abschnitte"] += stuecke
        neu["dateien"][name] = pruef
        art = "neu"
        if name in alt["dateien"]:
            art = "geändert"
        print(f"{art}: {name}, Abschnitte: {len(stuecke)}")
    for name in sorted(set(alt["dateien"]) - gesehen):
        print("entfernt:", name)
    INDEX.write_text(json.dumps(neu), "utf-8")
    print(f"{len(neu['dateien'])} Dateien, davon "
          f"{gleich} unverändert; "
          f"{len(neu['abschnitte'])} Abschnitte")


def kosinus(a, b):
    s = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return s / (na * nb)


def suchen(frage):
    abschnitte = laden()["abschnitte"]
    q = einbetten([frage])[0]
    for a in abschnitte:
        a["wert"] = kosinus(q, a["vektor"])
    abschnitte.sort(key=lambda a: a["wert"], reverse=True)
    return abschnitte[:TOP_K]


def herkunft(a):
    if a["seite"]:
        return f"{a['quelle']}, Seite {a['seite']}"
    return a["quelle"]


SYSTEM = ("Beantworte die Frage in ganzen Sätzen und nur "
          "mit den Quellen. Setze hinter jede Aussage die "
          "Nummer der Quelle in eckigen Klammern, "
          "etwa [2]. Steht die Antwort nicht in den "
          "Quellen, sag: Das steht nicht in den "
          "Unterlagen.")


def fragen(frage):
    treffer = suchen(frage)
    kontext = "\n\n".join(
        f"[{i}] {herkunft(t)}:\n{t['text']}"
        for i, t in enumerate(treffer, 1))
    d = api("/api/chat", {
        "model": CHAT, "stream": False, "think": False,
        "options": {"num_ctx": 8192, "temperature": 0},
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content":
             f"Quellen:\n{kontext}\n\nFrage: {frage}"}]})
    print(d["message"]["content"], "\n")
    for i, t in enumerate(treffer, 1):
        print(f"[{i}] {herkunft(t)} ({t['wert']:.2f})")


if __name__ == "__main__":
    if sys.argv[1:] == ["index"]:
        indexieren()
    elif sys.argv[1:]:
        fragen(" ".join(sys.argv[1:]))
