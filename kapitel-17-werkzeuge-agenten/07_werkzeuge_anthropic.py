# Werkzeuge über die Anthropic-kompatible Schnittstelle
import json
import urllib.request

def senden(daten):
    req = urllib.request.Request(
        "http://127.0.0.1:11434/v1/messages",
        data=json.dumps(daten).encode("utf-8"),
        headers={"Content-Type": "application/json",
                 "x-api-key": "ollama",
                 "anthropic-version": "2023-06-01"})
    return json.load(urllib.request.urlopen(req))

artikel = {"type": "string",
           "description": "Artikelname, z. B. Toner"}
tools = [{"name": "lagerbestand",
          "description": "Lagerbestand eines Artikels",
          "input_schema": {
              "type": "object",
              "properties": {"artikel": artikel},
              "required": ["artikel"]}}]
frage = "Wie viel Toner haben wir noch?"
nachrichten = [{"role": "user", "content": frage}]
a = senden({"model": "qwen3.5:4b", "max_tokens": 4000,
            "tools": tools, "messages": nachrichten})
print("stop_reason:", a["stop_reason"])
for block in a["content"]:
    if block["type"] == "thinking":
        print("thinking:", len(block.get("thinking", "")),
              "Zeichen")
    else:
        print(json.dumps(block, ensure_ascii=False))

ruf = [b for b in a["content"]
       if b["type"] == "tool_use"][0]
nachrichten.append({"role": "assistant",
                    "content": a["content"]})
nachrichten.append({"role": "user", "content": [
    {"type": "tool_result", "tool_use_id": ruf["id"],
     "content": "3 Stück"}]})
b = senden({"model": "qwen3.5:4b", "max_tokens": 4000,
            "tools": tools, "messages": nachrichten})
print("Antwort:", [x.get("text") for x in b["content"]
                   if x["type"] == "text"])
