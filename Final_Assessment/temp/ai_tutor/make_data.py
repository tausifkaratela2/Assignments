import json
from common import explain_prompt, questions_prompt, evaluate_prompt

rows = [
 (explain_prompt("LoRA"), "LoRA freezes the original model and trains small low-rank matrices. Example: like adding notes to a textbook instead of rewriting it."),
 (explain_prompt("Photosynthesis"), "Plants use light to turn water and carbon dioxide into glucose and oxygen. Example: a leaf in sunlight making its own food."),
 (questions_prompt("LoRA"), "1. What stays frozen in LoRA?\n2. What gets trained?\n3. Why does LoRA save memory?"),
 (questions_prompt("Photosynthesis"), "1. What are the inputs?\n2. What are the outputs?\n3. Why is light needed?"),
 (evaluate_prompt("How does QLoRA differ from LoRA?", "It uses less memory."), "Score: 3/5\nCorrect, but explain why: the frozen base model is loaded in 4-bit."),
 (evaluate_prompt("What are the outputs of photosynthesis?", "Glucose and oxygen."), "Score: 5/5\nComplete and accurate."),
 (evaluate_prompt("What stays frozen in LoRA?", "The adapters."), "Score: 1/5\nNot quite. The original model weights stay frozen; the adapters are trained."),
]
with open("data.jsonl", "w", encoding="utf-8") as f:
    for p, r in rows:
        f.write(json.dumps({"prompt": p, "response": r}) + "\n")
