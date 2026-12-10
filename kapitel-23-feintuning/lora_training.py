import json, random, time
import torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

MID = "Qwen/Qwen3.5-0.8B"
tok = AutoTokenizer.from_pretrained(MID)
model = AutoModelForCausalLM.from_pretrained(
    MID, dtype=torch.float32)
lora = LoraConfig(
    r=16, lora_alpha=32, lora_dropout=0.05,
    task_type="CAUSAL_LM",
    target_modules=["q_proj", "k_proj", "v_proj",
                    "o_proj", "gate_proj", "up_proj",
                    "down_proj"])
model = get_peft_model(model, lora)
model.print_trainable_parameters()

def kodieren(zeile):
    frage, antwort = (m["content"] for m in
                      json.loads(zeile)["messages"])
    prompt = tok.apply_chat_template(
        [{"role": "user", "content": frage}],
        tokenize=False, add_generation_prompt=True,
        enable_thinking=False)
    p = tok(prompt, add_special_tokens=False).input_ids
    a = tok(antwort + "<|im_end|>\n",
            add_special_tokens=False).input_ids
    return p + a, [-100] * len(p) + a

def auffuellen(liste, wert, n):
    return liste + [wert] * (n - len(liste))

with open("train.jsonl", encoding="utf-8") as f:
    daten = [kodieren(z) for z in f]
opt = torch.optim.AdamW(
    [p for p in model.parameters() if p.requires_grad],
    lr=2e-4)
random.seed(0)
torch.manual_seed(0)
start = time.time()
model.train()
for epoche in range(2):
    random.shuffle(daten)
    for i in range(0, len(daten), 8):
        teil = daten[i:i + 8]
        n = max(len(x) for x, _ in teil)
        ids = torch.tensor([auffuellen(
            x, tok.pad_token_id, n) for x, _ in teil])
        lab = torch.tensor([auffuellen(
            y, -100, n) for _, y in teil])
        att = torch.tensor([auffuellen(
            [1] * len(x), 0, n) for x, _ in teil])
        verlust = model(input_ids=ids, attention_mask=att,
                        labels=lab).loss
        verlust.backward()
        torch.nn.utils.clip_grad_norm_(
            model.parameters(), 1.0)
        opt.step()
        opt.zero_grad()
        print(epoche + 1, i // 8 + 1,
              round(verlust.item(), 4), flush=True)
model.save_pretrained("adapter")
print("fertig nach", round(time.time() - start), "s")
