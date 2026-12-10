from ollama import chat

aufgabe = (
    "Schreibe eine Python-Funktion ist_gueltig(iban), "
    "die die Prüfziffer einer IBAN nach ISO 13616 "
    "(Modulo 97) prüft. Gib nur den Code aus."
)
antwort = chat(
    model="qwen3.5:4b",
    messages=[{"role": "user", "content": aufgabe}],
    think=True,
    options={"temperature": 0, "num_ctx": 16384},
)
print(antwort.message.content)
print("Tokens:", antwort.eval_count)
