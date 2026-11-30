---
title: "What a proof can teach the next AI researcher"
subtitle: "The Riemann proof, a sunflower bound, and an experiment in passing improvements from one math model to the next."
catalog_id: ASI-2026-003
date: 2026-11-29
permalink: /briefings/proofs-and-self-improvement/
description: A November field report on AI-assisted mathematics and recursive self-improvement, with a reproducible study design for testing whether an edited model becomes a better editor.
---

Imagine receiving a proof so large that you cannot read it, followed a week later by a shorter proof of precisely the same statements. Which pieces would you give the next mathematician? November made that a practical question. It also gave us an early experiment in which the thing passed on to the next researcher was a change to the researcher itself.

## What happened to the Riemann hypothesis?

Prime numbers appear at irregular intervals. Mathematicians study that irregularity through the zeta function, whose zeros enter formulas for counting primes. The Riemann hypothesis says that every nontrivial zero has real part ½. Checking the first three zeros, as on our homepage, gives three examples. A proof must cover infinitely many, including any zero we might have overlooked. [Mathematical background](https://dlmf.nist.gov/25.10)

On November 20, Levent Alpöge released a proof developed with Claude, expressed in Lean, a language in which a computer can check each inference. Two questions mattered immediately. Did the final declaration say what mathematicians mean by the Riemann hypothesis? And did the derivation establish that declaration from the permitted axioms? On November 21 the Lean FRO and Mathlib Initiative reported checking both, using independent builds, statement comparison and multiple proof checkers. The release also treats Dirichlet L-functions, a particular family relevant to how primes fall into arithmetic progressions. [Author’s account](https://alpo.ge/remark.pdf) · [Verification statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)

On November 25, Luke Sernau and collaborators released shorter versions. Andrew Sutherland published the results of checking them against the same five conclusions. That gave the community two artifacts with different uses. The original preserves the discovery. The shorter versions make it easier to trace dependencies, isolate a lemma and ask where else it applies. A first contribution is within reach of a reader who can follow one definition. [Verification files for the shorter editions](https://math.mit.edu/~drew/shortgrh/) · [Research note and first project]({{ '/library/alpoge-riemann-proof/' | relative_url }})

## Start with a handful of sets

The sets {a, b}, {a, c} and {a, d} look like a sunflower. Every pair shares the same core, {a}, and the remaining elements form disjoint petals. The Erdős–Rado question asks how many small sets it takes to force such a pattern. OpenAI’s November 24 manuscript gives an exponential bound in the maximum set size for each fixed number of petals. Its Lean artifact covers the existence of a bound for sets of equal size. The paper goes further in estimating the bound. [Manuscript and formalization](https://github.com/openai/math/blob/main/preprints/An-exponential-bound-for-sunflowers-November-24-2026/README.md)

Here is a piece you can check on paper. Take sets of unequal sizes and pad each one to the same size using fresh elements unique to that set. The padding changes no pairwise intersection. If the padded family has a sunflower, removing the padding recovers one in the original family. Writing down that little bridge between two statements is the kind of mathematical work a second researcher can reuse. [Sunflower research note]({{ '/library/openai-sunflower-bound/' | relative_url }})

For a measure of how often a solver succeeds, we need the problems it attempted as well as the successes. Epoch selected 68 conjectures that were open in August. Its initial fixed-budget run recorded two solutions for GPT-6 Astra. In the evaluation published November 17, Epoch obtained seven solutions from GPT-6.2 Astra at $300 per problem. One was previously unknown. Keeping the proof, its first public date, and the cost of the attempt together makes the comparison interpretable. [Epoch’s protocol](https://epoch.ai/benchmarks/frontiermath-erdos) · [November evaluation, §2.1.3.2.2](https://deploymentsafety.openai.com/gpt-6-2-astra-sol)

## When the improvement is inherited

In SELFWRITE, a model examined its mathematical attempts and wrote candidate edits to its own weights. A validation set determined which edit to accept. The edited model then proposed the next edit. Zhang and Li report four accepted rounds. On a separate 500-problem test, four attempts per problem produced at least one correct answer on 424 problems for the final model, up from 413 for the original. Those counts describe solving ability. The experiment also leaves us with an edited model whose ability to *make further improvements* can be measured. [SELFWRITE, Table 2](https://arxiv.org/html/2611.29513v1#S5) · [Research note]({{ '/library/rsi-improving-the-improver/' | relative_url }})

This is where mathematics gives recursive self-improvement (RSI) an experimental foothold. A proof checker can judge a proposed solution. A separate experiment can judge whether an inherited method helps produce better solvers. Duan and colleagues call attention to this distinction in their survey of RSI. A system can inherit an improvement procedure before we know how effective that procedure will be on the next task. [RSI survey]({{ '/library/rsi-research-agenda/' | relative_url }})

## A project to try: compare two generations of editors
{: #experiment}

**Question.** Given the same starting solver, can a successor discover a more useful change than its parent? Here is a proposed study that a small team could run with an editable proof-search strategy. A strategy might choose which previously proved lemmas to try first. Keeping that strategy in a text file makes each change easy to inspect.

1. **Prepare three problem sets.** Use one for developing the editors, another for choosing their proposed changes, and a sealed set of fresh theorem families for the final comparison. Record the statements, allowed axioms and checker version before running the experiment.
2. **Freeze a common starting solver.** Give the parent editor and its successor identical copies, the same visible examples, and the same time, tokens and checker-call allowances. Only the editor differs. Also run the unchanged solver on the same test problems.
3. **Measure what the editors produce.** Freeze each edited solver, then test all three on the sealed statements. Count accepted proofs, time to the first accepted proof and total cost, including rejected edits. Repeat with paired seeds. Publish wins and losses by problem family so readers can see whether a single family drives the result.
4. **Try inheritance once more.** Let the successor revise its own editing instructions using only the development set. Freeze those instructions as a third editor. Repeat the common-start comparison on a newly sealed family and charge the revision cost to that editor. A gain that persists here is evidence for a reusable improvement method under these conditions.

A useful first deliverable is a results table with one row per theorem and links to the checker outputs. Even a tie tells the next team something specific about the value of the inherited method at that budget. <a href="{{ '/assets/research/editor-transfer.txt' | relative_url }}" download>Download the experiment worksheet (.txt)</a>

## Where these results meet everyday research

Infrastructure provides a second place to look for compounding gains. Infrathon’s authors report that 135 of 150 optimization runs improved again in the second half of their time budget. Their released trajectories make a concrete project possible today: pick one workload and see whether the ranking changes when every run gets half the time. [Infrathon trajectories and first analysis]({{ '/library/infrathon/' | relative_url }})

The next question is how much of a research project benefits. OpenAI’s internal measurements cover work researchers chose to delegate. METR’s time horizons estimate the duration of human tasks that agents can finish at a specified success rate. Alongside proof artifacts and editor comparisons, these measurements give us several ways to study the same ambition: shorten the time between asking a good question and handing the next researcher something dependable. [OpenAI’s internal study]({{ '/library/research-acceleration-jagged-frontier/' | relative_url }}) · [METR’s Q4 evaluation]({{ '/library/metr-q4-horizons/' | relative_url }})
