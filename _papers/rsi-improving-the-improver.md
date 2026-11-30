---
title: "SELFWRITE: a math model edits its own weights"
catalog_id: ASI-LIB-060
date: 2026-11-22
track: technical
area: agents-self-improvement
kind: paper
status: research preprint
open_question: "At equal compute, does an edited successor produce better updates to a fresh model than the original editor?"
authors:
  - Linghua Zhang
  - Yunhe Li
abstract: >-
  The authors report that a 27-billion-parameter model wrote four successive
  updates to its own weights. Its accuracy improved on held-out math problems,
  and each updated model could propose the next edit.
external_url: https://arxiv.org/abs/2611.29513v1
---

The experiment starts with Qwen3.8-27B. After inspecting its attempts at math problems, the model writes candidate changes to its own weights. A separate set of 500 problems determines which change to keep. The updated model inherits the change and takes over as editor. Four rounds produced accepted edits. In the fifth, the model kept its existing weights.

## What improved?

The authors set aside another 500 DAPO-Math problems for the final comparison. They sampled four answers per problem. The fraction of correct answers rose from 76.30% to 77.75%. Counting a problem as solved if any attempt succeeded, the score rose from 82.60% to 84.80%, or 11 additional problems solved. Both figures come from the same test set. [Results and protocol, Table 2](https://arxiv.org/html/2611.29513v1#S5).

## Why it matters for recursive self-improvement

A successful change persisted in the model that proposed the next change. This gives researchers a way to study inheritance directly. The remaining question concerns editing ability. Give the original editor and a successor the same fresh starting model, the same compute budget, and new math tasks. Compare the held-out performance of the models they produce.
