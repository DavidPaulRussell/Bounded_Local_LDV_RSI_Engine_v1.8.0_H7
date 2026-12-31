# B18 — Task Evidence & Card Traceability (RG4)

**Portfolio cards bound to B18:** 1052 total (908 Prompt Vault + 144 Finished Future) from 27 paired locations (15 PV + 12 FF).
**Anchors:** 80 · **Spine:** 247 · **Core:** 724 · **Context:** 1.

## Phase execution evidence

| Phase | Gate result | Evidence files | Key observed metrics |
|---:|---|---|---|
| 0 | PARTIAL | validation/phase_0.json, validation/phase_0_report.md, qualification/b18_core.json | probe ok=True; target_misses=3 |
| 1 | PASS | validation/phase_1.json, validation/phase_1_report.md, qualification/b18_core.json | probe ok=True; target_misses=3 |
| 2 | PASS | validation/phase_2.json, validation/phase_2_report.md, qualification/b18_core.json | probe ok=True; target_misses=3 |
| 3 | PASS | validation/phase_3.json, validation/phase_3_report.md, qualification/b18_core.json | probe ok=True; target_misses=3 |
| 4 | PARTIAL | validation/phase_4.json, validation/phase_4_report.md, qualification/b18_core.json | probe ok=True; target_misses=3 |
| 5 | OPEN | validation/phase_5.json, validation/phase_5_report.md, qualification/b18_core.json | probe ok=True; target_misses=3 |

## Card compliance status (honest accounting)

- **0 of 1052 bound cards are claimed individually satisfied in this pass.** Execution validates B18 pipeline mechanics on synthetic fixtures, not the domain-specific acceptance checks of paired cards.
- **All 80 anchors** are listed below with phase/stage/RG binding. Keyword pre-screen only: 53 have a generic-control keyword hit and 27 do not. **Pre-screen is a triage aid, not evidence.** All 80 anchors remain OPEN — not individually adjudicated.
- **Spine rows (247)**: Prompt-Vault universal SHEP controls repeated across locations plus Finished Future lifecycle controls. Their intent is reflected at RG-gate level; individual card compliance remains OPEN.
- **Core/Context cards (725)** remain registered in v2.0 `registry/cards.csv`; not individually adjudicated.
- **External locators** inside cards (URLs/raw paths) were not dereferenced: `PRIMARY_SOURCE_UNVERIFIED`.

Keyword pre-screen summary by phase (triage aid only):

| Phase | Anchors | Generic-control keyword hit (not compliance) | No keyword hit |
|---:|---:|---:|---:|
| 0 | 12 | 8 | 4 |
| 1 | 25 | 18 | 7 |
| 2 | 7 | 6 | 1 |
| 3 | 6 | 3 | 3 |
| 4 | 22 | 18 | 4 |
| 5 | 8 | 0 | 8 |

### Anchor disposition appendix (all OPEN - not individually adjudicated)

