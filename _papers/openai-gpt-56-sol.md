---
title: "GPT-5.6 Sol Preview"
catalog_id: ASI-LIB-021
date: 2026-06-26
track: technical
area: frontier-models
kind: model-release
featured: false
status: historical model release
open_question: "How much of Sol's reported long-horizon improvement comes from base-model capability versus extra reasoning compute and subagent orchestration?"
authors:
  - OpenAI
abstract: >-
  OpenAI's GPT-5.6 preview introduces Sol as a next-generation frontier model,
  with Terra and Luna positioned as lower-cost members of the same family.
external_url: https://openai.com/index/previewing-gpt-5-6-sol/
hero_image: /assets/img/library/openai-gpt-56-sol.jpg
hero_image_alt: "OpenAI GPT-5.6 Sol preview graphic comparing Sol, Terra, and Luna"
hero_image_credit: "Preview graphic supplied by the site owner"
hero_image_url: https://openai.com/index/previewing-gpt-5-6-sol/
---

GPT-5.6 Sol belongs in the library because the release is explicitly framed
around long-horizon work. OpenAI describes a new `max` reasoning effort for Sol
and an `ultra` mode that uses subagents for complex work.

## Signals to track

- Agentic coding: OpenAI reports a new state of the art on Terminal-Bench 2.1.
- Scientific work: the post reports stronger GeneBench results than GPT-5.5
  while using fewer tokens.
- Productization: the family separates flagship capability, balanced cost, and
  fast inference into Sol, Terra, and Luna.

## ASI relevance

This is a frontier-model drop where the interesting feature is not just answer
quality. It is the shift toward models that budget deeper reasoning, coordinate
subagents, and operate inside tool-heavy workflows. Those are exactly the
ingredients that make AI R&D automation compound.

Source trail: OpenAI also announced the preview on
[X](https://x.com/OpenAI/status/2070555272230384038).

_Editorial update, 3 September 2026:_ GPT-5.6 remains an important transition
in the site's chronology, but it is no longer the frontier reference point.
See [GPT-6 Astra]({{ '/library/openai-gpt-6-astra/' | relative_url }}) for the
current signal.
