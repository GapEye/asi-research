---
title: "FrontierMath Erdős"
catalog_id: ASI-LIB-058
date: 2026-09-01
track: technical
area: evals-control-governance
kind: benchmark
status: fixed-budget evaluation
open_question: "How much of the improvement persists on problems whose first published solutions appeared after each model’s training cutoff?"
authors:
  - Tom Adamczewski
  - Thomas F. Bloom
abstract: >-
  Epoch AI tests whether an agent can prove or refute each of 68 mathematical conjectures
  within a fixed budget. The September evaluation recorded two successes for GPT-6 Astra.
  A November evaluation recorded seven for GPT-6.2 Astra.
external_url: https://epoch.ai/benchmarks/frontiermath-erdos
code_url: https://github.com/epoch-research/LeanOpenProblems
---

Epoch AI announced FrontierMath Erdős on September 1. Thomas Bloom selected 68 conjectures for their interest and difficulty from problems still open in August. Every initial model got one autonomous attempt per conjecture, up to 72 hours and $300 in inference. Its submission had to pass a separate checker for a formal Lean proof or refutation. The September 6 paper describes the selection and grading protocols. [Launch and initial runs](https://epoch.ai/latest/announcing-frontiermath-erdos) · [Benchmark paper](https://arxiv.org/abs/2609.25050)

## Reading the scores

GPT-6 Astra solved two of the 68 on the official September run. The four other systems in that run solved zero. Astra also solved further problems during exploratory attempts with changed settings and budgets. Epoch publishes these attempts separately, which makes it possible to compare models at a common budget. [Initial results and additional attempts](https://epoch.ai/latest/announcing-frontiermath-erdos)

In the external evaluation published on November 17, Epoch obtained seven verified solutions from GPT-6.2 Astra at $300 per problem. One of those problems had no previously known solution at that point. As individual solutions become public, the date of each model’s training data matters for interpreting its score. [GPT-6.2 system card, §2.1.3.2.2](https://deploymentsafety.openai.com/gpt-6-2-astra-sol) · [Problem histories](https://epoch.ai/benchmarks/frontiermath-erdos)

## A first research task

Pick one solved conjecture from Epoch’s results table. Record the first public solution date, the evaluation date, the model’s documented training cutoff if available, and whether the run used the standard budget. Link the transcript and Lean statement. Another reader can use that record to decide what evidence the attempt provides about discovery, proof reconstruction and cost.
