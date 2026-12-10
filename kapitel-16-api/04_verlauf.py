from ollama import chat

MODELL = "qwen3.5:4b"
verlauf = [{"role": "user",
            "content": "Ich heiße Lea und wohne in Graz."}]
a = chat(model=MODELL, messages=verlauf, think=False)
verlauf.append(a.message)

frage = {"role": "user", "content": "Wo wohne ich?"}

# 1. ohne Verlauf: nur die neue Frage
ohne = chat(model=MODELL, messages=[frage], think=False)
print("ohne Verlauf:", ohne.message.content)

# 2. mit Verlauf: alle bisherigen Nachrichten
verlauf.append(frage)
mit = chat(model=MODELL, messages=verlauf, think=False)
print("mit Verlauf: ", mit.message.content)
