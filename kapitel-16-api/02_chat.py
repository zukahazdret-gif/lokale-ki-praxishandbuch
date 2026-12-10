from ollama import chat

antwort = chat(
    model="qwen3.5:4b",
    messages=[{"role": "user",
               "content": "Formuliere höflicher: Schicken "
                          "Sie endlich die Unterlagen."}],
    think=False,
)
print(antwort.message.content)
