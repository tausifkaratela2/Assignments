import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

BASE = "Qwen/Qwen2.5-1.5B-Instruct"
ADAPTER = "tutor-adapter"
SYSTEM = "You are a clear, encouraging study tutor."

def explain_prompt(topic):
    return f"Explain this topic simply, with one example: {topic}"

def questions_prompt(topic):
    return f"Write 3 short questions that test understanding of: {topic}"

def evaluate_prompt(question, answer):
    return (f"Question: {question}\nStudent answer: {answer}\n"
            "Give a score out of 5, then one or two sentences of feedback.")

def load_base():
    quant = BitsAndBytesConfig(
        load_in_4bit=True,
        bnb_4bit_quant_type="nf4",
        bnb_4bit_use_double_quant=True,
        bnb_4bit_compute_dtype=torch.float16,
    )
    tok = AutoTokenizer.from_pretrained(BASE)
    model = AutoModelForCausalLM.from_pretrained(
        BASE, quantization_config=quant, device_map={"": 0},
        torch_dtype=torch.float16)
    return model, tok
