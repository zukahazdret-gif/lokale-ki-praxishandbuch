from ollama import chat

MODELL = "qwen3.5:4b"
LAGER = {"druckerpapier": 42, "toner": 3, "ordner": 8}
ENTWUERFE = []

def lagerbestand(artikel: str) -> str:
    """Liefert den Lagerbestand eines Artikels.

    Args:
      artikel: Artikelname, zum Beispiel Toner
    """
    n = LAGER.get(artikel.strip().lower())
    if n is None:
        return "unbekannter Artikel"
    return f"{n} Stück"

def bestellung_entwerfen(artikel: str, menge: int) -> str:
    """Legt einen Bestellentwurf an (ohne Versand).

    Args:
      artikel: Artikelname
      menge: Stückzahl
    """
    ENTWUERFE.append((artikel, int(menge)))
    return f"Entwurf {menge} x {artikel}, nicht versandt"

WERKZEUGE = {f.__name__: f for f in
             (lagerbestand, bestellung_entwerfen)}

def agent(auftrag, max_runden=6):
    verlauf = [
        {"role": "system", "content": "Du bist ein "
         "Lagerassistent. Nutze die Werkzeuge."},
        {"role": "user", "content": auftrag}]
    for runde in range(1, max_runden + 1):
        a = chat(model=MODELL, messages=verlauf,
                 tools=list(WERKZEUGE.values()))
        verlauf.append(a.message)
        if not a.message.tool_calls:
            return a.message.content  # fertig
        for ruf in a.message.tool_calls:
            name = ruf.function.name
            args = ruf.function.arguments
            try:
                ergebnis = WERKZEUGE[name](**args)
            except Exception as fehler:
                ergebnis = f"Fehler: {fehler}"
            print(f"Runde {runde}: {name}{args}")
            print(f"  -> {ergebnis}")
            verlauf.append({"role": "tool",
                            "tool_name": name,
                            "content": ergebnis})
    return "Abbruch: zu viele Runden"

print(agent("Prüfe Toner und Ordner. Liegt ein Bestand "
            "unter 10, entwirf eine Bestellung über 20."))
print("Entwürfe:", ENTWUERFE)
