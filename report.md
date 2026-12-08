---
title: "Homework 4 — Ukrainian School Math with Small Language Models"
author: Tetiana Moroz
course: Artificial Intelligence · UCU
date: 2026-12-08
---

## Introduction

The objective of this project is to improve the ability of small
open language models to solve grade-5 mathematical problems
in Ukrainian. The dataset covers 29 mathematical skills,
including arithmetic, fractions, decimals, geometry, equations,
and word problems.

The project evaluates Gemma-3-4B-it and MamayLM-4B through
prompting experiments, mathematical tool use, knowledge
distillation, and QLoRA fine-tuning.

## Method

### Data Preparation and Evaluation

The 1,526 labeled problems were divided into a fixed
stratified training split of 1,220 samples and a validation
split of 306 samples using random seed 42.

All experiments use the same validation split. Exact-match
accuracy after canonical answer normalization is the primary
evaluation metric. Numerical equivalence is used separately
to identify formatting-related errors.

### Prompting Experiments

Three prompting strategies were evaluated for both models:
zero-shot, concise Chain-of-Thought (CoT), and skill-aware
few-shot prompting.

The initial verbose CoT prompt caused answer extraction
failures. Shorter reasoning instructions and an increased
generation token budget improved answer completeness.

Few-shot prompting provides three examples per mathematical
skill, selected exclusively from the training split.
This approach achieved the strongest prompting baseline.

### Mathematical Tool Use

An alternative pipeline instructs Gemma to generate a
mathematical expression and specify the expected answer format.
A restricted Python executor evaluates the expression and
normalizes the result.

Standalone tool use performed worse than few-shot prompting
because of incorrect expression generation, execution failures,
and formatting errors. It was therefore not included in the
final test submissions.

### Knowledge Distillation and QLoRA

Qwen3-8B was used as a teacher to generate mathematical
solutions for the 1,220 training problems. Generated answers
were checked against the reference answers.

A total of 1,165 teacher-generated solutions passed verification.
An additional 28 rounding solutions were generated
algorithmically for training purposes, producing a final
SFT dataset of 1,193 examples.

Gemma-3-4B-it was fine-tuned using QLoRA with 4-bit NF4
quantization, double quantization, and FP32 computation.
Assistant-only loss masking was applied during supervised
fine-tuning.

The model was trained for one epoch on a Tesla T4 GPU,
taking 42.52 minutes.

### Final Inference

Two final submission strategies were implemented:

1. Standalone QLoRA inference for all 3,561 test problems.
2. Selective routing combining 3,023 QLoRA predictions
   with 538 skill-aware few-shot predictions.

Few-shot prompting was selected for AVG, EQ-MUL, U-MASS,
and WORD-2 based on validation performance. QLoRA was
used for all remaining skills.

Full majority voting and three-method routing were explored
on validation but were not completed on the test set due
to computational constraints and session interruptions.

## Results

### Validation Performance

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
| Gemma | QLoRA + Selective Few-shot | 96.73% |

Fine-tuning improved exact-match accuracy by 1.96
percentage points over the best prompting baseline.

Selective routing increased validation accuracy from
292 to 296 correct predictions out of 306.

The routing rules were selected using the same validation
split, so this improvement may overestimate generalization
to unseen data.

### Error Analysis

Remaining QLoRA errors were associated with divisibility,
GCD and LCM, fraction reduction, unit conversion,
rounding, equations, averages, and word problems.

QLoRA achieved 96.73% numerical equivalence accuracy
compared with 95.42% exact-match accuracy, indicating
that four additional predictions were mathematically
correct but used an incorrect answer format.

Detailed per-skill results and error analyses are included
in the experiment notebooks.

### Kaggle Results

| Selected Submission | Strategy | Public Accuracy |
|---|---|---:|
| submission (1).csv | Standalone QLoRA | 94.382% |
| submission_selective.csv | QLoRA + Selective Few-shot | 94.662% |

Both submissions are selected for final evaluation
on Kaggle's private leaderboard.

## Conclusion

Skill-aware few-shot prompting and knowledge distillation
combined with parameter-efficient fine-tuning substantially
improved Gemma's mathematical performance.

The final selective routing strategy achieved 96.73%
exact-match validation accuracy and 94.662% public
leaderboard accuracy.

The main limitations are remaining mathematical and
formatting errors, computational constraints, and potential
overfitting of routing decisions to the validation split.

## Reproducibility

The seven experiment notebooks are available in the
[notebooks directory](https://github.com/TanyaaMoroz/ucu-ai-hw4/tree/main/notebooks).

Run the notebooks in numerical order, starting with
data preparation. The experiments were conducted
in Kaggle using Tesla T4 GPUs.

The trained adapter and its model card are publicly
available on [Hugging Face](https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora).

The notebooks document data preparation, prompting,
tool use, teacher generation, fine-tuning, evaluation,
and final submission construction.

## Appendix

### QLoRA Training Configuration

| Parameter | Value |
|---|---|
| Base model | google/gemma-3-4b-it |
| Teacher model | Qwen/Qwen3-8B |
| SFT samples | 1,193 |
| Quantization | 4-bit NF4 |
| Compute dtype | FP32 |
| LoRA rank | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.05 |
| Learning rate | 1e-4 |
| Epochs | 1 |
| Batch size | 1 |
| Gradient accumulation | 8 |
| Maximum sequence length | 1024 |
| Optimizer steps | 150 |
| Trainable parameters | 29,802,496 |
| Training time | 42.52 minutes |

### References

- [Kaggle competition](https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026)
- [Gemma-3-4B-it](https://huggingface.co/google/gemma-3-4b-it)
- [MamayLM-4B](https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0)
- [Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- [PEFT](https://github.com/huggingface/peft)
- [QLoRA paper](https://arxiv.org/abs/2305.14314)
- [Published LoRA adapter](https://huggingface.co/tttanyamoroz/gemma-3-4b-ukrainian-math-qlora)
