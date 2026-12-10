import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

MID = "Qwen/Qwen3.5-0.8B"
basis = AutoModelForCausalLM.from_pretrained(
    MID, dtype=torch.float32)
modell = PeftModel.from_pretrained(basis, "adapter")
modell = modell.merge_and_unload()
modell.to(torch.bfloat16).save_pretrained("eingebacken")
AutoTokenizer.from_pretrained(MID).save_pretrained(
    "eingebacken")
print("fertig")
