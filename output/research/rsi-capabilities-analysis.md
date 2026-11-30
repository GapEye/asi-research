# Recursive Self-Improvement: Capabilities and Experiments

**Assessment.** The strongest research opportunity in *The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement* is to make improvement capacity a measurable, transferable property of an AI system. The paper supplies a useful vocabulary for this objective and surveys promising components. It does not demonstrate a generally accelerating, end-to-end RSI system. A small team should pursue a narrower result: an inherited improvement procedure that produces better successors on fresh problems at matched total cost, then establish whether that advantage survives repeated generations.[^1]

This report analyzes the supplied 75-page version, arXiv:2609.11873v1, by Yi Duan and colleagues, dated September 10, 2026. The research program assumes API access and a few GPUs. Its scope is capability acquisition, research productivity, transfer, and computational efficiency. Experimental controls below serve to distinguish actual capability gains from measurement artifacts. Proposed experiments and thresholds are research designs, not completed results or performance forecasts.

## 1. The paper's central contribution

### The improvement loop as the unit of analysis

The paper asks what changes, what survives, and how the changed system participates in the next round. This is more useful than classifying systems solely by whether they use reinforcement learning, code generation, memory, or evolutionary search. The same technique can improve a single answer, a persistent task-solving agent, or the procedure that creates future agents. Those are different empirical claims.[^1]

Consider a research agent that discovers a faster data loader. The immediate result is a better program. Incorporating that loader into future research makes the infrastructure persistently more efficient. If the agent then learns a reusable policy for finding data-loading bottlenecks, its future search may improve. Testing that last proposition requires evaluating later experiments, not just timing the original loader.

The survey separates the **target** being changed from the **improver** proposing changes, the **verifier** selecting candidates, and the **successor** inheriting accepted state. Its strongest distinction is between **structural recursion**, where an altered improvement mechanism is reused, and **effective recursion**, where that mechanism demonstrably produces better successors under comparable resources. This distinction should determine the research program's primary endpoint.[^1]

### The autonomy taxonomy

| Level | Decision or state added | Observable capability evidence |
| --- | --- | --- |
| B0: task-local refinement | Revise an answer within an episode | A better current output; no persistent cross-task update |
| L1: improvement execution | Execute a prescribed persistent update | A retained change affects later independent tasks |
| L2: improvement strategy | Choose which intervention to attempt | Failure evidence changes the selected repair, training recipe, or harness edit |
| L3: experience acquisition | Choose what to learn from next | Current learner state changes the next practice distribution |
| L4: environment adaptation | Retain adaptations from ongoing use | New operational evidence changes later behavior across tasks and shifts |
| L5: meta-improvement | Revise the mechanism producing future updates | An inherited improver, selector, or evaluator governs later improvement |

Source: Sections 2.2 and 3 of the supplied paper. These labels describe responsibility, not the size of a capability gain.[^1]

**Analytical judgment:** use this taxonomy as a checklist of mechanisms, rather than a mandatory engineering staircase. Offline improver evolution can exhibit a specific L5 mechanism without first demonstrating continuous deployment adaptation. A capable L2 search system may outperform an ineffective L5 prototype. The paper itself qualifies classifications by the particular loop and distinguishes autonomy from effectiveness.

For our experiments, record an explicit capability vector: task solving; diagnosis; experiment selection; experience acquisition; persistent reuse; successor generation; and resource allocation. Separately record which of these mechanisms can change. A single maximum-level label would conceal the bottleneck we need to improve.

## 2. Evidence audit

### HCI describes historical headroom closure, not RSI effectiveness

The paper constructs trajectories from 393 eligible model-benchmark observations. It groups scores by compatible evaluation protocols, takes weighted source consensuses, and normalizes each benchmark against its entry-year frontier. For a score s and entry frontier F, its Headroom-Closed Index is:[^1]

```text
HCI = 100 * (s - F) / (100 - F)
```

Here F is the first-year 90th-percentile model score. Annual benchmark frontiers also use the 90th percentile, and domain aggregation weights benchmark families by the square root of model coverage. Source weights are heuristic adjustments: 3, 2.5, 2, and 1 for different source classes, with a further 0.75 factor on first-party reports. The latest-model audit admits 17 of 33 candidate results and excludes 16 from linked trajectories because protocols cannot be defensibly reconciled.[^1]

This is a reasonable attempt to avoid pooling incompatible raw scores. It still cannot establish that the differences between domains are caused by a missing RSI mechanism. Entry dates, starting frontiers, task ceilings, benchmark composition, reporting frequency, and evaluation budgets all influence HCI. Source weighting does not resolve contamination or correlated reports. Equal HCI values also do not imply equal underlying difficulty or economic value.

The denominator can amplify score noise near a ceiling. As a mathematical example, a one-point score increase produces 10 HCI points when F = 90, but only 2 when F = 50. This is a property of the normalization, not evidence about either domain. A robust reanalysis would vary entry years, source weights, family composition, and frontier estimators and report uncertainty at the benchmark-family level.

**Figure 3's post-2026 extension is stipulated.** Equation 4 sets each endpoint to:

```text
R_d = 100 - 0.22 * (100 - T_d,2026)
Illustrative gain = 0.78 * remaining headroom
```

