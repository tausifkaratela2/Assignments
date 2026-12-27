import json
from datasets import Dataset
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from transformers import Trainer, TrainingArguments
from common import *

model, tok = load_base()
model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=False)
model = get_peft_model(model, LoraConfig(
    r=8, lora_alpha=16, lora_dropout=0.05, task_type="CAUSAL_LM",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"]))
model.print_trainable_parameters()

def encode(row):
    msgs = [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": row["prompt"]}]
    prompt = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    p = tok(prompt, add_special_tokens=False).input_ids
    r = tok(row["response"] + tok.eos_token, add_special_tokens=False).input_ids
    ids = p + r
    # -100 means the loss ignores the prompt and learns only the response
    return {"input_ids": ids, "attention_mask": [1] * len(ids),
            "labels": [-100] * len(p) + r}

with open("data.jsonl", encoding="utf-8") as f:
    rows = [json.loads(line) for line in f if line.strip()]
data = Dataset.from_list(rows).map(encode, remove_columns=["prompt", "response"])

args = TrainingArguments(
    output_dir="checkpoints", per_device_train_batch_size=1,
    gradient_accumulation_steps=2, num_train_epochs=10,
    learning_rate=2e-4, fp16=True, logging_steps=5,
    save_strategy="no", report_to="none")
Trainer(model=model, args=args, train_dataset=data).train()
model.save_pretrained(ADAPTER)
