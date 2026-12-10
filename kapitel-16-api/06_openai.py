from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:11434/v1/",
    api_key="ollama",  # Pflichtfeld, wird ignoriert
)

antwort = client.chat.completions.create(
    model="qwen3.5:4b",
    reasoning_effort="none",  # Denken aus
    temperature=0,
    messages=[{"role": "user",
               "content": "Nenne die Amtssprachen "
                          "der Schweiz, nur die Namen."}],
)
print(antwort.choices[0].message.content)
print("Tokens:", antwort.usage.completion_tokens)

vektoren = client.embeddings.create(
    model="bge-m3",
    input=["Kündigungsfrist", "Mietvertrag"],
)
print(len(vektoren.data), "Vektoren mit je",
      len(vektoren.data[0].embedding), "Zahlen")