Thus every domain closes 78% of its remaining normalized gap by construction. The figure is neither a measured RSI result nor a fitted forecast. It is useful as a motivation graphic, but its slopes and endpoints should not guide investment estimates. The raw observation table and coding records would be needed to reproduce HCI; the PDF alone does not provide that audit dataset.[^1]

### The most relevant empirical results

| Evidence | Reported result and scope | Capability inference and limit |
| --- | --- | --- |
| Theseus workspace pilot | Eight fixed model-harness configurations; 30 tasks; 1,280 rubrics. Clean versus noisy workspaces differ by 21.7-51.6 percentage points. | Environment state can dominate observed execution. This is not a multi-generation learning experiment. |
| Theseus reconstruction | Five fixed model-harness pairings; 30 tasks; 547 rubrics. A Collection Map plus Event Log adds 18.65-39.67 points. | Structured context is promising. Map and log effects, construction cost, and transfer of the reconstruction policy remain unresolved. |
| Humanlaya internal comparison | V0 versus V4 on 600 excluded task packages; same model, tools, and processing budget. Defect rate falls from 9.0% to 3.7%; handling time from 48 to 27 minutes. | Persistent improvements have practical value. Human review remains part of the loop; a frozen-improver comparison is missing. |
| Agent-Native Research Lab | ARA versus conventional papers: prior-work QA 93.7% versus 72.4%; RE-Bench reproduction 64.4% versus 57.4%. | Rich executable inheritance merits testing. Section 5.6 does not give sufficient sample, variance, and matched-information details for a strong causal conclusion. |

All four rows are reports in Sections 5.1, 5.3, and 5.6, not independently replicated measurements. Task packages or tasks are the statistical units; hundreds of correlated rubric items are not hundreds of independent trials.[^1]

The reconstruction results justify a concrete question: are expensive model failures actually failures of information access? They do not establish that an environment refiner learned to improve itself. Likewise, reduced human handling time is an operational benefit, but does not isolate how much came from autonomous meta-improvement versus reviewer-provided corrections. These are opportunities for cleaner experiments.

### Direct checks against related primary sources

**STOP** makes a language-model-assisted code improver modify itself. Its evolved procedure improves downstream program search, making it a direct precursor for our improver-transplant test. The base language model stays fixed. Its authors use a narrower meaning of full RSI than the survey's system-level definition; we should state our own system boundary explicitly.[^2]

**Darwin Gödel Machine** reports an increase from 20.0% to 50.0% on its SWE-bench evaluation subset and from 14.2% to 30.7% on full Polyglot. It retains agent lineages and improves agent code. These are not full SWE-bench leaderboard figures, and a fixed archive or parent-selection rule still leaves part of the improvement process external.[^3]

**HyperAgents** exposes task-agent and meta-agent code to modification and reports transfer of evolved meta-agents. Its longer transfer experiment reaches 0.640 versus 0.610 after 200 iterations; the reported difference is not statistically significant. Main experiments keep parent selection fixed. This supports bounded mechanism transfer while leaving reliable continued accumulation unresolved.[^4]

**AIDE2** reports retained research-harness improvements and transfer to external tasks. Weco explicitly says the stronger claim that an evolved outer improver improves search efficiency is not statistically significant. Its company disclosure is particularly useful because it separates improvements to a researcher from evidence that the researcher is better at creating future researchers.[^5]

**A-Evolve-Training** describes four autonomous rounds of post-training a 30B model, with inherited search policies and discovery logs. The reported public leaderboard result is 0.86 versus 0.87 for the top human submission at that time. Because leaderboard feedback helped redirect the search, it should not be treated as a wholly untouched final test of the entire adaptive campaign.[^6]

**Red Queen Gödel Machine** makes successor evaluation adaptive, with a fixed criterion inside each epoch and updates between epochs. Its reported coding and grading results motivate evaluator evolution. The formal argument is conditional on each epoch; it does not establish unrestricted improvement across changing utilities.[^7]

**Harness Updating Is Not Harness Benefit** distinguishes writing useful persistent artifacts from activating and following them. It reports that stronger base task capability does not translate monotonically into either ability. Treat its resource-allocation implication as a hypothesis to test on our models, not a universal rule that cheap evolvers are always sufficient.[^8]

**HELIX** is relevant to model-harness co-evolution, but its paper evaluates one harness-evolution round. Its portfolio coverage and generated training records do not themselves establish a completed, repeated model-training loop. This makes multiple controlled alternations, with model-harness swap tests, a substantive extension.[^11]

### Where the survey is strongest and weakest

Its strengths are mechanism decomposition, attention to inherited state, and unusually explicit qualifications around effective L5. Its limitations are heterogeneous evidence, inconsistent depth of documentation across industry cases, limited repeated-run results, and the absence of a quantitative theory predicting when feedback yields sustained improvement. Appendix A's counts describe the authors' survey corpus, not the prevalence or readiness of RSI in the field.[^1]

The broad system definition is both useful and easy to stretch. A program becomes relevant to RSI only if its retained change affects the system's future capability or improvement process. Faster external code that is never used again does not complete that link. Weight changes are unnecessary for an initial system-level result, but a claim about a stronger foundation model needs separate evidence.

## 3. Concepts to operationalize

