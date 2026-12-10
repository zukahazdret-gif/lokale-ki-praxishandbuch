from ollama import chat

stream = chat(
    model="qwen3.5:4b",
    messages=[{"role": "user",
               "content": "Drei kurze Tipps gegen "
                          "Lärm im Großraumbüro."}],
    think=False,
    stream=True,
)
for teil in stream:
    print(teil.message.content, end="", flush=True)
print()
