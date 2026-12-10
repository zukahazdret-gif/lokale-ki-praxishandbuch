from ollama import chat

LAGER = {"druckerpapier": 42, "toner": 3, "ordner": 8}

def lagerbestand(artikel: str) -> str:
    """Liefert den Lagerbestand eines Artikels.

    Args:
      artikel: Artikelname, zum Beispiel Toner
    """
    n = LAGER.get(artikel.strip().lower())
    if n is None:
        return "unbekannter Artikel"
    return f"{n} Stück"

verlauf = [{"role": "user",
            "content": "Wie viel Toner haben wir noch?"}]

# Schritt 1: Modell entscheidet, ob es ein Werkzeug braucht
a = chat(model="qwen3.5:4b", messages=verlauf,
         tools=[lagerbestand])
print("1:", a.message.tool_calls)
verlauf.append(a.message)

# Schritt 2: dein Programm führt das Werkzeug aus
for ruf in a.message.tool_calls or []:
    ergebnis = lagerbestand(**ruf.function.arguments)
    print("2:", ruf.function.name, "->", ergebnis)
    verlauf.append({"role": "tool",
                    "tool_name": ruf.function.name,
                    "content": ergebnis})

# Schritt 3: Modell formuliert die Antwort
b = chat(model="qwen3.5:4b", messages=verlauf,
         tools=[lagerbestand])
print("3:", b.message.content)
