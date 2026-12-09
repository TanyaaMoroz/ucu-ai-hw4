# Ukrainian School Math with Small Language Models

Homework 4 — Artificial Intelligence, UCU 2026

**Author:** Tetiana Moroz

## Overview

This project explores prompting, mathematical tool use,
knowledge distillation, and QLoRA fine-tuning for solving
Ukrainian grade-5 mathematical problems.

## Links

- [Technical Report](https://tanyaamoroz.github.io/ucu-ai-hw4/)
- [Hugging Face Adapter](https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora)
- [Kaggle Competition](https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026)

## Results

| Strategy | Validation | Public LB |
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

All results use canonical exact-match accuracy on a fixed
validation split of 306 problems.

## Repository Structure

| Path | Description |
|---|---|
| `notebooks/` | Experimental pipeline |
| `results/` | Metrics, figures and experimental results |
| `splits/` | Fixed train and validation splits |
| `utils/` | Answer extraction and normalization |
| `requirements.txt` | Dependencies |
| `report.md` | Technical report |

## Experimental Pipeline

| Notebook | Purpose |
|---|---|
| 01 | Data preparation |
| 02 | CoT baselines |
| 03 | Prompting experiments |
| 04 | Mathematical tool use |
| 05 | Qwen3-8B teacher generation |
| 06 | QLoRA fine-tuning and evaluation |
| 07 | Final inference and submission |

The dataset was split into 1,220 training and 306
validation examples using stratified sampling (seed 42).

Knowledge distillation produced 1,193 verified training
examples. Gemma-3-4B-it was fine-tuned using 4-bit QLoRA.

The final strategy uses few-shot prompting for AVG,
EQ-MUL, U-MASS and WORD-2, and QLoRA for other skills.

## Reproduction

1. Join the Kaggle competition and attach its dataset.
2. Enable Internet access and GPU acceleration.
3. Use Tesla T4 x2 for notebooks 02 and 03.
4. Accept the Gemma license on Hugging Face.
5. Add `HF_TOKEN` to Kaggle Secrets.
6. Install dependencies from `requirements.txt`.
7. Run notebooks 01–07 in order, saving and attaching
   intermediate outputs.

### Intermediate Inputs

| Kaggle Input | Source |
|---|---|
| 01-data-preparation | Notebook 01 |
| 02-baseline-inference | Notebook 02 |
| hw4-prompting-results | Notebook 03 |
| hw4-tool-use-results | Notebook 04 |
| hw4-teacher-results | Notebook 05 |
| hw4-qlora-results | Notebook 06 |
| hw4-qlora-evaluation | Notebook 06 |

Private intermediate artifacts must be regenerated
or provided as Kaggle inputs. Account-specific
input paths must be adjusted when necessary.

Notebooks 06 and 07 support loading the published
Hugging Face adapter without repeating fine-tuning.
Notebook 03 supports downloading baseline metrics
from this repository.

## Final Submissions

| File | Public LB |
|---|---:|
| `submission (1).csv` | 94.382% |
| `submission_selective.csv` | 94.662% |

Both submissions contain 3,561 test predictions
and were selected on Kaggle.

## Limitations

- Validation-based routing may overestimate generalization.
- Full test-set ensemble inference was computationally limited.
- A complete rerun after notebook cleanup has not been performed.
- Private leaderboard performance remains unknown.

## References

- [Gemma-3-4B-it](https://huggingface.co/google/gemma-3-4b-it)
- [MamayLM](https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0)
- [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [QLoRA](https://arxiv.org/abs/2305.14314)
- [Transformers](https://github.com/huggingface/transformers)
- [PEFT](https://github.com/huggingface/peft)
