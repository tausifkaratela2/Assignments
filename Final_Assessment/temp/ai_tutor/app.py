import os
import torch
import gradio as gr
from peft import PeftModel
from common import *

model, tok = load_base()
if os.path.isdir(ADAPTER):
    model = PeftModel.from_pretrained(model, ADAPTER)
else:
    print("No adapter found: running the base model. Run train.py first.")
model.eval()

def ask(prompt):
    msgs = [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": prompt}]
    text = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
    inputs = tok(text, return_tensors="pt", add_special_tokens=False).to(model.device)
    with torch.no_grad():
        out = model.generate(**inputs, max_new_tokens=300, do_sample=False)
    return tok.decode(out[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)

with gr.Blocks(title="AI Study Tutor") as demo:
    gr.Markdown("# AI Study Tutor")
    topic = gr.Textbox(label="Topic")
    with gr.Row():
        explain_btn = gr.Button("Explain")
        quiz_btn = gr.Button("Generate questions")
    explanation = gr.Textbox(label="Explanation", lines=8)
    questions = gr.Textbox(label="Questions", lines=5)
    question = gr.Textbox(label="Copy one question here")
    answer = gr.Textbox(label="Your answer")
    check_btn = gr.Button("Evaluate")
    feedback = gr.Textbox(label="Score and feedback", lines=4)

    explain_btn.click(lambda t: ask(explain_prompt(t)), topic, explanation)
    quiz_btn.click(lambda t: ask(questions_prompt(t)), topic, questions)
    check_btn.click(lambda q, a: ask(evaluate_prompt(q, a)), [question, answer], feedback)

demo.launch(share=True)
