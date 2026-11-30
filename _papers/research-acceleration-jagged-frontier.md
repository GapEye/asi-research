---
title: "Research acceleration: The jagged frontier"
catalog_id: ASI-LIB-055
date: 2026-11-18
track: technical
area: automated-ai-rd
kind: paper
status: internal research report
open_question: "Which gains on delegated research tasks translate into shorter times from proposing an experiment to independently validating its result?"
authors:
  - OpenAI
abstract: >-
  OpenAI estimated that its agents completed 46% of delegated tasks requiring
  two to four hours of human work without intervention in October, up from 23%
  in March. Performance varied substantially by task.
external_url: https://openai.com/index/research-acceleration-jagged-frontier/
---

The report follows tasks OpenAI researchers chose to delegate. The duration categories estimate the time a human would have needed. Among tasks in the four-to-eight-hour category, estimated autonomous success moved from 13% in March to 35% in October.

A separate breakdown for August 1 through October 18 helps locate bottlenecks. Monitoring training runs had an estimated 79% autonomous success rate. Writing inference and serving code reached 25%. The time saved on a research project therefore depends both on which tasks it contains and on which ones hold up later work. Staff choices about what to delegate also affect the sample.

## A first measurement

For one small research project, log every task, including work the researcher keeps. For each delegated task, record review time, rework and whether its output survived an independent check. Compare time to a verified result with the headline completion rate. The [September report](https://openai.com/index/research-acceleration-view-inside-openai/) describes the earlier measurement approach.