| Concept | Operational interpretation | What to measure |
| --- | --- | --- |
| Persistent capability | Useful behavior survives reset and changes of task | Fresh-session and fresh-task success with inherited state |
| Improvement capacity | Ability to produce useful successors | Successor quality from identical starting systems and budgets |
| Metaproductivity | A parent's value as a source of descendants | Descendant gains with equal offspring-generation expenditure |
| Learning value | Expected future benefit of acquired experience | Actual transfer gain after a bounded update, not difficulty alone |
| Environment refinement | Make existing information and actions easier to use | Gains with model and harness frozen; construction and access costs |
| Evidence inheritance | Carry forward hypotheses, failed branches, code, and measurements | Reproduction, avoided repeated failures, and future experiment quality |
| Artifact activation | A relevant retained skill is invoked | Invocation rate conditional on independently labeled applicability |
| Faithful execution | An invoked procedure is followed successfully | Step adherence and final benefit, evaluated separately |
| Evaluator evolution | Improve selection information as candidates change | Candidate-ranking regret and downstream successor quality |
| Consolidation | Move useful experience into a cheaper persistent form | Performance, retrieval burden, inference cost, and forgetting |
| Cross-component attribution | Determine which component caused a failure | Controlled intervention effects and correct repair selection |
| Productive diversity | Preserve alternatives that enable later gains | New task coverage and descendant value under fixed archive cost |

These operational definitions synthesize the survey; the proposed measurements make them experimentally separable. The central resource is useful feedback: informative tasks, attributable interventions, sufficiently discriminating tests, and state that a successor can actually exploit.[^1]

### A compact formal model

Represent the retained system as X = (S, I, A, V, M, E): solver, improver, acquisition policy, internal evaluator, memory, and environment-construction policy. A round acquires experience, proposes an intervention, evaluates candidates, and inherits selected state. Any component may be the target, but its effect must be assessed where it is used.

Let Q(S; D_test) be fresh-task performance under a fixed solve-time resource cap. Let Run(I, S, D, B) return the successor produced by improver I from solver S, development experience D, and improvement budget B. Define:

```text
Delta_meta(B) = E[ Q(Run(I_t, S_0, D_new, B); D_test)
                 - Q(Run(I_0, S_0, D_new, B); D_test) ]
```

The expectation is over new task families and repeated independent campaigns. I_t and I_0 must start from the same S_0 and evidence. A positive result shows transferable improvement capacity. It does not by itself show that repeatedly evolving I_t will keep making this quantity larger.

Use a crossed solver-improver test to expose that distinction:

| | Initial improver I_0 | Evolved improver I_t |
| --- | --- | --- |
| Initial solver S_0 | Baseline successor search | Isolated transferred-improver effect |
| Evolved solver S_t | Stronger solver with old procedure | Combined system and interaction |

The difference between columns within the first row is the primary contrast. The difference of those column contrasts between rows measures interaction. If only the lower-right cell improves, the result may depend on a particular solver-improver pairing. If I_t carries a growing research memory, additionally cross old/new code with old/new memory to identify which carrier supplies the advantage.

### Why compounding is difficult

A better solver need not diagnose research bottlenecks better. A better diagnosis need not produce a useful experiment. A successful experiment may create a skill that is never retrieved. A useful skill may become redundant after a model update. Each link can limit the value of upstream progress.

A practical heuristic is to trace the chain from diagnosis to intervention, verification, inheritance, activation, and transfer. Measure conditional conversion rates at each link before adding complexity. This is a diagnostic framework, not a multiplicative law of intelligence growth.

Actual acceleration also depends on opportunity supply. Improved search can exhaust easy changes, while inference, training, and evaluation costs rise. Compare each generation's improver on identical fresh starting problems to avoid confusing shrinking headroom with declining meta-capability, or easier task selection with acceleration.

## 4. Experimental substrate and measurement

### Two complementary tracks

**Track A: executable agent research.** Start with small repositories, structured file workspaces, and local tool workflows. Tasks should require several dependent steps and have executable end conditions: fix a transformation library, reconcile inconsistent files, recover from a changed API schema, or construct and test a data-processing pipeline. Use documented task families with held-out implementations and transformations. Include realistic repository tasks after the inexpensive diagnostic suite works.

**Track B: small-model research.** Use a frozen data/evaluation interface around a modest training problem. An autoresearch-style loop is a practical starting point: agents modify training code while an external harness measures the outcome. The public autoresearch repository provides a single-GPU research pattern; hardware-specific runtime should be calibrated locally rather than assumed from its examples.[^12]

Track B should initially use small models or inexpensive adapters so that a completed trial takes minutes to tens of minutes. Its purpose is to test whether research policies improve training decisions across datasets, architectures, and budgets. It cannot establish frontier-scale training gains without subsequent scaling evidence.

### Evaluation separation

Use four distinct channels. **Practice data** can change through acquisition. **Development cases** can guide candidate edits and selection. **Meta-validation campaigns** can rank proposed improvers; because their results guide optimization, they are training information for the outer loop. **Final audit families** remain unavailable to both solver and improver selection until candidates and analyses are frozen.

Keep family identities, task generators, environment versions, and seeds versioned. A generated task is not fresh merely because its random seed differs; split by underlying program structure, repository, or composition rule where possible. For longitudinal score plots, run predeclared checkpoints on concealed audit batches without feeding results back into later changes. Repeatedly inspecting and acting on those plots would turn them into development feedback.

