import math
from ollama import embed

saetze = [
    "Die Rechnung ist bis Ende des Monats zu bezahlen.",
    "Bitte überweisen Sie den Betrag innerhalb "
    "von 30 Tagen.",
    "Der Hund schläft im Garten unter dem Apfelbaum.",
]

def kosinus(a, b):
    s = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return s / (na * nb)

for modell in ("bge-m3", "embeddinggemma-2:270m",
               "nomic-embed-text"):
    v = embed(model=modell, input=saetze).embeddings
    print(f"{modell}: {len(v[0])} Zahlen je Satz, "
          f"1-2 {kosinus(v[0], v[1]):.3f}, "
          f"1-3 {kosinus(v[0], v[2]):.3f}")
