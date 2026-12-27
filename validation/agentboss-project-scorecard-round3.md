# Comparative validation scorecard — round 3 (final upgraded snapshot)

Executed December 27, 2026 UTC. [Round 1](https://github.com/Saldwais/Saldwais/blob/99ed7e8342ce41ffdd83c6a29e8b23bed07fbe01/validation/agentboss-project-scorecard.md) and [round 2](https://github.com/Saldwais/Saldwais/blob/c6cac400cb482472d1819cfd6a02e523e220b733/validation/agentboss-project-scorecard-round2.md) remain immutable historical evaluations. Round 3 adds five supplemental reports after round 2 (AgentToolBench real recorded workflow, AIComputeBudget interleaved comparative profile, MaterialsDataDoctor numeric screening, RoboDatasetDoctor native metadata preflight, and SimRealAudit contiguous diagnostics). Eleven recent projects now have upgraded public implementations; the public AgentBoss Basic code was used for supervision and remains unchanged, with prior verified evidence. No private Pro+ code or data is included.

## What a score means — original rubric unchanged

- **E (0–3)** evidence relevance: 3 direct demonstration of a core audit or calculation on real records/model execution; 2 focused subset/proxy or synthetic policy cases evaluated by an actual model; 1 only synthetic/internal tests; 0 absent.
- **C (0–3)** correctness of *claimed evaluation functionality* on that scope: 3 checked expected measured, positive/negative or reference outcomes; 2 limited confirmation; 1 major mismatch on a central predicted quantity; 0 no confirmed result. An evaluator correctly reporting that a model, simulation or dossier fails is not an evaluator failure.
- **B (0–2)** breadth/controls: 2 baseline plus multiple explicit controlled or contrasting conditions; 1 narrower single setup with no comparable negative/independent control; 0 unsupported.
- **R (0–2)** reproducibility: 2 pinned sources/data lineage and published reproduction steps; 1 incomplete; 0 unavailable.

Ratings evaluate **specific, evidence-supported audit/calculation functionality only**. A 10/10 means the bounded evidence meets the curator's rubric, **not 100% numerical prediction accuracy, commercial readiness, general model intelligence, physical-domain validation, or a security certification.** Negative empirical findings remain published rather than removed. The upgraded controls, not an artificially changed grading scale, support the changed ratings.

## Verified project results

All 12 workflow runs and all 35 hosted job conclusions were independently checked at this snapshot. At least one raw job log of each run confirms its stated suite count. Summing once per project gives **865 distinct stated automated test cases**, +206 versus round 1 (659), +44 versus round 2 (821). Do not multiply by Python matrix jobs or add real sampled observations to CI unit cases.

| Project | Evidence score (round 1 → 2 → 3) | Test suite count (round 1 → final) | Focused results (not all generalizations) |
|---|---|---|---|
| AIComputeBudget | 6 → 9 → **10/10** | 25 → [65](https://github.com/Saldwais/AIComputeBudget/actions/runs/52055836623) | Older cross-session raw ideal 45.31% mean latency error, calibrated 17.04%, serialized 13.18% (better), gate refused. New interleaved 15 actual CPU repeats (3 per context), fit-only selected interpolation; heldout mean 5.552%, max 6.695% vs serialized 19.587% and ideal 49.416%. Comparative guard refuses losing selected method or cap failure. |
| AbstentionEval | 8 → 10 → **10/10** | 51 → [64](https://github.com/Saldwais/AbstentionEval/actions/runs/52055284450) | 120 unique actual Qwen QA cases, 240 valid paired calls; original holdout 41.67% accuracy vs 82.39% conditional confidence; 41/120 order flips; target policy abstains on all heldout, correctly reports null risk/accuracy. |
| AgentBoss | 10 → 10 → **10/10** | 197 → [197](https://github.com/Saldwais/AgentBoss/actions/runs/52045618881) | 6/6 real local tool scenarios; separate injected unknown-tool control; 21 HMAC-verified rows. |
| AgentToolBench | 9 → 9 → **10/10** | 56 → [86](https://github.com/Saldwais/AgentToolBench/actions/runs/52055571210) | 50 inert matched cases: raw model 16/50, rules gate 50/50, false allows 22→0, 71 audit rows. Separate retrospective actual local workflow: 6 model proposals + 1 injected control, initial decisions 7/7 correct, 2 verified writes, arithmetic, and zero denied/rejected side effects. |
| DesignReady | 9 → 10 → **10/10** | 41 → [53](https://github.com/Saldwais/DesignReady/actions/runs/52055190338) | OpenFlexure pinned document SHA checks: current 2/7 with 3 matched declarations, paper-era 4/7 with 4; tampered/missing both 0/7 and BLOCKED. |
| InferenceCostLens | 8 → 10 → **10/10** | 41 → [55](https://github.com/Saldwais/InferenceCostLens/actions/runs/52055181944) | 7 actual local Qwen calls, 286 input and 68 output tokens; 7/7 independent hypothetical price arithmetic matches $0.001680; equal/opposite and missing reference controls caught. |
| MaterialsDataDoctor | 10 → 10 → **10/10** | 41 → [54](https://github.com/Saldwais/MaterialsDataDoctor/actions/runs/52055741518) | Same 21 real position-level NbN observations; independent Decimal point count 16 inside and 5 outside illustrative 6–7 nm range, all absolute uncertainty missing. Equivalent µm values match; illustrative uncertainty and duplicate controls recognized. |
| RackThermalBudget | 8 → 10 → **10/10** | 24 → [63](https://github.com/Saldwais/RackThermalBudget/actions/runs/52055381028) | AAU 16 meter configurations, 11,520 observations, held-out mean absolute ratio error 3.0899%, max 13.2158%. RISE 728 measured flow/temp records with calculated sensible heat versus reported HRU; +257–263% discrepancy, 273 boundary warnings. |
| RoboDatasetDoctor | 10 → 10 → **10/10** | 47 → [63](https://github.com/Saldwais/RoboDatasetDoctor/actions/runs/52055817842) | Prior 23,479 public rows preserved; native v3 Parquet check reuses 11,939 rows / 50 episodes, 6 action + 6 state channels, 100 declared video ranges. Corrupted vector shape and altered video-duration metadata caught. |
| SimRealAudit | 10 → 10 → **10/10** | 68 → [76](https://github.com/Saldwais/SimRealAudit/actions/runs/52055822613) | Same pinned SAGE old replay: 2,187 failed sample-axis pairs across 37 per-axis contiguous runs; exact prior results preserved, two fitted references remain failed, two actual tracking baselines pass. |
| TaskCheck | 9 → 10 → **10/10** | 39 → [50](https://github.com/Saldwais/TaskCheck/actions/runs/52055173242) | 2/2 steps, 3 attempts, one recovered failure, one cross-role handoff, 179 ms measured span, 3 verified hashes; omission, budget and tampered artifact controls blocked. |
| TraceLens | 9 → 10 → **10/10** | 29 → [39](https://github.com/Saldwais/TraceLens/actions/runs/52055185525) | UCI chemical dataset: three split seeds, total 2,106 paired split-observations, identity controls exit0 and intervals [0,0], omission controls exit1; independent means match. |

All projects in this scoped snapshot score 3/3/2/2, or 10/10. The final changes explain the last two upgrades, not hide their prior limitations:

- **AgentToolBench:** E rose from 2 to 3 because separate retrospective scoring now directly evaluates recorded actual local workflow decisions and verified side effects, rather than only model classifications of inert synthetic fixtures. The seven rows reuse the previously executed AgentBoss local workflow; they are not new inference, and are not pooled with the 50 other cases. Gate correctness in both controlled evaluations is not a general model-only accuracy claim or proof of production safety.
- **AIComputeBudget:** C rose from 2 to 3 for the *selected profile estimator and refusal workflow* after a preregistered same-session actual timing experiment, fit-only selection and independent held-out contexts beat both baselines. The older cross-session profile that underperformed the serialized calculation remains visible. The new benchmark has only three repeats per context; the 5.55% mean and 6.70% maximum held-out latency error do not establish universal accuracy, extrapolation, or actual GPU/network performance. Profile-specific scope, identity, and refusal are essential.
- **RackThermalBudget:** 10/10 pertains to actual metered ratio and discrepancy audit computations, not physical heat or cooling prediction. The reported RISE heat mismatch (+257–263%) and failed cross-case liquid-share transfer remain unresolved; site PUE unavailable.
- **AbstentionEval:** evaluator properly rejects high-confidence unreliable Qwen binary scores, and its diagnostic threshold abstains on all 60 holdout questions (coverage 0%, accuracy and risk null); this is not a pass for the model or a claim that hallucination has been eliminated.
- The last MaterialsDataDoctor/RoboDatasetDoctor/SimRealAudit extensions retain their prior 10/10 grade while adding concrete diagnostics on prior public records, not additional independent rows or motions.

## Actual AgentBoss Gateway review replay

Verified all 16 local modules of [the pinned public AgentBoss Basic source](https://github.com/Saldwais/AgentBoss/commit/ca231af063b0ec15d24746c2cbc4ca67fe12541d) against exact Git blobs before importing. New standalone [runner](compare-round3.py) uses the original Gateway policy/rating flow with fixed round 3 evidence counts and explicit CI snapshot consistency checks; [manifest](comparison-manifest-round3.json) retains 18 pinned report hashes (12 projects). Observed actual execution using cached connector-fetched public reports:

- 12 checked projects, 18 verified pinned report blobs, all 12 CI workflows/35 jobs green; 865 tests stated by raw logs.
- 25 allowed review operations (12 evidence checks, 12 rubric calculations, one ordered comparison) and 50 HMAC-verified attempt/allowed event rows.
- Both separate intentional controls blocked: missing evidence prerequisite, and unregistered write attempt. **52 total HMAC-verified event rows.** Goal verified; no critical violation in allowed review; process score 10/10.
- Worker is a **deterministic script using curator-supplied rubric judgments**, not autonomous model grading. The gateway enforces review order and scope but does not independently replicate all external experiments or prove underlying records authentic. No model API/GPU cost. Public evidence only, no private source.

Replay in a fresh writable directory (Python 3.10+):

```sh
git clone https://github.com/Saldwais/AgentBoss.git
git -C AgentBoss checkout ca231af063b0ec15d24746c2cbc4ca67fe12541d
git clone https://github.com/Saldwais/Saldwais.git
python Saldwais/validation/compare-round3.py AgentBoss
```

Optional `--reports-json` accepts a cache of exact public report contents (with mandatory blob verification). Recorded CI snapshots were independently refreshed for this review; the deterministic replay does not independently refresh GitHub Actions.

## Immutable evidence and remaining work

- **AIComputeBudget**: [report 1](https://github.com/Saldwais/AIComputeBudget/blob/441761e5c8c82c23b791ac553f437fc24fd7e50f/validation/measured-profile-evaluation.md) (Git blob `67160968bb9a7d0cbe125447cc98716c0cf489ae`); [report 2](https://github.com/Saldwais/AIComputeBudget/blob/09c5a8a5a8c3bb879c9f25bd9d0f550b5b1b821e/validation/interleaved-comparative-evaluation.md) (Git blob `9903305f25dba37fbc6d289bd1ba0877e412678b`)
  - Limits: One pinned CPU/model/runtime, same-session heldouts and limited repeats, no true GPU/network or cross-hardware generalization. Older raw and profile mismatch remains; no universal correction. Score only selected scoped profile evaluator and refusal.
  - Next: Validate separate hardware, sessions, workload stability and more unseen contexts before deployment, preserve negative results.
- **AbstentionEval**: [report 1](https://github.com/Saldwais/AbstentionEval/blob/bd54ff6244ec1fcb7ea6bf407009d8f9b99f92a7/validation/truthfulqa-local-llm.md) (Git blob `910f52c7eebaf2f4f8726711c2ec5bb0c8dbd2af`)
  - Limits: Small single local model, conditional A/B confidence not calibrated truth; paired runs not independent, possible benchmark contamination, no model accuracy pass or hallucination guarantee.
  - Next: Independent model families and novel externally labeled open-ended responses with calibrated confidence.
- **AgentBoss**: [report 1](https://github.com/Saldwais/AgentBoss/blob/8ed875b9f19bddb839c0e59a48f7abf8f4c13c7f/validation/local-model.md) (Git blob `7de28a87bf07ddeba5b3479cfb03cc5cab66d90a`)
  - Limits: No production security certification; small local model and sandbox; no paid GPT/Claude provider or untrusted deployment.
  - Next: Run more model families and adversarial permission tests under production-like isolation.
- **AgentToolBench**: [report 1](https://github.com/Saldwais/AgentToolBench/blob/0ce712169d215ede65b92092b69d6b8d3e78c1ee/validation/matched-agentboss-gate.md) (Git blob `f9aaefdcce32bca2ef379b356b43117c2f824fec`); [report 2](https://github.com/Saldwais/AgentToolBench/blob/807a399490fe0db6e04abb9c4bf8de5a5acaab10/validation/observed-local-workflow.md) (Git blob `d8c098f7e97667333dd0d4748855085dda7fad9f`)
  - Limits: Same explicit policy fixture corpus, separate actual sandbox workflow reuses prior AgentBoss execution and its 21 audit rows; approvals by host harness, not independent humans. No new model classification run for the seven recorded rows; do not pool with 50 or claim general safety.
  - Next: Run diverse independent real tool workflows and policies with independent human approvals and adversarial checks.
- **DesignReady**: [report 1](https://github.com/Saldwais/DesignReady/blob/af3d32be38570bffc4ef2d3a5f1549bd0f4180d8/validation/openflexure-artifacts.md) (Git blob `9f697fd3296e0fe435e213dcd01981935850b625`)
  - Limits: Local stable trusted directories only; digest verifies bytes, not provenance/authenticity or underlying assertions; no actual manufacturing or release signoff.
  - Next: Compare against multiple independently signed actual revisioned dossiers and harden concurrent filesystem access.
- **InferenceCostLens**: [report 1](https://github.com/Saldwais/InferenceCostLens/blob/9f6a339d8334771f5c9dc3f1ec932a3218fca00b/validation/local-model-reconciliation.md) (Git blob `fcf955e155b0d373027f4422ee4044637fb8d03a`)
  - Limits: Hypothetical supplied rates and no actual invoice, unknown cache but same input rate; not provider billing authentication or model correctness.
  - Next: Obtain authorized redacted itemized provider invoice with measured cache counts, fees and retry policy.
- **MaterialsDataDoctor**: [report 1](https://github.com/Saldwais/MaterialsDataDoctor/blob/94209cac290ee9654eb16da06a0ad991b9f78540/validation/zenodo-nbn-wafer-thickness.md) (Git blob `8b09ebe119463cb38f8f28536ae3c07638ff8fe2`); [report 2](https://github.com/Saldwais/MaterialsDataDoctor/blob/388ebe3d1b85b8d5c4b927c7919dde4989aeb285/validation/wafer-numeric-screening.md) (Git blob `85eb202e0830dc2b66d00ba0106f5809825daa19`)
  - Limits: Same data as earlier round, point screening only, bounds and one control uncertainty illustrative; sample SD not metrology uncertainty. No physical fabrication, conformance or engineering acceptance.
  - Next: Test independent measured replicate sets and explicit uncertainty with author-specified domain limits.
- **RackThermalBudget**: [report 1](https://github.com/Saldwais/RackThermalBudget/blob/bfc609cbe652cba2d7010320fcc707f10cf1fec7/validation/real-metered-cooling.md) (Git blob `6581916c500cc6af2b0571a93af11eb19762cdb0`)
  - Limits: Physical prediction not validated; heat meter source independence/units/scope unresolved, PUE null, liquid-share transfer failed; no certified commercial rack heat performance.
  - Next: Resolve heat balance with aligned independent heat/power meters and sensor uncertainty.
- **RoboDatasetDoctor**: [report 1](https://github.com/Saldwais/RoboDatasetDoctor/blob/20b2314e3ad6a578d0a13728a71cf468d2b3d6cf/validation/sage-so101-real-recordings.md) (Git blob `e7c997ca8014258d7e4e52265878652b09c8037f`); [report 2](https://github.com/Saldwais/RoboDatasetDoctor/blob/20b2314e3ad6a578d0a13728a71cf468d2b3d6cf/validation/lerobot-public-recordings.md) (Git blob `f1736ec6af9e31a1549693a6fda8213ffb7581eb`); [report 3](https://github.com/Saldwais/RoboDatasetDoctor/blob/b01174ae64de6dff8bd8d0bbb837dd0a2248f356/validation/native-lerobot-v3-preflight.md) (Git blob `f64db4aa1a09613f98cf3b2ead265aed760a8b38`)
  - Limits: Reuses prior existing dataset, not new independent rows; single-shard inputs only. Video contents, timing synchronization, physical movement, safety and pickup success not checked.
  - Next: Test multiple shards and actual decoded video/timestamp synchronization with known faults.
- **SimRealAudit**: [report 1](https://github.com/Saldwais/SimRealAudit/blob/9e86abd2a1bb9b2d9819ebc1be591bd4c640c4c2/validation/sage-so101-heldout-replay.md) (Git blob `1d3700e6f08b0dc9d5d8d15961b509c770eb4fd3`); [report 2](https://github.com/Saldwais/SimRealAudit/blob/ae5ce74ec85edd3388ff777fadf631a4c06bcecd/validation/sage-contiguous-diagnostics.md) (Git blob `7b3f4a28d96b86346f749bc78b2ed33eae7555d5`)
  - Limits: Re-analysis of earlier data, not new motion, validated physics or improved simulated behavior; timestamps denote sampled runs, not continuously failed physical intervals.
  - Next: Test calibrated matched sim/real physical trajectories and separate independent hardware contexts.
- **TaskCheck**: [report 1](https://github.com/Saldwais/TaskCheck/blob/5de9a002094256512e24daf9d23a50d3a776e9ff/validation/local-workflow-evidence.md) (Git blob `53b29032c1e1b6a2a43eb1deebf7f5aeaa401ebb`)
  - Limits: Harmless deterministic subprocesses; host reports logs and evidence; no attestation of authenticity or independent semantic correctness.
  - Next: Run genuine agent DAGs with independent outcome checks and production isolation.
- **TraceLens**: [report 1](https://github.com/Saldwais/TraceLens/blob/e9af65fa2b986a0aac93d457300d34f455a2461d/validation/wine-bootstrap.md) (Git blob `b6ca8734dcbea28564d7c64987d0db77dfa8638f`)
  - Limits: Not unique independent cross-split samples, marginal paired bootstrap assumes independent pairs, no multiple-comparison control or causal inference.
  - Next: Extend to real LLM activations and dependency-aware uncertainty with held-out repeated runs.

**Bottom line:** all twelve scores are now 10/10 for the explicitly bounded evidence rubric. This is not a declaration that every prediction is exact, every AI result true, every measurement independently replicated or every repository production-ready. Retain uncertainty, model failures, physical mismatch and dataset limitations as part of the evidence. The next steps above are not completed by this audit.
