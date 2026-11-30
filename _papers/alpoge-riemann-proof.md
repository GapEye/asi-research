---
title: "A Lean proof of the Riemann hypothesis"
catalog_id: ASI-LIB-057
date: 2026-11-20
track: technical
area: ai-for-science
kind: paper
status: independently checked formal proof
open_question: "Which intermediate lemmas in the compact proof can number theorists explain and reuse in another argument?"
authors:
  - Levent Alpöge
abstract: >-
  Levent Alpöge and Claude developed a proof about the zeros of the Riemann zeta function
  and Dirichlet L-functions. Independent checkers matched the classical result to Mathlib’s
  existing statement of the Riemann hypothesis. A shorter proof preserves all five checked conclusions.
external_url: https://alpo.ge/remark.pdf
code_url: https://github.com/lsernau/grh-lean
---

The distribution of prime numbers is closely tied to where the Riemann zeta function equals zero. The Riemann hypothesis places every nontrivial zero on the line with real part one half. On November 20, Levent Alpöge released a Lean proof developed with Claude. The archive also establishes the corresponding critical-strip result for Dirichlet L-functions, which arise when studying primes in arithmetic progressions. Alpöge describes guiding the transition from a toy setting to the full problem. [Author’s account](https://alpo.ge/remark.pdf)

## What independent checkers established

On November 21 the Lean FRO and the Mathlib Initiative certified the classical Riemann hypothesis result. Independent builds reproduced the same proof export. Two comparison tools matched the conclusion to the existing Mathlib statement, and several kernels accepted the exported proof. Andrew Sutherland’s verification record lists the exact five statements, including the scope of the Dirichlet result. [Joint verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) · [Original verification files](https://math.mit.edu/~drew/grh/)

On November 25 Luke Sernau and collaborators released two shorter editions. Sutherland reports that both proved the same five statements and passed sandboxed builds, statement comparison and independent proof checks. The compact edition contains 76,149 lines of Lean code when comments and blank lines are excluded. This gives researchers a smaller argument to study. [Shorter proof and verification logs](https://math.mit.edu/~drew/shortgrh/)

## A first research task

Start with the five statements in the original verification record. Explain exactly which zeros the classical statement excludes and where the real-part restriction appears in the Dirichlet statement. Compare your account with the shorter edition’s declarations. A one-page annotated statement, with a link to each hypothesis, gives the next reader a way to check your interpretation.
