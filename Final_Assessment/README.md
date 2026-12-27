# AI Study Tutor (QLoRA)

Needs an NVIDIA GPU (a free Google Colab T4 should be enough).

    pip install -r requirements.txt
    python train.py    # saves the adapter to tutor-adapter/
    python app.py      # opens the web app

In Colab, upload these files and put ! before each command.

`data.jsonl` holds 7 demo examples. This only shows the pipeline works.
For real results, add a few hundred checked examples for your subject
and keep some aside to compare the base and fine-tuned models.
`app.py` creates a temporary public link (`share=True`).