In API experiments, pin an available model snapshot and record model identifiers, decoding settings, token counts, tool versions, and dates. If a model cannot be pinned, interleave treatment and control in time and repeat a fixed reference task panel to detect service changes. Keep solve-time and improvement-time budgets separately visible.

### Primary and secondary metrics

| Metric | Definition and purpose |
| --- | --- |
| Successor quality | Final fresh-task pass rate or fixed task utility after equal improvement budgets |
| Meta-transfer gain | Delta_meta from the transplant experiment |
| Time/cost to target | Resources to reach a prespecified held-out capability threshold; count censored failures |
| Area under improvement curve | Performance integrated over cumulative cost; use a fixed horizon and axis |
| Retention | Performance on a reference distribution, including previously solved families |
| Selection regret | Best candidate's anchored quality minus the selected candidate's quality |
| Research yield | Validated improvements per total experiment expenditure |
| Acquisition yield | Future transfer gain per acquisition-plus-training cost |
| Reuse benefit | Net task gain caused by a retained artifact, alongside activation and adherence |
| Research burden | Human debugging and maintenance time, failed runs, and rework |

Do not use the number of edits, generated tasks, stored skills, or accepted proposals as a primary capability endpoint. These quantities can rise while effective improvement falls.

### Statistical design

Use paired initial states and task cases, randomized run order, and independent evolutionary lineages. Preserve all failed campaigns. Tasks within a repository and descendants within a lineage are correlated; bootstrap at those levels or use a hierarchical model. A large number of descendant evaluations does not substitute for independent improver lineages.

A discovery stage with three to five lineages can identify obvious effects and debugging problems, but may not resolve modest advantages. As an illustrative power calculation, detecting a five-percentage-point paired pass-rate difference with about 20% discordant outcomes requires roughly 630 independent paired cases at 80% power and a two-sided 5% level. Family and lineage dependence can increase that requirement considerably. Estimate variance in the pilot and then size the confirmatory experiment; twenty or thirty tasks are not enough to establish a small general benefit.

Preregister one primary contrast per experiment and a smallest effect worth pursuing. Suggested engineering targets are either five points of fresh-task success at equal cost, or 20% less cost to a fixed quality target with preserved retention. These are proposed decision thresholds, not claims about achievable performance. Adjust them after cost and variance calibration, before examining confirmatory outcomes.

### Complete cost accounting

Report two results: the cost of using an already-developed improver, and the cost of developing plus using it. A transplant win can be scientifically meaningful before development costs amortize, but the two claims should remain separate.

```text
C_total = C_meta_development + C_proposals + C_experience
        + C_training + C_selection + C_final_audit + C_infrastructure

Break-even campaigns = C_meta_development / saving_per_future_campaign
```

The break-even expression applies only when future campaigns reach comparable quality and savings are positive. Keep API tokens, GPU-hours by device type, elapsed time, and human hours as separate resource axes; convert to currency using the actual contracted prices. Token equality alone is not enough when agents can substitute expensive local computation or stronger models.

## 5. Eight experiments

### E1. Causal transfer of an evolved improver

**Hypothesis.** A self-revised research procedure produces better task-agent successors on unseen families than its initial procedure and a strong fixed alternative, from identical starting agents and total budgets.

**Design.** Implement separate solver and improver modules. The improver may change its diagnosis prompts, experiment scheduling, candidate construction, and evidence summarization. Begin with a simple propose-test-retain baseline plus a hand-designed reflective search baseline. Over four exploratory generations, evaluate each candidate improver through short downstream campaigns that construct task-agent successors. Select it on the quality and cost of those descendants, not on the improver's own task score.

Freeze the final improvers and run the four solver-improver combinations in Section 3 on new families. Within each solver row, provide identical starting evidence, candidate budgets, model access, and final solve budgets. Add a fixed-improver arm that spends the recursive method's meta-development allowance on ordinary additional search. This tests whether meta-search earns its opportunity cost.

**Ablations.** Old/new improver code crossed with old/new research memory; reset versus inherited improver each generation; a strong fixed search baseline; and a second executor backbone. Where possible, remove individual accepted policy changes and replay campaigns to identify causal contributions.

**Readout.** Primary: Delta_meta on S_0. Secondary: cost-to-target, between-generation transfer trend, and code-memory interaction. Count nested descendant evaluation in total cost.

**Decision.** Advance if a replicated transplant advantage survives total-cost matching and fresh families. If only S_t improves, pursue task-agent optimization. If I_t helps only with its original logs, characterize the result as evidence reuse and test that mechanism directly.

**Contribution.** STOP and HyperAgents already motivate improver evolution. The proposed extension is rigorous component transplantation, separate memory attribution, equal opportunity-cost baselines, and repeated fresh-start measurement. Priority: highest.[^2][^4]

### E2. Environment refinement versus model limitation

**Hypothesis.** A learned workspace-refinement policy improves unfamiliar workflows by making existing dependencies and event history accessible; that policy transfers independently of the task solver.

**Design.** Recreate the paper's reconstruction intervention as a factorial: neither artifact, Collection Map only, Event Log only, and both. Add a length-matched generic-summary control. Hold model, solver harness, task specification, and source information fixed. The refiner receives the original workspace and task-visible history only; it must not receive reference answers or hidden rubric content.

