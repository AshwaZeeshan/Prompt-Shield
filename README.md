# PromptShield

English prompt injection and jailbreak detection using TF-IDF and Linear SVM.

## Run locally

Use Python 3.12, install `requirements.txt`, then run:

```sh
python -m streamlit run app.py
```

## Streamlit Community Cloud

Select this repository, branch `main`, and entrypoint `app.py`.
In Advanced settings, select Python 3.12 before deploying.
The trained model is included as `prompt_model.pkl`.
No API key or secrets are required.

## Model and evaluation

The notebook run used 5,330 training prompts and 942 held-out test prompts.
Hold-out accuracy: 95.54%. Attack recall: 98.01%. Macro-F1: 0.9537.
The model produces a binary prediction, not a calibrated confidence probability.
It does not execute prompts and does not guarantee protection against unseen attacks.

Dataset: https://huggingface.co/datasets/neuralchemy/Prompt-injection-dataset
Complete `core` configuration, with normalized duplicate texts removed before evaluation.
The dataset card declares Apache 2.0 and mixed upstream source terms. Preserve attribution and review source terms before wider reuse.
