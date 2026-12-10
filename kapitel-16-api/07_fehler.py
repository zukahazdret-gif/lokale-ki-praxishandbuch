from ollama import ResponseError, chat

try:
    chat(model="qwen3.5:40b",
         messages=[{"role": "user", "content": "Hallo"}])
except ResponseError as fehler:
    print("Status:", fehler.status_code)
    print("Meldung:", fehler.error)