Start with 30-60 paired tasks, two solver backbones, and repeated runs. Vary clutter, dependency depth, contradictory versions, and multi-file composition separately. Charge map/log construction and additional reading tokens to the treatment. Repeat comparisons at equal total cost so the baseline can spend the corresponding budget on inspection or search.

**Extension.** Train or evolve the refiner from failed reconstruction attempts, then transfer it to new repository structures and workflow families. Cross initial/evolved refiner with initial/evolved solver. Remove reconstruction artifacts during a later solver audit to test whether any benefit became persistent solver capability.

**Readout.** Completion, dependency-retrieval accuracy, unnecessary edits, and cost-to-completion. Estimate map-log interaction and distinguish information availability from information organization.

**Decision.** A one-time workspace benefit validates environment engineering. A refiner that improves from experience and transfers validates a reusable acquisition capability. Claim meta-improvement only if its updated reconstruction-learning procedure improves later refiners.

**Contribution.** This directly decomposes the Theseus pilot's bundled treatment and missing repeated loop. Priority: highest alongside E1.[^1]

### E3. Curriculum selected by realized learning value

**Hypothesis.** Selecting practice by predicted downstream learning gain outperforms selecting tasks only by current failure rate or uncertainty.

**Design.** Use executable code-reasoning or small tool-workflow generators. Compare random valid practice, fixed difficulty progression, learner-conditioned intermediate difficulty, and a learned acquisition policy. Train the latter to predict fresh-family improvement after a fixed-size update, using small randomized practice interventions to obtain labels. Keep the update method and learner fixed initially.

Absolute Zero provides a precedent for coupling executable task generation to learner state. The proposed change is to calibrate the acquisition signal against realized transfer instead of assuming that difficult or uncertain tasks have high learning value.[^10]

**Ablations.** Freeze the learner-state input at an old checkpoint; preserve current state but freeze the acquisition rule; and allow the acquisition rule itself to evolve from previous prediction errors. Include a mixture component for broad practice so progress is not judged only within a narrow generated family. Do not force all arms to use identical samples; that would remove the treatment. Match source access and acquisition-plus-training expenditure instead.

**Readout.** Learning curves, transfer per training token, generated-task validity, coverage, and forgetting. Measure acquisition-prediction calibration on new learners as well as on new tasks.

**Decision.** Prefer the simple curriculum if realized-gain modeling does not repay its measurement overhead. An adaptive schedule is L3; evidence that the revised scheduling method improves subsequent curricula is the relevant L5 extension. Priority: after E1/E2 calibration.

### E4. Learning which component to repair

**Hypothesis.** An improver that learns causal intervention selection spends fewer trials on ineffective repairs than a trace-reflection baseline.

**Design.** Construct workflows with known injected faults: unavailable relevant context, an incorrect tool schema, lossy state summarization, a missing procedure, a reasoning failure, and a misleading development test. Randomize fault positions and combinations. Expose normal execution evidence, not the fault labels. Offer interventions that repair one component at a time, plus an unchanged control.

Compare unguided search, a fixed diagnosis prompt, and a learned policy trained on intervention outcomes. Score decisions by actual future task repair per total trial budget. In two-component cases, use a small factorial test to detect when a repair compensates for rather than fixes an upstream problem. Transfer to naturally occurring repository failures for which the injected-fault oracle is unavailable.

**Ablations.** Remove negative outcomes from memory; remove intervention identity; allow all components to change at once; and compare cheapest-first versus information-seeking experiment allocation. Diagnostic classification alone is secondary: a correct label is valuable only if it changes an effective intervention.

**Readout.** Trials-to-repair, first-intervention benefit, wasted compute, and transfer from synthetic to real failures.

**Decision.** Continue if trial savings survive unfamiliar fault combinations and realistic tasks. Otherwise narrow the diagnostic ontology or improve trace observability.

**Contribution.** The survey calls for cross-component diagnosis. This experiment supplies ground-truth interventions, a causal training signal, and a test of learned experiment selection. It is also an efficient way to generate meta-learning data for E1. Priority: high, using the same substrate.

### E5. Selecting parents for descendant productivity

**Hypothesis.** Some agents with modest current scores are unusually productive parents, and a learned selector can exploit that property at fixed search cost.

**Design.** Maintain a capped archive of agent variants. Compare greedy current-score selection, random/diverse selection, a fixed descendant-score heuristic, and a learned productivity predictor. Give sampled parents equal offspring-generation opportunities during a calibration phase. Otherwise popular parents appear productive simply because they have more descendants.

Predict the distribution of descendant improvement at one and two generations from code changes, solved-task signatures, failure profiles, and lineage evidence. On held-out campaigns, select parents with the same total proposal and evaluation budget. Archive size, memory access, and executor model remain matched.

**Ablations.** No archive; current-score-only features; shuffled lineage outcomes; one-step versus two-step lookahead; and removal of transferred components. Account for the cost of evaluating the descendants used to train the predictor.

**Readout.** Final task coverage, held-out descendant yield, between-family transfer, and the benefit of retaining a parent that greedy selection would discard. Report marginal value per archive slot.

**Decision.** Continue only if the predictor beats a strong fixed diversity heuristic after its own data cost. If it merely identifies high current scores, the metaproductivity claim fails.

**Contribution.** DGM supplies the archive precedent, and the survey discusses lineage-based metaproductivity. The proposed advance is learning and transferring the selector with equal-opportunity ancestry controls. Priority: second-stage, once E1 has useful lineage data.[^1][^3]

