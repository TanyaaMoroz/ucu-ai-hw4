---
title: "Homework 4 — Ukrainian School Math with Small Language Models"
author: Tetiana Moroz
course: Artificial Intelligence · UCU
date: 2026-12-09
---

## Introduction

This project improves Ukrainian grade-5 mathematical reasoning
in small language models through prompting, mathematical tool
use, knowledge distillation, QLoRA fine-tuning, and selective
inference strategies.

## Method

**Data preparation.** The dataset of 1,526 problems covering
29 mathematical skills was divided into 1,220 training and
306 validation samples using stratified sampling with seed 42.
Shared answer extraction and normalization utilities ensure
consistent evaluation. All comparisons use the same validation
split and canonical exact-match accuracy.

**Prompting.** Gemma-3-4B-it and MamayLM-4B were evaluated
using zero-shot, concise Chain-of-Thought (CoT), and skill-aware
few-shot prompting. Initial verbose CoT responses caused
extraction failures. Shorter instructions and an increased
generation budget improved answer completeness. Few-shot
prompting uses three examples per skill, selected exclusively
from training data.

**Tool use.** Gemma generates mathematical expressions and
expected answer formats. A restricted mathematical executor
evaluates expressions and normalizes results. Unit tests
verify expression execution and parsing.

**Knowledge distillation.** Qwen3-8B generated solutions for
1,220 training problems. Answer verification retained 1,165
solutions (95.49%). Another 28 rounding solutions were
generated algorithmically, producing 1,193 SFT examples
(97.79% retention). No validation or test samples were used
for fine-tuning.

**Fine-tuning.** Gemma was trained using QLoRA with 4-bit
NF4 quantization, FP32 computation, and assistant-only loss
masking. Approximately 0.69% of model parameters were
trainable. Training took 42.52 minutes on a Tesla T4.

**Final inference.** Validation experiments investigated
majority voting, skill-based routing, leave-one-out routing,
and an oracle upper bound. Computational constraints led
to selective few-shot routing: 538 predictions for AVG,
EQ-MUL, U-MASS, and WORD-2 use base Gemma with few-shot
prompting; the remaining 3,023 use QLoRA.

## Results and Error Analysis

Few-shot achieved the strongest standalone prompting
accuracy (93.46%). Tool use performed worse (80.72%)
due to expression generation, execution, and formatting
failures. Few-shot produced 16 mathematical errors, two
formatting errors, and two parsing failures.

QLoRA improved exact-match accuracy to 95.42%
(+1.96 percentage points), with four additional mathematically
equivalent but incorrectly formatted predictions. Remaining
weaknesses included divisibility, fraction reduction,
rounding, and decimal operations.

Exploratory majority voting and skill-based routing achieved
97.71% and 98.69% numerical accuracy. However, leave-one-out
routing achieved only 96.41%, indicating potential overfitting.
These numerical results are not directly comparable to
official exact-match accuracy.

Final selective routing achieved 96.73% exact-match validation
accuracy and 94.662% public leaderboard accuracy.

Both final Kaggle submissions are selected:

- `submission (1).csv` — QLoRA: 94.382%.
- `submission_selective.csv` — selective routing: 94.662%.

## Conclusion

Skill-aware prompting and response-based knowledge
distillation improved Gemma's performance. Selective routing
achieved the best submitted result. Limitations include
mathematical and formatting errors, computational constraints,
and potentially optimistic validation-based routing selection.
Private leaderboard performance remains unknown.

## Reproducibility

Run notebooks 01–07 using Kaggle, Tesla T4 GPUs, competition
data, and intermediate artifacts described in the README.
A complete rerun after notebook cleanup has not been performed.

- [Source code and execution instructions](https://github.com/TanyaaMoroz/ucu-ai-hw4)
- [Published LoRA adapter and model card](https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora)

## Appendix

### A. Validation Results

All results use the same 306 validation samples.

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
| Gemma | Selective Routing | **96.73%** |

### B. QLoRA Training Configuration

| Parameter | Value |
|---|---|
| Base model | Gemma-3-4B-it |
| Teacher model | Qwen3-8B |
| SFT examples | 1,193 |
| Quantization | 4-bit NF4, double quantization |
| Compute dtype | FP32 |
| LoRA rank / alpha | 16 / 32 |
| LoRA dropout | 0.05 |
| Learning rate | 1e-4 |
| Epochs | 1 |
| Batch size | 1 |
| Gradient accumulation | 8 |
| Maximum sequence length | 1024 |
| Optimizer steps | 150 |
| Loss masking | Assistant-only |
| Trainable parameters | 29,802,496 |
| Training time | 42.52 min |

### C. Exploratory Ensemble Results

| Strategy | Numerical Accuracy |
|---|---:|
| Tool Use | 81.70% |
| Few-shot | 94.12% |
| QLoRA | 96.73% |
| Majority Voting | 97.71% |
| Skill-based Routing | 98.69% |
| Leave-One-Out Routing | 96.41% |
| Oracle Upper Bound | 99.67% |

The oracle represents an upper bound using ground-truth-based
selection, not a deployable inference strategy. Full majority
voting and tool-based routing were not used for final test
submissions.

### D. Error Analysis

| Error category | Gemma Few-shot |
|---|---:|
| Mathematical errors | 16 |
| Formatting errors | 2 |
| Parsing failures | 2 |
| Total errors | 20 |

| QLoRA evaluation | Result |
|---|---:|
| Exact-match correct | 292 / 306 |
| Numerically correct | 296 / 306 |
| Formatting discrepancies | 4 |
| Remaining numerical errors | 10 |

### E. Per-Skill Evaluation and Experimental Artifacts

Detailed accuracy across mathematical skills, experiment
configurations, and evaluation metrics:

- [Baseline inference results](https://github.com/TanyaaMoroz/ucu-ai-hw4/tree/main/results/baseline)
- [Prompting experiments](https://github.com/TanyaaMoroz/ucu-ai-hw4/tree/main/results/prompting)
- [Tool use results](https://github.com/TanyaaMoroz/ucu-ai-hw4/tree/main/results/tool_use)
- [Teacher generation results](https://github.com/TanyaaMoroz/ucu-ai-hw4/tree/main/results/teacher)
- [QLoRA evaluation](https://github.com/TanyaaMoroz/ucu-ai-hw4/tree/main/results/qlora)
- [Final inference results](https://github.com/TanyaaMoroz/ucu-ai-hw4/tree/main/results/final)

### F. Final Kaggle Submissions

| Strategy | Validation Exact Match | Public Score |
|---|---:|---:|
| Standalone QLoRA | 95.42% | 94.382% |
| QLoRA + Selective Few-shot | 96.73% | **94.662%** |

## References

- [Kaggle competition](https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026)
- [Gemma-3-4B-it](https://huggingface.co/google/gemma-3-4b-it)
- [MamayLM-4B](https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0)
- [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [Hugging Face Transformers](https://github.com/huggingface/transformers)
- [PEFT](https://github.com/huggingface/peft)
- [QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/abs/2305.14314)
