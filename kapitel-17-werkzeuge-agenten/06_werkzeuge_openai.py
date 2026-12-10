import json
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:11434/v1/",
                api_key="ollama")
tools = [{"type": "function", "function": {
    "name": "lagerbestand",
    "description": "Lagerbestand eines Artikels",
    "parameters": {
        "type": "object",
        "properties": {"artikel": {
            "type": "string",
            "description": "Artikelname, z. B. Toner"}},
        "required": ["artikel"]}}}]
frage = "Wie viel Toner haben wir noch?"
nachrichten = [{"role": "user", "content": frage}]

a = client.chat.completions.create(
    model="qwen3.5:4b", messages=nachrichten,
    tools=tools, reasoning_effort="none")
ruf = a.choices[0].message.tool_calls[0]
print("id:", ruf.id)
print("name:", ruf.function.name)
print("arguments:", repr(ruf.function.arguments))
args = json.loads(ruf.function.arguments)  # Text -> dict

nachrichten.append(a.choices[0].message)
nachrichten.append({"role": "tool",
                    "tool_call_id": ruf.id,
                    "content": "3 Stück"})
b = client.chat.completions.create(
    model="qwen3.5:4b", messages=nachrichten,
    tools=tools, reasoning_effort="none")
print("Antwort:", b.choices[0].message.content)
