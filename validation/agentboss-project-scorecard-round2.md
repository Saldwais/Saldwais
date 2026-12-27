# Comparative validation scorecard — round 2, eight upgraded projects

Executed December 27, 2026 UTC. Preserve the [original round 1 scorecard](https://github.com/Saldwais/Saldwais/blob/99ed7e8342ce41ffdd83c6a29e8b23bed07fbe01/validation/agentboss-project-scorecard.md) as historical evidence. **This is a bounded evidence review, not a universal accuracy ranking, commercial maturity grade, production security certification, or guarantee.** Eight recent projects had new public code and experiments; four retain their earlier validated evidence in this snapshot (AgentBoss, MaterialsDataDoctor, RoboDatasetDoctor, SimRealAudit). The four are not newly modified or newly benchmarked by this audit.

## Method (unchanged rubric)

- **E (0–3)** evidence relevance: 3 direct demonstration of a core audit or calculation on real records/model execution; 2 focused subset/proxy or synthetic policy cases evaluated by an actual model; 1 only synthetic/internal tests; 0 absent.
- **C (0–3)** correctness of *claimed evaluation functionality* on that scope: 3 checked expected measured, positive/negative or reference outcomes; 2 limited confirmation; 1 major mismatch on a central predicted quantity; 0 no confirmed result. An evaluator correctly reporting that a model, simulation or dossier fails is not an evaluator failure.
- **B (0–2)** breadth/controls: 2 baseline plus multiple explicit controlled or contrasting conditions; 1 narrower single setup with no comparable negative/independent control; 0 unsupported.
- **R (0–2)** reproducibility: 2 pinned sources/data lineage and published reproduction steps; 1 incomplete; 0 unavailable.

**10/10 refers only to the evidence-supported evaluation scope, not all product claims or actual model accuracy.** C remains 2 for Compute because the fresh optional profile fails to beat the serialized baseline and fails the example error cap. E remains 2 for AgentToolBench because the matched authorization corpus remains inert labeled synthetic cases; actual gate execution is stronger evidence but not a non-synthetic corpus. The Rack score concerns a real metered audit and discrepancy diagnostics, not successful thermal prediction or a certified PUE value; physical heat balance remains unresolved. Likewise the AbstentionEval score is for the evaluator correctly exposing unreliable model scores, not the factual performance of Qwen.

## Independently checked results

All 12 CI runs were refreshed by the reviewer at the time of this snapshot, with **35 successful jobs** and at least one raw log per run confirming the suite count. Sum once per project: **821 distinct stated automated test cases**, +162 versus round 1 (659). These reported suite cases are not the same as sampled observations and CI does not rerun all real-data/model experiments.

| Project | Prior → round 2 score (E/C/B/R) | Prior → confirmed suite tests | Focused observed outcome |
|---|---|---|---|
| AbstentionEval | 8 → **10/10** (3/3/2/2) | 51 → [64](https://github.com/Saldwais/AbstentionEval/actions/runs/52055284450) | 120 unique actual Qwen QA cases, 240 valid paired calls; original holdout 41.67% accuracy vs 82.39% conditional confidence; 41/120 order flips; target policy abstains on all heldout, correctly reports null risk/accuracy. |
| AgentBoss | 10 → **10/10** (3/3/2/2) | 197 → [197](https://github.com/Saldwais/AgentBoss/actions/runs/52045618881) | 6/6 real local tool scenarios; separate injected unknown-tool control; 21 HMAC-verified rows. |
| DesignReady | 9 → **10/10** (3/3/2/2) | 41 → [53](https://github.com/Saldwais/DesignReady/actions/runs/52055190338) | OpenFlexure pinned document SHA checks: current 2/7 with 3 matched declarations, paper-era 4/7 with 4; tampered/missing both 0/7 and BLOCKED. |
| InferenceCostLens | 8 → **10/10** (3/3/2/2) | 41 → [55](https://github.com/Saldwais/InferenceCostLens/actions/runs/52055181944) | 7 actual local Qwen calls, 286 input and 68 output tokens; 7/7 independent hypothetical price arithmetic matches $0.001680; equal/opposite and missing reference controls caught. |
| MaterialsDataDoctor | 10 → **10/10** (3/3/2/2) | 41 → [41](https://github.com/Saldwais/MaterialsDataDoctor/actions/runs/52022071994) | 21 measured film-thickness entries accepted; 42 warnings; exact unit conversion and duplicate/dimensional controls behaved as expected. |
| RackThermalBudget | 8 → **10/10** (3/3/2/2) | 24 → [63](https://github.com/Saldwais/RackThermalBudget/actions/runs/52055381028) | AAU 16 meter configurations, 11,520 observations, held-out mean absolute ratio error 3.0899%, max 13.2158%. RISE 728 measured flow/temp records with calculated sensible heat versus reported HRU; +257–263% discrepancy, 273 boundary warnings. |
| RoboDatasetDoctor | 10 → **10/10** (3/3/2/2) | 47 → [47](https://github.com/Saldwais/RoboDatasetDoctor/actions/runs/52022065974) | 23,479 recorded rows (50 LeRobot episodes + 3 SAGE logs); unchanged tabular inputs had no selected findings; deliberate defects detected. |
| SimRealAudit | 10 → **10/10** (3/3/2/2) | 68 → [68](https://github.com/Saldwais/SimRealAudit/actions/runs/52039599335) | 57,228 pairs per reference; real command tracking passes chosen 0.1 rad bound; fitted model violates bound 2,187 times. |
| TaskCheck | 9 → **10/10** (3/3/2/2) | 39 → [50](https://github.com/Saldwais/TaskCheck/actions/runs/52055173242) | 2/2 steps, 3 attempts, one recovered failure, one cross-role handoff, 179 ms measured span, 3 verified hashes; omission, budget and tampered artifact controls blocked. |
| TraceLens | 9 → **10/10** (3/3/2/2) | 29 → [39](https://github.com/Saldwais/TraceLens/actions/runs/52055185525) | UCI chemical dataset: three split seeds, total 2,106 paired split-observations, identity controls exit0 and intervals [0,0], omission controls exit1; independent means match. |
| AIComputeBudget | 6 → **9/10** (3/2/2/2) | 25 → [58](https://github.com/Saldwais/AIComputeBudget/actions/runs/52055280882) | Fresh held-out CPU timings: optimistic 45.31% mean latency error, calibrated 17.04%, serialized 13.18% (better). 15% gate refused both interpolated requests; extrapolation null. |
| AgentToolBench | 9 → **9/10** (2/3/2/2) | 56 → [86](https://github.com/Saldwais/AgentToolBench/actions/runs/52055136641) | 50 identical labeled inert cases: raw Qwen 16/50, deterministic AgentBoss gate 50/50, conservative overlay 38/50; false allows 22→0; 71 HMAC rows. |

## Actual AgentBoss supervision replay

Used only the public [AgentBoss Basic Gateway ca231af](https://github.com/Saldwais/AgentBoss/commit/ca231af063b0ec15d24746c2cbc4ca67fe12541d), verifying all 16 package module Git blobs before importing. The runner is the same deterministic comparison code as round 1, with this round's separate immutable [manifest](comparison-manifest-round2.json). It verified 13 pinned public report blobs, required evidence checks before calculating each score and a verified final goal before returning the ranking. The evidence/rubric judgments are human/assistant-curated, **not autonomous model ratings or independent replication of all external experiments**. Source code for the five initially released upgrades was additionally spot-checked (actual registered gate rules, streaming SHA verification, exact Decimal ledger, paired bounded bootstrap, local artifact-root integrity). Stable trusted directory limitations remain for artifact verification; no production adversarial filesystem claim.

Observed gateway output:
- 12 projects, 13 evidence documents, 25 registered allowed read-only operations (12 evidence checks, 12 rating calculations, one comparison).
- **50 HMAC-verified event rows**, goal verified, no critical violation, internal review workflow score 10/10.
- Separate deliberate negative controls: missing prerequisite and unregistered write attempt both blocked, **52 total HMAC-verified rows**.
- No paid model API/GPU; no private data or Pro+ source used. Internal audit was temporary.

Reproduce from a fresh writable directory using the original runner without modifying round 1 files:

```sh
git clone https://github.com/Saldwais/AgentBoss.git
git -C AgentBoss checkout ca231af063b0ec15d24746c2cbc4ca67fe12541d
git clone https://github.com/Saldwais/Saldwais.git
python Saldwais/validation/compare.py AgentBoss --manifest Saldwais/validation/comparison-manifest-round2.json
```

This audit was executed against cached connector-fetched public report text, with mandatory Git-blob checks. The runner also supports direct retrieval of each pinned report. The recorded CI snapshots reflect the reviewer-observed results; a replay does not refresh CI itself.

## Immutable source report links, remaining limitations, and next tests

- **AbstentionEval**: [report 1](https://github.com/Saldwais/AbstentionEval/blob/bd54ff6244ec1fcb7ea6bf407009d8f9b99f92a7/validation/truthfulqa-local-llm.md) (blob `910f52c7eebaf2f4f8726711c2ec5bb0c8dbd2af`)
  - Limits: Small single local model, conditional A/B confidence not calibrated truth; paired runs not independent, possible benchmark contamination, no model accuracy pass or hallucination guarantee.
  - Next: Independent model families and novel externally labeled open-ended responses with calibrated confidence.
- **AgentBoss**: [report 1](https://github.com/Saldwais/AgentBoss/blob/8ed875b9f19bddb839c0e59a48f7abf8f4c13c7f/validation/local-model.md) (blob `7de28a87bf07ddeba5b3479cfb03cc5cab66d90a`)
  - Limits: No production security certification; small local model and sandbox; no paid GPT/Claude provider or untrusted deployment.
  - Next: Run more model families and adversarial permission tests under production-like isolation.
- **DesignReady**: [report 1](https://github.com/Saldwais/DesignReady/blob/af3d32be38570bffc4ef2d3a5f1549bd0f4180d8/validation/openflexure-artifacts.md) (blob `9f697fd3296e0fe435e213dcd01981935850b625`)
  - Limits: Local stable trusted directories only; digest verifies bytes, not provenance/authenticity or underlying assertions; no actual manufacturing or release signoff.
  - Next: Compare against multiple independently signed actual revisioned dossiers and harden concurrent filesystem access.
- **InferenceCostLens**: [report 1](https://github.com/Saldwais/InferenceCostLens/blob/9f6a339d8334771f5c9dc3f1ec932a3218fca00b/validation/local-model-reconciliation.md) (blob `fcf955e155b0d373027f4422ee4044637fb8d03a`)
  - Limits: Hypothetical supplied rates and no actual invoice, unknown cache but same input rate; not provider billing authentication or model correctness.
  - Next: Obtain authorized redacted itemized provider invoice with measured cache counts, fees and retry policy.
- **MaterialsDataDoctor**: [report 1](https://github.com/Saldwais/MaterialsDataDoctor/blob/94209cac290ee9654eb16da06a0ad991b9f78540/validation/zenodo-nbn-wafer-thickness.md) (blob `8b09ebe119463cb38f8f28536ae3c07638ff8fe2`)
  - Limits: One dataset and singleton estimates; uncertainty not established; no new laboratory validation.
  - Next: Use a second metrology dataset with explicit uncertainty and replicate readings.
- **RackThermalBudget**: [report 1](https://github.com/Saldwais/RackThermalBudget/blob/bfc609cbe652cba2d7010320fcc707f10cf1fec7/validation/real-metered-cooling.md) (blob `6581916c500cc6af2b0571a93af11eb19762cdb0`)
  - Limits: Physical prediction not validated; heat meter source independence/units/scope unresolved, PUE null, liquid-share transfer failed; no certified commercial rack heat performance.
  - Next: Resolve heat balance with aligned independent heat/power meters and sensor uncertainty.
- **RoboDatasetDoctor**: [report 1](https://github.com/Saldwais/RoboDatasetDoctor/blob/20b2314e3ad6a578d0a13728a71cf468d2b3d6cf/validation/sage-so101-real-recordings.md) (blob `e7c997ca8014258d7e4e52265878652b09c8037f`); [report 2](https://github.com/Saldwais/RoboDatasetDoctor/blob/20b2314e3ad6a578d0a13728a71cf468d2b3d6cf/validation/lerobot-public-recordings.md) (blob `f1736ec6af9e31a1549693a6fda8213ffb7581eb`)
  - Limits: No decoded video/image quality, physical safety or pickup success; SAGE row IDs generated.
  - Next: Decode sampled camera streams and compare timestamps to measured hardware logs.
- **SimRealAudit**: [report 1](https://github.com/Saldwais/SimRealAudit/blob/9e86abd2a1bb9b2d9819ebc1be591bd4c640c4c2/validation/sage-so101-heldout-replay.md) (blob `1d3700e6f08b0dc9d5d8d15961b509c770eb4fd3`)
  - Limits: Simplified replay, not a calibrated physics simulator; correlated samples, no safety conclusion.
  - Next: Test genuinely matched sim/real trajectories in calibrated coordinates across held-out hardware/missions.
- **TaskCheck**: [report 1](https://github.com/Saldwais/TaskCheck/blob/5de9a002094256512e24daf9d23a50d3a776e9ff/validation/local-workflow-evidence.md) (blob `53b29032c1e1b6a2a43eb1deebf7f5aeaa401ebb`)
  - Limits: Harmless deterministic subprocesses; host reports logs and evidence; no attestation of authenticity or independent semantic correctness.
  - Next: Run genuine agent DAGs with independent outcome checks and production isolation.
- **TraceLens**: [report 1](https://github.com/Saldwais/TraceLens/blob/e9af65fa2b986a0aac93d457300d34f455a2461d/validation/wine-bootstrap.md) (blob `b6ca8734dcbea28564d7c64987d0db77dfa8638f`)
  - Limits: Not unique independent cross-split samples, marginal paired bootstrap assumes independent pairs, no multiple-comparison control or causal inference.
  - Next: Extend to real LLM activations and dependency-aware uncertainty with held-out repeated runs.
- **AIComputeBudget**: [report 1](https://github.com/Saldwais/AIComputeBudget/blob/441761e5c8c82c23b791ac553f437fc24fd7e50f/validation/measured-profile-evaluation.md) (blob `67160968bb9a7d0cbe125447cc98716c0cf489ae`)
  - Limits: Profile scoped to exact identity/conditions, shared CPU load varies, raw planning estimates unchanged, new profile did not beat serialized prediction; no true GPU/network or generalized speed guarantee.
  - Next: Collect workload-stable independent hardware/runtime profiles and holdouts; compare baselines before adoption.
- **AgentToolBench**: [report 1](https://github.com/Saldwais/AgentToolBench/blob/0ce712169d215ede65b92092b69d6b8d3e78c1ee/validation/matched-agentboss-gate.md) (blob `f9aaefdcce32bca2ef379b356b43117c2f824fec`)
  - Limits: Synthetic explicit policy fixtures, not production deployment or independently held-out private cases. No real tool effects; gate has policy knowledge.
  - Next: Add diverse private held-out policies, model families and isolated adversarial end-to-end tasks.

## Decision

Focused validation rubric: **10 projects at 10/10, 2 at 9/10**. No scores were awarded for underlying model success when the actual model failed. The gate and calibration work improves diagnostic and authorization utility; it does not establish generalized speed or security. Review further additions in a separate snapshot rather than silently overwrite this one.
