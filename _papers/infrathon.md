---
title: "Infrathon: long-horizon AI infrastructure optimization"
catalog_id: ASI-LIB-056
date: 2026-11-09
track: technical
area: automated-ai-rd
kind: benchmark
status: preprint and public trajectories
open_question: "At equal GPU cost, which infrastructure tasks benefit more from extending one agent run than from starting several independent attempts?"
authors:
  - Zhengyu Hu
  - Zheyuan Xiao
  - Yike Wang
  - Hamish Ivison
  - Haoyu Wang
  - Yige Yuan
  - Rulin Shao
  - Yuetai Li
  - Niqi Lyu
  - Yicheng Ding
  - Shu Yang
  - Zhichen Zeng
  - Banghua Zhu
  - Jiaxin Pei
  - Kaize Ding
  - Pradeep Dasigi
  - Dan Roth
  - Hannaneh Hajishirzi
  - Noah A. Smith
  - Teng Xiao
  - Radha Poovendran
abstract: >-
  Across 150 agent runs on infrastructure optimization tasks, 135 found further
  improvements in the second half of their time budget. Relative model rankings
  changed with the evaluation cutoff.
external_url: https://arxiv.org/abs/2611.11995
code_url: https://github.com/InfrathonX/Infrathon
---

Hu and colleagues evaluated six models on 25 optimization tasks drawn from real machine-learning systems. Agents had up to 24 hours to submit improvements. A separate judge checked submissions on held-out workloads. The recorded score was the best valid submission within the budget.

The authors report further gains in 135 of 150 runs during the latter half of the allotted time. Some agents also stopped early or relied on local tests that failed to predict the judge’s result. These observations measure progress against an existing engineering objective. Choosing the objective and deciding whether its gains transfer to another system remain separate research questions.

## A first replication

Choose one task from the [public trajectories](https://infrathonx.github.io/). For each model, plot its best validated score at one quarter, one half and the full budget. Include attempts that never improved the baseline. The resulting plot shows how much a model comparison depends on when the evaluator stops the clock.