### E6. Improving successor selection through evaluator learning

**Hypothesis.** A changing internal evaluator identifies high-quality candidates more efficiently than either a fixed judge or exhaustive expensive checking.

**Design.** Use code transformations or numerical routines with cheap partial tests and expensive independent reference checks. Compare a static internal evaluator, an evaluator updated from past discrepancies, and an exhaustive-reference baseline. Keep evaluators fixed within short epochs; use a separate calibration pool when replacing them. The external task definition and final audit stay constant.

Evaluate the internal judge on candidate pairs that the solver actually produces, including near ties and new failure modes. Optimizing generic judge accuracy is insufficient: the relevant objective is selecting better successors under a fixed total budget. Decompose solver-only, evaluator-only, and joint evolution with a factorial comparison.

**Ablations.** Fixed judge, refreshed calibration data without model changes, evolving test generator only, and evolving ranking policy only. Recompute affected internal scores after evaluator updates; values from different judges are not automatically comparable.

**Readout.** Selection regret, false acceptance/rejection rates, audit pass rate, evaluator cost, and total search yield.

**Decision.** Retain evaluator learning if it reduces selection regret enough to fund its own calibration and improves final candidates. A higher internal score without external improvement is a failed capability result.

**Contribution.** RQGM provides the co-evolution precedent. The extension is selection-value calibration and decomposition of the solver-evaluator interaction in a cheap executable setting. Priority: after selection errors become a measured bottleneck.[^7]

### E7. Consolidation from external skills into weights

**Hypothesis.** Alternating harness discovery and modest weight updates reduces reliance on long external instructions and improves subsequent learning.

**Design.** Use a 1-3B trainable model initially, subject to a local memory-throughput pilot. Build a bounded skill library from verified task trajectories. Compare harness evolution alone, weight updates alone with the same available evidence, one-time harness-then-training, and four alternating harness/training rounds. Start with supervised adapters; add RL only if the research question needs it.

At each checkpoint cross old/new weights with old/new harnesses, equalize solve-time token limits, and run a harness-removal test. Compare with ordinary replay fine-tuning using the same number of training tokens. Count data generation and failed training runs in the budget.

**Ablations.** Retrieval-only versus forced activation of independently identified applicable skills; static versus outcome-based library maintenance; successful trajectories alone versus successful/failed sibling contrasts. Measure whether execution gains reflect shorter context rather than deeper internalization.

**Readout.** Fresh-task performance without the original skill text, retention, runtime cost, and the efficiency of learning the next held-out skill family.

**Decision.** Stronger task execution alone supports consolidation. Faster acquisition of subsequent capabilities supports an improvement-capacity claim. Model-harness synergy requires a positive interaction beyond either component separately.

**Contribution.** HELIX motivates this loop but reports one harness-evolution round. This experiment tests repeated alternation and transfer into model parameters. The activation and library-maintenance controls follow distinct empirical failure modes. Priority: GPU track after the API experiments reveal reusable procedures.[^8][^9][^11]

### E8. Long-horizon accumulation and the capability threshold

**Hypothesis.** Effective recursion operates only in particular combinations of base capability, feedback quality, task diversity, and research budget.

**Design.** Take the best validated mechanism from E1-E7. Run it alongside a frozen-improver baseline over 10-20 rounds in a task stream with predeclared distribution shifts. Begin with two backbones and two budget levels; vary feedback noise in a later study rather than attempting a costly full factorial immediately. Keep accumulated state, rejected updates, and compute records.

At rounds 0, 2, 5, 10, and optionally 20, freeze the improver and transplant it onto a common fresh-start panel. This measures changes in improvement capacity while separating them from the evolving solver's remaining headroom. Use additional unseen task families at the final checkpoint and compare against equal-cost restarts.

**Ablations.** Reset meta-state every round, keep evidence but reset code, retain code but reset memory, and replace accumulated state with a matched-size sample. Add a reference solver to measure changes in task difficulty.

**Readout.** Meta-transfer versus generation, cost-to-target, retention, saturation point, and time spent recovering from bad updates. A selected best-of-run curve is insufficient; show all lineages and the median trajectory.

**Decision.** Persistent task gains establish continued self-improvement. Successive transplant gains establish stronger accumulated improvement capacity. Acceleration requires improved progress per resource on comparable problems; a rising raw score does not establish it.

**Contribution.** SEA-Eval and SEAGym motivate trajectory-based assessment. This experiment adds repeated improver transplants and resource-response mapping. Priority: capstone, contingent on a mechanism that works in shorter trials.[^13][^14]

## 6. Research directions with the strongest upside

### Causal research policies as the central learned object

Train a policy that maps a system state and uncertainty about failure causes to an experiment, then predicts which outcomes would change the next decision. Its experience consists of interventions and their measured effects, not only successful task traces. This connects E4's controlled diagnosis to E1's transferable improver.

The distinctive research result would be an experiment-selection method that transfers across code repair, workflow learning, and small-model training. A counterexample would be excellent diagnosis on familiar injected faults with no reduction in experiments required on new domains.

### A market for learning opportunities inside the system

Let candidate activities compete for a common resource budget: acquire a new task, inspect a failure, run a confirming test, train an adapter, compress memory, or improve a tool. Learn expected downstream value and uncertainty for each activity. The initial implementation can be a contextual bandit with deliberately randomized exploration and accurate cost records.