| Card | Src | Programme/Location | Title | Phase | Stage / RG | Status | Pre-screen signal |
|---|---|---|---|---:|---|---|---|
| `SHEP:05317/C014` | PV | P09177 Recursive Harness Self-Improvement | Objective function | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05317/C027` | PV | P09177 Recursive Harness Self-Improvement | Gradient estimator option | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05317/C039` | PV | P09177 Recursive Harness Self-Improvement | Promotion criteria | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05785/C014` | PV | P10077 Self-improvement | Objective function | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05785/C027` | PV | P10077 Self-improvement | Gradient estimator option | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05785/C039` | PV | P10077 Self-improvement | Promotion criteria | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05779/C039` | PV | P10071 Self-evolving agents | Promotion criteria | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05779/C051` | PV | P10071 Self-evolving agents | Random-search baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05779/C052` | PV | P10071 Self-evolving agents | Grid-search baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:02687/C031` | PV | P04740 Imitation-exploration-self-improvement training | Supervised objective branch | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:02687/C032` | PV | P04740 Imitation-exploration-self-improvement training | Preference objective branch | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:02687/C033` | PV | P04740 Imitation-exploration-self-improvement training | Distillation objective branch | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05788/C023` | PV | P10080 Self-improving harness engineering | Branch creation service | 3 | S7_INTEGRATE / RG5 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05788/C024` | PV | P10080 Self-improving harness engineering | Branch merge policy | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05788/C025` | PV | P10080 Self-improving harness engineering | Branch discard handler | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05780/C039` | PV | P10072 Self-evolving harnesses | Promotion criteria | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05780/C051` | PV | P10072 Self-evolving harnesses | Random-search baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05780/C052` | PV | P10072 Self-evolving harnesses | Grid-search baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05711/C040` | PV | P09960 Search Self-Play | Freshness update pipeline | 3 | S7_INTEGRATE / RG5 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05711/C051` | PV | P09960 Search Self-Play | Keyword-only baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:05711/C052` | PV | P09960 Search Self-Play | Dense-only baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:01876/C039` | PV | P03416 Experience-sharing agent evolution | Promotion criteria | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:01876/C051` | PV | P03416 Experience-sharing agent evolution | Random-search baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `SHEP:01876/C052` | PV | P03416 Experience-sharing agent evolution | Grid-search baseline | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `TOPIC:T26-C005-S01` | PV | P00732 Asymmetric self-play | Confirm the exact meaning | 0 | S1_SCOPE / RG0 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C005-S03` | PV | P00732 Asymmetric self-play | Write acceptance criteria first | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'invariant' (NOT compliance evidence) |
| `TOPIC:T26-C005-S07` | PV | P00732 Asymmetric self-play | Rehearse the normal path | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C006-S01` | PV | P01772 Competitive self-play | Confirm the exact meaning | 0 | S1_SCOPE / RG0 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C006-S03` | PV | P01772 Competitive self-play | Write acceptance criteria first | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'invariant' (NOT compliance evidence) |
| `TOPIC:T26-C006-S07` | PV | P01772 Competitive self-play | Rehearse the normal path | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C007-S01` | PV | P02033 Cooperative self-play | Confirm the exact meaning | 0 | S1_SCOPE / RG0 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C007-S03` | PV | P02033 Cooperative self-play | Write acceptance criteria first | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'invariant' (NOT compliance evidence) |
| `TOPIC:T26-C007-S07` | PV | P02033 Cooperative self-play | Rehearse the normal path | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C009-S01` | PV | P08322 Population self-play | Confirm the exact meaning | 0 | S1_SCOPE / RG0 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `TOPIC:T26-C009-S03` | PV | P08322 Population self-play | Write acceptance criteria first | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'invariant' (NOT compliance evidence) |
| `TOPIC:T26-C009-S07` | PV | P08322 Population self-play | Rehearse the normal path | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'proof' (NOT compliance evidence) |
| `COMP:P0209-01` | PV | P04770 Improving Complex Reasoning with Dynamic Prompt Corruption: A Soft Prompt Optimization Approach | Dynamic Trigger | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `COMP:P0209-02` | PV | P04770 Improving Complex Reasoning with Dynamic Prompt Corruption: A Soft Prompt Optimization Approach | Dynamic Corruption | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'check' (NOT compliance evidence) |
| `COMP:P0162-01` | PV | P05347 Language Imbalance Driven Rewarding for Multilingual Self-improving | Dominant-language capability | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `COMP:P0162-02` | PV | P05347 Language Imbalance Driven Rewarding for Multilingual Self-improving | Non-dominant-language capability | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `COMP:P0162-03` | PV | P05347 Language Imbalance Driven Rewarding for Multilingual Self-improving | Imbalance-based reward | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `PORT:K1173.P01` | PV | P09878 Scene/goal/outcome annotation | Establish the execution environment | 3 | S7_INTEGRATE / RG5 | OPEN | no keyword hit |
| `PORT:K1173.P02` | PV | P09878 Scene/goal/outcome annotation | Select scope and alternatives | 2 | S6_BUILD / RG4 | OPEN | no keyword hit |
| `PORT:K1173.P05` | PV | P09878 Scene/goal/outcome annotation | Review source meaning and limits | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00282/C006` | FF | D00282 Verifiable self-improvement in automated research pipelines — AI-assisted social science x AI for science | Inter-rung artifact registry and versioning | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `D00282/C007` | FF | D00282 Verifiable self-improvement in automated research pipelines — AI-assisted social science x AI for science | Promotion gates and rollback | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00282/C011` | FF | D00282 Verifiable self-improvement in automated research pipelines — AI-assisted social science x AI for science | End-to-end replay | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00422/C001` | FF | D00422 Verifiable self-improvement in alignment training stacks — Agent Distillation x Adaptive supervisory schedules | Threat model and adversary capability envelope | 0 | S1_SCOPE / RG0 | OPEN | keyword pre-screen hit: 'bound' (NOT compliance evidence) |
| `D00422/C003` | FF | D00422 Verifiable self-improvement in alignment training stacks — Agent Distillation x Adaptive supervisory schedules | Attack construction and mutation library | 0 | S3_BOUNDARY / RG2 | OPEN | no keyword hit |
| `D00422/C005` | FF | D00422 Verifiable self-improvement in alignment training stacks — Agent Distillation x Adaptive supervisory schedules | Instrumented arena and isolation | 0 | S4_PREP / RG3 | OPEN | no keyword hit |
| `D00042/C006` | FF | D00042 Verifiable self-improvement in reasoning post-training stacks — Agentic Reinforced Policy Optimization (ARPO) x AdaRFT | Envelope sweep design | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `D00042/C008` | FF | D00042 Verifiable self-improvement in reasoning post-training stacks — Agentic Reinforced Policy Optimization (ARPO) x AdaRFT | Break-even and crossover analysis | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00042/C009` | FF | D00042 Verifiable self-improvement in reasoning post-training stacks — Agentic Reinforced Policy Optimization (ARPO) x AdaRFT | Degenerate-regime detection | 3 | S7_INTEGRATE / RG5 | OPEN | no keyword hit |
| `D00442/C005` | FF | D00442 Verifiable self-improvement in inference-time reasoning controllers — AdaptThink x Advisor models | Rung 3: evaluation and feedback loop | 0 | S4_PREP / RG3 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00442/C007` | FF | D00442 Verifiable self-improvement in inference-time reasoning controllers — AdaptThink x Advisor models | Promotion gates and rollback | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00442/C008` | FF | D00442 Verifiable self-improvement in inference-time reasoning controllers — AdaptThink x Advisor models | Throughput, latency, and cost ladder | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00222/C006` | FF | D00222 Verifiable self-improvement in video generation systems — Allegro x Adavideorag | Interface and dependency graph | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `D00222/C008` | FF | D00222 Verifiable self-improvement in video generation systems — Allegro x Adavideorag | Evidence pipeline and artifact promotion | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00222/C010` | FF | D00222 Verifiable self-improvement in video generation systems — Allegro x Adavideorag | Programme risk and contingency | 4 | S8_VERIFY / RG6 | OPEN | no keyword hit |
| `D00382/C006` | FF | D00382 Verifiable self-improvement in training and serving frameworks — AdamW x AdaLoRA | Interface and dependency graph | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `D00382/C008` | FF | D00382 Verifiable self-improvement in training and serving frameworks — AdamW x AdaLoRA | Evidence pipeline and artifact promotion | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00382/C010` | FF | D00382 Verifiable self-improvement in training and serving frameworks — AdamW x AdaLoRA | Programme risk and contingency | 4 | S8_VERIFY / RG6 | OPEN | no keyword hit |
| `D00122/C005` | FF | D00122 Verifiable self-improvement in code-agent toolchains — AIDE x APIGen | Rung 3: evaluation and feedback loop | 0 | S4_PREP / RG3 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00122/C007` | FF | D00122 Verifiable self-improvement in code-agent toolchains — AIDE x APIGen | Promotion gates and rollback | 2 | S6_BUILD / RG4 | OPEN | keyword pre-screen hit: 'verif' (NOT compliance evidence) |
| `D00122/C008` | FF | D00122 Verifiable self-improvement in code-agent toolchains — AIDE x APIGen | Throughput, latency, and cost ladder | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00142/C004` | FF | D00142 Verifiable self-improvement in agent security controls — AGrail x AdaptiveGuard | Protocol harmonisation | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00142/C005` | FF | D00142 Verifiable self-improvement in agent security controls — AGrail x AdaptiveGuard | Scoring function and judge validation | 0 | S4_PREP / RG3 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00142/C009` | FF | D00142 Verifiable self-improvement in agent security controls — AGrail x AdaptiveGuard | Result tables and effect sizes | 3 | S7_INTEGRATE / RG5 | OPEN | keyword pre-screen hit: 'check' (NOT compliance evidence) |
| `D00062/C006` | FF | D00062 Verifiable self-improvement in generative vision pipelines — AnimateDiff x Cache-DiT | Interface and dependency graph | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `D00062/C008` | FF | D00062 Verifiable self-improvement in generative vision pipelines — AnimateDiff x Cache-DiT | Evidence pipeline and artifact promotion | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00062/C010` | FF | D00062 Verifiable self-improvement in generative vision pipelines — AnimateDiff x Cache-DiT | Programme risk and contingency | 4 | S8_VERIFY / RG6 | OPEN | no keyword hit |
| `D00262/C003` | FF | D00262 Verifiable self-improvement in corpus pipelines — Autodata x autolabel | Attack construction and mutation library | 0 | S3_BOUNDARY / RG2 | OPEN | no keyword hit |
| `D00262/C005` | FF | D00262 Verifiable self-improvement in corpus pipelines — Autodata x autolabel | Instrumented arena and isolation | 0 | S4_PREP / RG3 | OPEN | no keyword hit |
| `D00262/C006` | FF | D00262 Verifiable self-improvement in corpus pipelines — Autodata x autolabel | Success adjudication oracle | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'fail' (NOT compliance evidence) |
| `D00362/C006` | FF | D00362 Verifiable self-improvement in tool protocols — AnyTool x Agent Communication Protocol (ACP) | Envelope sweep design | 1 | S5_MECHANISM / RG4 | OPEN | no keyword hit |
| `D00362/C008` | FF | D00362 Verifiable self-improvement in tool protocols — AnyTool x Agent Communication Protocol (ACP) | Break-even and crossover analysis | 5 | S9_HARDEN / RG7 | OPEN | no keyword hit |
| `D00362/C009` | FF | D00362 Verifiable self-improvement in tool protocols — AnyTool x Agent Communication Protocol (ACP) | Degenerate-regime detection | 3 | S7_INTEGRATE / RG5 | OPEN | no keyword hit |
| `D00342/C004` | FF | D00342 Verifiable self-improvement in trading strategy programs — Best historical strategies x Brittle threshold rule | Best historical strategies→Brittle threshold rule adapter and impedance-matching layer | 1 | S5_MECHANISM / RG4 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00342/C010` | FF | D00342 Verifiable self-improvement in trading strategy programs — Best historical strategies x Brittle threshold rule | Composition equivalence and differential testing | 4 | S8_VERIFY / RG6 | OPEN | keyword pre-screen hit: 'test' (NOT compliance evidence) |
| `D00342/C011` | FF | D00342 Verifiable self-improvement in trading strategy programs — Best historical strategies x Brittle threshold rule | Ablation of composition points | 4 | S8_VERIFY / RG6 | OPEN | no keyword hit |
