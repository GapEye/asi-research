---
title: "An exponential bound for sunflowers"
catalog_id: ASI-LIB-059
date: 2026-11-24
track: technical
area: ai-for-science
kind: paper
status: preprint with a formalized existence bound
open_question: "Can the explicit dependence of the exponential base on the number of petals be derived in the released Lean development?"
authors:
  - OpenAI
abstract: >-
  An OpenAI preprint reports a bound on how large a family of small sets can get before
  it must contain a sunflower. Its Lean artifact establishes the existence of an exponential
  bound for uniform sets. The paper also gives a quantitative estimate for its base.
external_url: https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/README.md
code_url: https://github.com/openai/math/blob/main/lean/OAI/Combinatorics/Sunflower/FixedBase.lean
---

The three sets {1, 2}, {1, 3} and {1, 4} form a sunflower. Each pair intersects in the same core, {1}. The Erdős–Rado sunflower conjecture asks how large a family must grow before such a pattern is unavoidable.

For each fixed petal count *r* of at least three, the November 24 OpenAI manuscript reports a constant *B* depending only on *r*. Any family containing more than *B*<sup>*k*</sup> distinct sets, each with at most *k* elements, must contain an *r*-petal sunflower. The base works across set sizes and ground sets. [Manuscript and statement of Theorem 1.1](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/README.md)

## Where the formal check reaches

The release includes a Lean theorem, `erdosRadoSunflower`, for finite families in which each set has exactly *k* elements. It proves the existence of a suitable base for each petal count. The quantitative estimate for how that base grows with *r* is in the manuscript. The repository attributes the work to an unnamed internal OpenAI model. The formalization scope is documented by the authors; this entry does not record an independent check. [Lean declaration](https://github.com/openai/math/blob/main/lean/OAI/Combinatorics/Sunflower/FixedBase.lean) · [Formalization scope](https://github.com/openai/math/blob/main/lean/docs/379.md) · [Release methodology](https://github.com/openai/math)

## A first research task

Work out the reduction from sets of size at most *k* to sets of size exactly *k*. Pad each short set with fresh elements unique to that set. Show why this preserves every pairwise intersection, then write a lemma that transports a sunflower back to the original family. The result would connect the formal theorem’s uniform-family hypothesis to the manuscript’s statement.