The research challenge is delayed attribution: a low-scoring experiment can become valuable because it reveals a mistaken assumption. Evaluate on future campaign outcomes and compare with simpler hand-designed budget allocations. This supplies a concrete version of the survey's resource-aware improvement direction.

### Transferable representations of failed research

Store compact, executable records of a hypothesis, intervention, predicted effect, observed effect, and conditions of validity. Test records against equal-token raw logs and narrative summaries, using a fixed retriever before adapting memory management. Remove negative evidence in a controlled ablation.

The desired capability is fewer repeated failed experiments and better successor proposals across new projects. Better question answering about old work is useful but insufficient. This extends the ARA and experience-bank ideas into a direct test of future research productivity.[^1]

### Learning to restructure an environment

A model's accessible capability depends partly on the representation through which it sees a task. A learned refiner can organize dependencies, generate callable interfaces, expose state, and precompute reusable summaries. E2 should establish which transformations help before the refiner is trained to choose among them.

The strongest version would learn when restructuring is cheaper than additional reasoning or weight updates and transfer that decision across workspaces. This could improve both the task-solving agent and the research environment in which later agents are developed. It remains a hypothesis until the downstream loop is measured.

### Complementarity before a universal improver

Specialized agents may supply useful failure diversity and alternative solutions even when no single lineage continually wins. A bounded portfolio can produce verified sibling traces for consolidation, while a learned selector assigns subtasks to complementary variants. The value must survive the extra inference and selection cost.

Do not report the union of all agents' solved tasks as one deployable agent's score. Measure a router or selection procedure that can obtain that coverage without knowing test answers. This is particularly relevant when interpreting portfolio results as evidence for model-harness co-evolution.[^11]

### An empirical response surface for RSI

Map when the loop works as base model strength, feedback discrimination, intervention scope, and budget vary. The most useful outcome may be a boundary: below a certain execution reliability, meta-edits are mostly noise; above it, a richer improver earns its evaluation cost; later, task diversity or verification becomes limiting.

This is a more testable objective than extrapolating an intelligence-growth curve. The surface should predict held-out campaign behavior. Any proposed threshold is empirical and domain-specific until replicated elsewhere.

## 7. A 90-day program for a small team

### Sequence and decision points

| Period | Work | Deliverable and decision |
| --- | --- | --- |
| Days 1-14 | Build the shared task/evidence harness; pilot E2 and E4; profile API and GPU costs | Reproducible paired tasks, intervention logs, variance estimates, and an identified bottleneck |
| Days 15-35 | Run E1 with simple and strong fixed baselines; first transplant audit | Decide whether to pursue improver evolution or focus on environment/diagnosis gains |
| Days 36-55 | Confirm the best result on new families; run either E3 or E5 | A mechanism with an attributable benefit and complete cost accounting |
| Days 56-75 | Run E7 if reusable procedures justify training; otherwise deepen E1/E2 | Model-harness decomposition or stronger cross-domain improver transfer |
| Days 76-90 | Run a scaled E8 pilot and one frozen final audit | A research report with full lineage outcomes, cost curves, limitations, and next-stage criteria |

This schedule intentionally selects experiments based on evidence. A small team should not attempt eight fully powered studies in 90 days. One convincing transplanted-improver result plus one well-attributed enabling mechanism is a stronger target than a broad system with ambiguous gains.

### Pilot and expanded resource envelopes

Use a first-stage ceiling of roughly 8 million input and 2 million output API tokens, plus 20-40 GPU-hours for throughput and training calibration. These are proposed planning caps. Measure typical tokens per rollout before choosing task counts; long repository episodes can exhaust the envelope rapidly.

For the selected experiments, plan an expanded envelope of 80-250 million input tokens, 20-60 million output tokens, and 100-400 GPU-hours spread across the program. Actual spending depends on model choice, episode length, caching, hardware, and nested evaluation. If the available allowance is lower, retain fewer experiment branches and more paired controls rather than omitting baselines.

Nested improver evaluation is the main cost multiplier. For example, four generations, five lineages, six proposed improvers per generation, and one downstream campaign per proposal create 120 campaigns. If each campaign evaluates six child candidates on four screening tasks and two finalists on twelve further tasks, that is 48 solver rollouts per campaign, or 5,760 rollouts before final audits and baseline campaigns. This arithmetic illustrates why the pilot must begin with fewer candidates and shorter campaigns; it is not a claim of adequate statistical power.

A practical pilot uses two lineages, one generation, three improver candidates, and three child candidates per downstream campaign. Screen on three tasks and confirm one child on six more: 90 solver rollouts for meta-development. Add the transplant cells and a strong fixed baseline before scaling. Keep nested proposal and judge tokens in the cost ledger, not only solver execution.

### Shared implementation requirements

Each experiment record should include: parent and component hashes; task-family and split identifiers; the proposed change; motivating evidence; predicted effect; model and environment versions; resource limits; observed outcomes; selection decision; and where the retained artifact is next used. Store runnable code and numerical results separately from narrative summaries, with references between them.

Keep solver, improver, acquisition, evaluator, memory, and environment-refiner interfaces separable. This enables transplantation and component freezing without rewriting the platform for each study. A small immutable experiment runner can account for costs and invoke the fixed final audit, while the research components remain editable.

