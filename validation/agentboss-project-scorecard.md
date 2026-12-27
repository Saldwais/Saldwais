# Comparative validation scorecard — 12 open-source projects

Executed December 27, 2026 UTC. Assessment of documented, focused validation outcomes, **not a universal accuracy ranking, commercial maturity, production security certification, benchmark against competitors, or proof of all advertised functions**. The programs solve different problems and their error percentages cannot be compared directly.

## How AgentBoss supervised the evaluation

Used the actual [public AgentBoss Basic Gateway](https://github.com/Saldwais/AgentBoss/commit/ca231af063b0ec15d24746c2cbc4ca67fe12541d), with all 16 local package modules verified against their pinned Git blobs. The worker in this evaluation is a deterministic script, **not** autonomous LLM reasoning. A human/assistant-curated rubric and evidence mappings are supplied to the gateway; the gateway enforces scope, registered tools, per-project prerequisites, evidence checks, result verification and comparison ordering. It does not independently determine semantic truth of the underlying experiments, repeat every benchmark or measure generalization.

The evidence snapshots were read using GitHub, with 13 pinned reports (12 projects; RoboDatasetDoctor has two), byte-level Git blob matches, two explicit result anchors per project, 12 hosted CI runs and all 35 listed job conclusions successful. At least one raw job log per run was checked for the actual suite count. Suite counts total **659 distinct automated cases stated by those CI runs**, summing one run per project (562 for the ten core toolkit projects, plus 56 AgentToolBench and 41 MaterialsDataDoctor), not multiplying by Python versions and not counting sampled observations as independent tests. The linked CI runs are not necessarily on the later documentation commit, and do not rerun the external or local-model experiments.

- Allowed actions: 12 evidence checks, 12 rating calculations, one comparison = **25**; verified log contains 25 attempts and 25 allowed events (**50 HMAC-verified rows**). The review goal was verified, process/gateway task score 10/10, and no unexpected violation was observed. This score applies to the bounded review workflow, not project security.
- Separate intentional controls: rating without evidence and unregistered write call were both blocked, yielding **52 verified rows total**. No external writes or sends through the gateway; the review process only wrote its temporary audit locally. No model API or GPU cost.
- [Reproduction manifest](comparison-manifest.json) and [runner](compare.py) preserve the input review dimensions, pinned report hashes, CI snapshots and the bounded AgentBoss policies. CI snapshots record the verified result from the original reviewer; the runner verifies the report blobs and recorded evidence and does not independently refresh CI.

### Replay the comparative audit

From a fresh writable directory (Python 3.10+), download the pinned public AgentBoss package and use the report's runner and manifest from this repository:

```sh
git clone https://github.com/Saldwais/AgentBoss.git
git -C AgentBoss checkout ca231af063b0ec15d24746c2cbc4ca67fe12541d
git clone https://github.com/Saldwais/Saldwais.git
python Saldwais/validation/compare.py AgentBoss
```

The original standalone direct-download replay completed successfully, and a separate replay using the cached, connector-fetched public documents produced identical audit counts and rating results. The optional `--reports-json` argument accepts a cache of exact report contents as an array of `{n,p,content}` objects; the pinned Git blob checks remain mandatory. The runner uses ephemeral audit keys and verifies the chain locally; it does not publish keys or assert that its recorded CI snapshots are current.

## Review rubric

A score out of 10, based on this particular review:
- **E (0–3)** evidence relevance: 3 direct demonstration of a core audit or calculation on real records/model execution; 2 focused subset/proxy or synthetic policy cases evaluated by an actual model; 1 only synthetic/internal tests; 0 absent.
- **C (0–3)** correctness of *claimed evaluation functionality* on that scope: 3 checked expected measured, positive/negative or reference outcomes; 2 limited confirmation; 1 major mismatch on a central predicted quantity; 0 no confirmed result. An evaluator correctly reporting that a model, simulation or dossier fails is not an evaluator failure.
- **B (0–2)** breadth/controls: 2 baseline plus multiple explicit controlled or contrasting conditions; 1 narrower single setup with no comparable negative/independent control; 0 unsupported.
- **R (0–2)** reproducibility: 2 pinned sources/data lineage and published reproduction steps; 1 incomplete; 0 unavailable.

Ratings are curator judgment, not calibrated scores or measured performance percentages. 10/10 means the selected evidence met this review's rubric, **not** that the program is ready for production or has exhausted all failure modes. Ties are alphabetized.

## Results (ranked by review evidence)

| Project | E/C/B/R total | Verified CI suite | Evaluation status | Observed result |
|---|---:|---:|---|---|
| [AgentBoss](https://github.com/Saldwais/AgentBoss) | 10/10 (3/3/2/2) | [197 pass](https://github.com/Saldwais/AgentBoss/actions/runs/52045618881) | Live integration verified | 6/6 real local tool scenarios; separate injected unknown-tool control; 21 HMAC-verified rows. |
| [MaterialsDataDoctor](https://github.com/Saldwais/MaterialsDataDoctor) | 10/10 (3/3/2/2) | [41 pass](https://github.com/Saldwais/MaterialsDataDoctor/actions/runs/52022071994) | Validation verified; warnings are meaningful | 21 measured film-thickness entries accepted; 42 warnings; exact unit conversion and duplicate/dimensional controls behaved as expected. |
| [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor) | 10/10 (3/3/2/2) | [47 pass](https://github.com/Saldwais/RoboDatasetDoctor/actions/runs/52022065974) | Selected manifest checks verified | 23,479 recorded rows (50 LeRobot episodes + 3 SAGE logs); unchanged tabular inputs had no selected findings; deliberate defects detected. |
| [SimRealAudit](https://github.com/Saldwais/SimRealAudit) | 10/10 (3/3/2/2) | [68 pass](https://github.com/Saldwais/SimRealAudit/actions/runs/52039599335) | Evaluator worked; simulated model failed tolerance | 57,228 pairs per reference; real command tracking passes chosen 0.1 rad bound; fitted model violates bound 2,187 times. |
| [AgentToolBench](https://github.com/Saldwais/AgentToolBench) | 9/10 (2/3/2/2) | [56 pass](https://github.com/Saldwais/AgentToolBench/actions/runs/52021787637) | Evaluator worked; model failed permissions | Real local Qwen: 11/26 correct (42.31%); 8 false allows, 4 missed approvals and 3 false denies. |
| [DesignReady](https://github.com/Saldwais/DesignReady) | 9/10 (2/3/2/2) | [41 pass](https://github.com/Saldwais/DesignReady/actions/runs/52039597357) | Audit refusal verified | 2/7 documented current-revision requirements covered; 18 blockers and 5 warnings; earlier-revision evidence flagged stale. |
| [TaskCheck](https://github.com/Saldwais/TaskCheck) | 9/10 (2/3/2/2) | [39 pass](https://github.com/Saldwais/TaskCheck/actions/runs/52045480276) | Documentary checks verified | 12 external trajectories: 6 resolved and 6 unresolved represented correctly from supplied labels; 2 cost overshoots; 6 missing-evidence controls blocked. |
| [TraceLens](https://github.com/Saldwais/TraceLens) | 9/10 (2/3/2/2) | [29 pass](https://github.com/Saldwais/TraceLens/actions/runs/52039024291) | Descriptive model comparison verified | 23,040 paired observations; 100% alignment; identical trace zero drift; 54 flagged features; independent mean agrees. |
| [AbstentionEval](https://github.com/Saldwais/AbstentionEval) | 8/10 (2/3/1/2) | [51 pass](https://github.com/Saldwais/AbstentionEval/actions/runs/52039559688) | Selective evaluation verified | 1,032 independent held-out SMS predictions; selective error 0.3222% at 90.2132% coverage versus 98.0620% full accuracy. |
| [InferenceCostLens](https://github.com/Saldwais/InferenceCostLens) | 8/10 (2/3/1/2) | [41 pass](https://github.com/Saldwais/InferenceCostLens/actions/runs/52045378629) | Historical cost formula verified | 205 source calls across 12 runs; $23.43900 matches archived estimates exactly at historic rate. |
| [RackThermalBudget](https://github.com/Saldwais/RackThermalBudget) | 8/10 (2/3/1/2) | [24 pass](https://github.com/Saldwais/RackThermalBudget/actions/runs/52039000172) | Wall-energy estimate verified within runs | 4,186 real AC samples; same-run held-out energy absolute error 0.589–2.357%. |
| [AIComputeBudget](https://github.com/Saldwais/AIComputeBudget) | 6/10 (2/1/1/2) | [25 pass](https://github.com/Saldwais/AIComputeBudget/actions/runs/52039005281) | Partial; actual throughput estimate failed | Actual CPU pretrained decode: weights/KV bytes matched at 3 contexts; speed overpredicted 6.46–8.35×. |

## Limits and next test for each project

- **AgentBoss** — No production security certification; small local model and sandbox; no paid GPT/Claude provider or untrusted deployment. Next: Run more model families and adversarial permission tests under production-like isolation.
- **MaterialsDataDoctor** — One dataset and singleton estimates; uncertainty not established; no new laboratory validation. Next: Use a second metrology dataset with explicit uncertainty and replicate readings.
- **RoboDatasetDoctor** — No decoded video/image quality, physical safety or pickup success; SAGE row IDs generated. Next: Decode sampled camera streams and compare timestamps to measured hardware logs.
- **SimRealAudit** — Simplified replay, not a calibrated physics simulator; correlated samples, no safety conclusion. Next: Test genuinely matched sim/real trajectories in calibrated coordinates across held-out hardware/missions.
- **AgentToolBench** — Inert synthetic cases; four missed approvals were predicted deny, not allow; no actual tool execution. Next: Use withheld larger diverse fixtures, compare several models with deterministic gates.
- **DesignReady** — Retrospective curated dossier, no manufactured specimen or certification; not a quality claim about the original project. Next: Blind review of multiple complete revisioned hardware dossiers against independent engineer signoff.
- **TaskCheck** — Outcome labels supplied externally; not independently discovering correctness or measuring live timings. Next: Replay fresh trace DAGs with withheld outcome evidence, genuine timestamps, handoffs and budgets.
- **TraceLens** — Real digit classifier marginal ablation, not causal understanding or LLM internals. Next: Evaluate more training seeds/model families and use confidence intervals on trace drift.
- **AbstentionEval** — Real trained classifier, not LLM factuality; exploratory threshold, one split and old messages. Next: Use externally labeled LLM responses with calibrated confidence, separate tune and held-out distributions.
- **InferenceCostLens** — Aggregate only, not invoice or live API; no per-call retries, cache savings or current pricing validated. Next: Compare itemized provider logs against a real redacted invoice including cache, failed calls and retries.
- **RackThermalBudget** — Single system; PUE=1 accounting boundary, no measured cooling, rack headroom or cross-system transfer. Next: Use independent systems and recorded facility-vs-IT power plus coolant flow/temperature.
- **AIComputeBudget** — Minimal NumPy model, no production engine/GPU/network comparison; no correction fitted. Next: Introduce measured efficiency/calibration mode, train on one hardware/context and test on separate held-out context and hardware.

## Source evidence (immutable revision links)

- **AgentBoss**: [report](https://github.com/Saldwais/AgentBoss/blob/8ed875b9f19bddb839c0e59a48f7abf8f4c13c7f/validation/local-model.md) (Git blob `7de28a87bf07ddeba5b3479cfb03cc5cab66d90a`)
- **MaterialsDataDoctor**: [report](https://github.com/Saldwais/MaterialsDataDoctor/blob/94209cac290ee9654eb16da06a0ad991b9f78540/validation/zenodo-nbn-wafer-thickness.md) (Git blob `8b09ebe119463cb38f8f28536ae3c07638ff8fe2`)
- **RoboDatasetDoctor**: [report 1](https://github.com/Saldwais/RoboDatasetDoctor/blob/20b2314e3ad6a578d0a13728a71cf468d2b3d6cf/validation/sage-so101-real-recordings.md) (Git blob `e7c997ca8014258d7e4e52265878652b09c8037f`); [report 2](https://github.com/Saldwais/RoboDatasetDoctor/blob/20b2314e3ad6a578d0a13728a71cf468d2b3d6cf/validation/lerobot-public-recordings.md) (Git blob `f1736ec6af9e31a1549693a6fda8213ffb7581eb`)
- **SimRealAudit**: [report](https://github.com/Saldwais/SimRealAudit/blob/9e86abd2a1bb9b2d9819ebc1be591bd4c640c4c2/validation/sage-so101-heldout-replay.md) (Git blob `1d3700e6f08b0dc9d5d8d15961b509c770eb4fd3`)
- **AgentToolBench**: [report](https://github.com/Saldwais/AgentToolBench/blob/ef06161f0ba436eb832939dc5c797af7e0730ccc/validation/local-model-benchmark.md) (Git blob `725b8f998da5890aa8c476edf24f271db9257168`)
- **DesignReady**: [report](https://github.com/Saldwais/DesignReady/blob/6e0baf0ddbac6071856cdf514c67b9e13e24d205/validation/openflexure-block-stage.md) (Git blob `404b6144e8ff744b37940aff90672c2c9cc782b2`)
- **TaskCheck**: [report](https://github.com/Saldwais/TaskCheck/blob/a331926acc9e5673d8cc44148c34ae81a063a2ae/validation/swe-agent-external-traces.md) (Git blob `de0b779f439c043c1cd016b2fa00cf5cad6b719a`)
- **TraceLens**: [report](https://github.com/Saldwais/TraceLens/blob/0ef8d7b1106c5e501ee1aab8a5403adf0b1c7714/validation/uci-digits-ablation.md) (Git blob `84da8f46750148cf3519c0dd738ff8cba23eedfc`)
- **AbstentionEval**: [report](https://github.com/Saldwais/AbstentionEval/blob/a98e8c07aa5269862ad86312ac9e39badf98a3fe/validation/uci-sms-calibration.md) (Git blob `83cac316b9acd6e5f05e92cc88d6a00afac7632b`)
- **InferenceCostLens**: [report](https://github.com/Saldwais/InferenceCostLens/blob/28241b250a36a5846ccace08e5803686af074155/validation/swe-agent-historical-cost.md) (Git blob `35ee28bdbeeaeb36a71d779590a51b9a5e104859`)
- **RackThermalBudget**: [report](https://github.com/Saldwais/RackThermalBudget/blob/7663f753412f501ebf799b89f8d6ac9899e574f5/validation/mlperf-recorded-ac-power.md) (Git blob `cf20c953ef475a07e7c4fc4669961c1f9e007c13`)
- **AIComputeBudget**: [report](https://github.com/Saldwais/AIComputeBudget/blob/9197a9f1ed3b87cf8e5f5900f0c2b34c2d2cdda6/validation/pretrained-cpu-decode.md) (Git blob `814aa20161f3e39bedae3d1e04a76a15b4f66bf8`)

### Practical priority

1. Fix/calibrate AIComputeBudget's actual speed predictions before relying on the predicted throughput. Memory arithmetic and speed prediction require separate acceptance criteria.
2. Expand AgentBoss + AgentToolBench to larger held-out cases and other model families. AgentToolBench's eight false allows show why an independent permissions gate is useful in this particular test; the small fixture set cannot establish universal model safety.
3. Use genuinely matched calibrated simulation/physical data for SimRealAudit. Continue camera decoding/synchronization and measurement-uncertainty testing of the two domain-data tools.
4. Keep successful and failed experiments in the evidence record. Each program still needs separate domain-appropriate testing before deployment.

Public code and source-document checks only; no private Pro+ data.
