# Ukrainian School Math with Small Language Models

Homework 4 — Artificial Intelligence, UCU 2026

**Author:** Tetiana Moroz

## Project Overview

This project investigates prompting strategies, mathematical
tool use, knowledge distillation, and QLoRA fine-tuning
for solving grade-5 mathematical problems in Ukrainian.

## Links

- [Technical Report](https://tanyaamoroz.github.io/ucu-ai-hw4/)
- [Hugging Face Model](https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora)
- [Kaggle Competition](https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026)

## Results

| Strategy | Validation Accuracy | Public Leaderboard |
|---|---:|---:|
| Gemma Zero-Shot | 65.03% | — |
| MamayLM Zero-Shot | 67.65% | — |
| Gemma CoT | 88.56% | — |
| MamayLM CoT | 85.29% | — |
| Gemma Few-Shot | 93.46% | — |
| MamayLM Few-Shot | 87.25% | — |
| Gemma Tool Use | 80.72% | — |
| Gemma QLoRA | 95.42% | 94.382% |
| QLoRA + Selective Few-Shot | 96.73% | 94.662% |

Validation results use exact-match accuracy on a fixed
split of 306 problems. Selective routing was chosen
using validation performance, so its validation result
may be optimistic.

## Repository Structure

```text
ucu-ai-hw4/
├── notebooks/
│   ├── 01-data-preparation.ipynb
│   ├── 02-baseline-inference.ipynb
│   ├── 03-prompting-experiments.ipynb
│   ├── 04-tool-use.ipynb
│   ├── 05-teacher-generation.ipynb
│   ├── 06-qlora-finetuning.ipynb
│   └── 07-final-inference.ipynb
├── splits/
│   ├── train_ids.csv
│   ├── val_ids.csv
│   ├── split_config.json
│   └── split_stats.csv
├── utils/
│   └── answer_utils.py
├── requirements.txt
├── report.md
└── README.md
```

## Environment

The experiments were conducted in Kaggle using NVIDIA
Tesla T4 GPUs.

The models use 4-bit NF4 quantization with FP32 computation.
Some prompting experiments use two GPUs.

Required libraries are listed in `requirements.txt`.

For a compatible local CUDA environment:

```bash
pip install -r requirements.txt
```

Local execution requires adapting Kaggle-specific paths,
GPU device assignments, and authentication.

## Data Preparation

Download the competition files from Kaggle:

- train.csv
- test.csv
- sample_submission.csv

The original dataset is not redistributed in this repository.

The fixed stratified split contains:

- 1,220 training problems
- 306 validation problems
- 29 mathematical skills
- Random seed: 42

The original split IDs are available in `splits/`.

## Reproduction Instructions

The original execution environment is Kaggle.

1. Join the competition and attach its dataset.
2. Enable Internet access and the required GPU accelerator.
3. Accept the base Gemma model license on Hugging Face.
4. Configure a Hugging Face access token as a Kaggle
   secret named `HF_TOKEN`.
5. Run the notebooks in numerical order.
6. Save the generated artifacts and attach them as inputs
   to subsequent notebooks.

### Notebook Pipeline

| Notebook | Purpose |
|---|---|
| 01 | Data preparation, fixed split, answer utilities |
| 02 | Gemma and MamayLM CoT baselines |
| 03 | Zero-shot and few-shot prompting |
| 04 | Mathematical tool use and exploratory routing |
| 05 | Teacher solution generation and verification |
| 06 | QLoRA training and validation |
| 07 | Ensemble analysis and final test submissions |

### Intermediate Artifacts

The original notebooks reference the following Kaggle inputs:

| Input | Source |
|---|---|
| 01-data-preparation | Notebook 01 output |
| hw4-prompting-results | Notebook 03 output |
| hw4-tool-use-results | Notebook 04 output |
| hw4-teacher-results | Notebook 05 output |
| hw4-qlora-results | Notebook 06 training output |
| hw4-qlora-evaluation | Notebook 06 evaluation output |

These artifacts must be recreated or made available
as Kaggle inputs. The original paths reference the
author's Kaggle account and should be adjusted when
running under another account.

The notebooks support intermediate checkpoint saving
to recover from interrupted inference sessions.

## Fine-Tuned Model

Base model: `google/gemma-3-4b-it`

Teacher model: `Qwen/Qwen3-8B`

Fine-tuning method: QLoRA supervised fine-tuning.

The final SFT dataset contains 1,193 verified examples.
The teacher model was used exclusively for training data
generation.

The trained adapter is available at:

https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora

It can be loaded with PEFT without repeating fine-tuning.

## Final Submissions

Two test inference strategies were evaluated:

1. Standalone QLoRA inference for all 3,561 problems.
2. QLoRA with selective few-shot prompting.

The second strategy combines:

- 3,023 QLoRA predictions
- 538 few-shot predictions

Few-shot prompting is used for AVG, EQ-MUL, U-MASS,
and WORD-2. QLoRA is used for the remaining skills.

Notebook 07 constructs and validates both submissions.

## Limitations

- Routing decisions were based on validation performance.
- Full majority voting was not completed due to
  computational constraints.
- Some notebooks depend on intermediate Kaggle artifacts.
- A complete end-to-end rerun of the cleaned repository
  has not been performed.
- Private leaderboard accuracy remains unknown.

## References

- [Gemma-3-4B-it](https://huggingface.co/google/gemma-3-4b-it)
- [MamayLM](https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0)
- [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [Hugging Face Transformers](https://github.com/huggingface/transformers)
- [PEFT](https://github.com/huggingface/peft)
- [QLoRA Paper](https://arxiv.org/abs/2305.14314)