The first publishable question should be: **Can an evolved improver reliably produce better successors on unseen task families from identical initial agents, and does its advantage remain after charging the cost of discovering it?** If yes, the next question is whether successive improvers increase that advantage. If no, the ablations should identify whether diagnosis, experience, selection, or reuse is the limiting capability.

## 8. Evidence required for stronger claims

| Claim | Minimum evidence |
| --- | --- |
| Persistent self-improvement | Fresh tasks benefit from inherited system state after session reset |
| Structural recursion | A changed improvement mechanism is retained and demonstrably invoked later |
| Effective recursion | Controlled transplant produces better successors under comparable budgets |
| Transferable recursion | Benefit survives new task families, initial agents, or backbones |
| Accumulating improvement capacity | Later improvers outperform earlier ones on a common fresh-start panel across independent lineages |
| Resource-efficient recursion | Development plus use beats a strong equal-cost alternative or reaches a measured amortization point |
| Sustained acceleration | Increasing progress per resource on comparable opportunities across multiple generations, with uncertainty and saturation reported |

No finite experiment can establish unbounded improvement. The credible near-term contribution is a reproducible mechanism that increases future improvement capacity and a measured account of where it transfers, what it costs, and where it plateaus.

## Sources

[^1]: Yi Duan et al. **The Last AI Built by Humans: Toward Genuine Recursive Self-Improvement.** September 10, 2026, arXiv:2609.11873v1. Primary source: supplied file `2609.11873v1.pdf`, 75 pages. Principal locators: pp. 7-12 (HCI and definitions), pp. 22-35 (L3-L5 and evaluation), pp. 36-43 (domains), pp. 44-50 (industry evidence), pp. 51-53 (directions), pp. 67-75 (appendices). [Public record](https://arxiv.org/abs/2609.11873v1).
[^2]: Eric Zelikman, Eliana Lorch, Lester Mackey, and Adam Tauman Kalai. **Self-Taught Optimizer (STOP): Recursively Self-Improving Code Generation.** COLM 2024; arXiv v3, August 16, 2024. [Paper](https://arxiv.org/abs/2310.02304v3).
[^3]: Jenny Zhang, Shengran Hu, Cong Lu, Robert Lange, and Jeff Clune. **Darwin Godel Machine: Open-Ended Evolution of Self-Improving Agents.** May 29, 2025. [Paper](https://arxiv.org/abs/2505.22954). Evaluation-subset qualification also discussed in supplied survey, pp. 4 and 33.
[^4]: Jenny Zhang et al. **HyperAgents.** March 2026, arXiv:2603.19461v1. Sections 3, 5.2, and 5.3; main-study parent selection and 200-iteration transfer comparison. [Full text](https://arxiv.org/html/2603.19461v1).
[^5]: Weco AI. **AIDE2: First Evidence of Recursive Self-Improvement.** Company research disclosure, July 2026 as dated in the supplied survey. External transfer and outer-improver efficiency qualification. [Disclosure](https://www.weco.ai/blog/first-evidence-of-recursive-self-improvement).
[^6]: Zhan Shi, Bing He, Yisi Sang, Hanqing Lu, and Benoit Dumoulin. **A-Evolve-Training: Autonomous Post-Training of a 30B Model.** June 2026, arXiv:2606.20657v1. Sections 4-5 and Appendix A. [Full text](https://arxiv.org/html/2606.20657v1).
[^7]: Alex Iacob et al. **The Red Queen Godel Machine: Co-Evolving Agents and Their Evaluators.** June 2026; v2 June 29. Preliminary preprint. [Paper](https://arxiv.org/abs/2606.26294v2).
[^8]: Minhua Lin et al. **Harness Updating Is Not Harness Benefit: Disentangling Evolution Capabilities in Self-Evolving LLM Agents.** May 28, 2026. [Paper](https://arxiv.org/abs/2605.30621).
[^9]: Xing Zhang et al. **Library Drift: Diagnosing and Fixing a Silent Failure Mode in Self-Evolving LLM Skill Libraries.** May 2026; v3 July 29. [Paper](https://arxiv.org/abs/2605.19576v3).
[^10]: Andrew Zhao et al. **Absolute Zero: Reinforced Self-play Reasoning with Zero Data.** May 2025; v3 October 16. [Paper](https://arxiv.org/abs/2505.03335v3).
[^11]: Tianyu Fan and Chao Huang. **HELIX: Model-Harness Co-evolution for Recursive Self-Improvement.** August 14, 2026. The abstract explicitly describes one evolution round. [Paper](https://arxiv.org/abs/2608.13951v1).
[^12]: Andrej Karpathy. **autoresearch.** Public code repository, 2026. [Repository](https://github.com/karpathy/autoresearch). Used as a substrate pattern, not a claim of reproduced performance.
[^13]: Sihang Jiang et al. **SEA-Eval: A Benchmark for Evaluating Self-Evolving Agents Beyond Episodic Assessment.** April 2026, arXiv:2604.08988; v3 May 24. [Paper](https://arxiv.org/abs/2604.08988).
[^14]: Congjie Zheng, Chuanyi Xue, Bin Liang, Jun Yang, and Changshui Zhang. **SEAGym: An Evaluation Environment for Self-Evolving LLM Agents.** June 16, 2026. [Paper](https://arxiv.org/abs/2606.17546).
