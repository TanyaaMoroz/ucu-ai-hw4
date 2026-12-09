---
title: "Homework 4 — Ukrainian School Math with Small Language Models"
author: Tetiana Moroz
course: Artificial Intelligence · UCU
date: 2026-12-09
---

## Introduction

This project aims to improve Ukrainian grade-5 mathematical
reasoning in small language models through prompting,
tool use, knowledge distillation, and QLoRA fine-tuning.

## Method

**Data preparation.** The dataset of 1,526 labeled problems
covering 29 skills was divided into 1,220 training and 306
validation samples using stratified sampling with seed 42.
All experiments use the same validation split and canonical
exact-match accuracy.

**Prompting.** Gemma-3-4B-it and MamayLM-4B were evaluated
using zero-shot, concise Chain-of-Thought (CoT), and few-shot
prompting. The initial verbose CoT prompt caused extraction
failures. Shorter instructions and a larger token budget
improved answer completeness. Few-shot prompting uses
three examples per skill, selected exclusively from training data.

**Tool use.** Gemma generates mathematical expressions
that are evaluated by a restricted Python executor.
Expression generation, execution, and formatting errors
limited its performance.

**Knowledge distillation.** Qwen3-8B generated solutions
for 1,220 training problems. After answer verification,
1,165 teacher solutions were retained. Another 28 rounding
solutions were generated algorithmically, resulting in
1,193 SFT examples.

**Fine-tuning.** Gemma was trained using 4-bit NF4 QLoRA
with assistant-only loss masking for one epoch.
Training took 42.52 minutes on a Tesla T4.

**Final inference.** The selected routing strategy combines
3,023 QLoRA predictions and 538 few-shot predictions.
Few-shot prompting is applied to AVG, EQ-MUL, U-MASS,
and WORD-2. All remaining skills use QLoRA.

## Results

Few-shot prompting achieved the strongest prompting
baseline of 93.46%, compared with 80.72% for tool use.
QLoRA improved exact-match accuracy to 95.42%,
and selective routing further increased it to 96.73%.

QLoRA numerical equivalence accuracy reached 96.73%,
revealing four mathematically correct predictions
with incorrect formatting.

Full majority voting and tool-based routing were explored
but not used in the final submissions due to computational
constraints. Routing decisions were selected on the same
validation split, potentially producing optimistic estimates.

Both final submissions are selected on Kaggle:

- `submission (1).csv`: 94.382% public accuracy.
- `submission_selective.csv`: 94.662% public accuracy.

## Conclusion

Skill-aware prompting and response-based knowledge
distillation improved Gemma's mathematical performance.
Selective routing achieved the best validation and public
leaderboard results.

Remaining limitations include mathematical and formatting
errors, computational constraints, and validation-based
routing selection. Private leaderboard accuracy is unknown.

## Reproducibility

Run notebooks 01–07 in numerical order using Kaggle,
Tesla T4 GPUs, competition data, and the intermediate
artifacts described in the repository README.

- [Source code and run instructions](https://github.com/TanyaaMoroz/ucu-ai-hw4)
- [Published LoRA adapter and model card](https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora)

A complete end-to-end rerun after notebook cleanup
has not been performed.

## Appendix

### A. Validation Results

| Model | Strategy | Exact Match |
|---|---|---:|
| Gemma | Zero-shot | 65.03% |
| MamayLM | Zero-shot | 67.65% |
| Gemma | Concise CoT | 88.56% |
| MamayLM | Concise CoT | 85.29% |
| Gemma | Few-shot | 93.46% |
| MamayLM | Few-shot | 87.25% |
| Gemma | Tool Use V3 | 80.72% |
| Gemma | QLoRA | 95.42% |
| Gemma | Selective Routing | 96.73% |

### B. QLoRA Configuration

| Parameter | Value |
|---|---|
| Base model | Gemma-3-4B-it |
| Teacher | Qwen3-8B |
| SFT samples | 1,193 |
| Quantization | NF4, double quantization |
| Compute dtype | FP32 |
| LoRA rank / alpha | 16 / 32 |
| LoRA dropout | 0.05 |
| Learning rate | 1e-4 |
| Epochs | 1 |
| Batch size | 1 |
| Gradient accumulation | 8 |
| Maximum sequence length | 1024 |
| Optimizer steps | 150 |
| Trainable parameters | 29,802,496 |
| Training time | 42.52 min |

### C. Public Leaderboard

| Strategy | Public Accuracy |
|---|---:|
| QLoRA | 94.382% |
| Selective Routing | 94.662% |

### References

- [Competition](https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026)
- [Gemma-3-4B-it](https://huggingface.co/google/gemma-3-4b-it)
- [MamayLM](https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0)
- [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [PEFT](https://github.com/huggingface/peft)
- [QLoRA paper](https://arxiv.org/abs/2305.14314)
