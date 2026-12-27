# Saleh Aldwais, Ph.D.

**Mechanical engineer · Physical AI · Robotics · Agent reliability · Materials science**

I build and test systems at the intersection of hardware, software, and applied research. My work spans materials characterization, robot perception and control prototypes, and tools for inspecting the actions of AI agents.

## Featured projects

| Project | What it does | Evidence / status |
|---|---|---|
| [AgentBoss](https://github.com/Saldwais/AgentBoss) | Python supervision gateway for tool-using AI agents, with approvals, policy checks, evidence and audit reports. | MIT-licensed developer preview; run the documented tests and examples. |
| [RoboPilot](https://github.com/Saldwais/robopilot) | Local, phone-friendly robotics control and camera interface; ROS 2 exploration. | Prototype; hardware validation remains in progress. |
| [RoboRecognizer](https://github.com/Saldwais/RoboRecognizer) | Object recognition and natural-language summaries for robot-camera views. | Local computer-vision experiment with clearly stated limitations. |
| [Human–robot bottle handoff](https://github.com/Saldwais/maker-arm-bottle-handoff) | Hackathon experiment with robot manipulation, multiple cameras, and a human handoff. | Recorded demonstration and test notes; not a validated success rate. |
| [DARK ROAD](https://github.com/Saldwais/DARK-ROAD) | Browser-based game experiment with story, exploration, and interaction. | Public playable showcase, not open-source game code. |

## New reproducibility tools

The following standalone MIT-licensed tools run offline on a laptop without API keys. The counts are verified local unit/CLI tests, not real-world performance claims.

| Tool | Purpose | Local tests |
|---|---|---:|
| [AgentToolBench](https://github.com/Saldwais/AgentToolBench) | Compare tool-call allow/deny/approval decisions against synthetic offline fixtures. | 56 |
| [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor) | Flag timestamp gaps, missing camera/action metadata, duplicate frames and user-defined out-of-range values in exported robot demonstrations. | 47 |
| [MaterialsDataDoctor](https://github.com/Saldwais/MaterialsDataDoctor) | Normalize measurement units, check uncertainty and repeats, and report data lineage for materials CSV records. | 41 |

## Ten engineering and AI research challenges — open-source toolkit

Ten practical, independent tools that address **specific measurable parts** of these research challenges. All run locally using supplied inputs. Collectively, **562 distinct automated tests** passed (counting each test once, not multiplying by CI Python versions). The CI links are the verified runs for those suites; synthetic/model-based fixtures do not establish real datacenter, robot, or production-model performance.

| Research challenge | Project | Scope | Tests / CI |
|---|---|---|---:|
| AI energy and cooling | [RackThermalBudget](https://github.com/Saldwais/RackThermalBudget) | Model rack power, cooling flow, headroom and energy cost; explicit input assumptions. | [24 passed](https://github.com/Saldwais/RackThermalBudget/actions/runs/52039000172) |
| Compute, memory and network bottlenecks | [AIComputeBudget](https://github.com/Saldwais/AIComputeBudget) | Estimate model memory footprint and compute, memory or network limiting throughput. | [25 passed](https://github.com/Saldwais/AIComputeBudget/actions/runs/52039005281) |
| AI operating cost | [InferenceCostLens](https://github.com/Saldwais/InferenceCostLens) | Estimate token, caching, retry and model scenario costs from supplied logs and prices. | [41 passed](https://github.com/Saldwais/InferenceCostLens/actions/runs/52038929476) |
| Long-horizon agent reliability | [TaskCheck](https://github.com/Saldwais/TaskCheck) | Replay step dependencies, failures, retries, handoffs, evidence and budgets. | [39 passed](https://github.com/Saldwais/TaskCheck/actions/runs/52039218794) |
| Agent security and permissions | [AgentBoss](https://github.com/Saldwais/AgentBoss) | Local tool authorization, approvals, checks and audit evidence. | [197 passed](https://github.com/Saldwais/AgentBoss/actions/runs/51873609002) |
| Hallucination / overconfidence | [AbstentionEval](https://github.com/Saldwais/AbstentionEval) | Evaluate labeled predictions, confidence calibration and selective accuracy. | [51 passed](https://github.com/Saldwais/AbstentionEval/actions/runs/52039559688) |
| Model interpretability | [TraceLens](https://github.com/Saldwais/TraceLens) | Compare supplied feature attributions and identify inconsistent observations. | [29 passed](https://github.com/Saldwais/TraceLens/actions/runs/52039024291) |
| Physical AI training data quality | [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor) | Audit demonstration manifests for missing streams, timing and action metadata. | [47 passed](https://github.com/Saldwais/RoboDatasetDoctor/actions/runs/52022065974) |
| Simulation-to-reality gap | [SimRealAudit](https://github.com/Saldwais/SimRealAudit) | Compare time-aligned simulated and observed numeric trajectories; quantify errors and lag. | [68 passed](https://github.com/Saldwais/SimRealAudit/actions/runs/52039599335) |
| Design-to-manufacturing handoff | [DesignReady](https://github.com/Saldwais/DesignReady) | Audit requirements, revision-specific verification evidence and manufacturing readiness records. | [41 passed](https://github.com/Saldwais/DesignReady/actions/runs/52039597357) |

## External datasets and live local-model validation

**December 27, 2026 UTC.** Beyond the automated unit suites, all ten toolkit programs have now been executed against real external recordings, published experiment/agent records, real trained models, or a live local-model integration. MaterialsDataDoctor was also evaluated on published laboratory observations, and AgentToolBench was exercised with actual local-model classification of its policy fixtures. These are focused tests with distinct metrics and limitations, **not** universal accuracy, real-world deployment, or certification claims. Failed or mismatched outcomes are recorded as evidence, not hidden.

| Project | Reproducible evidence and observed result |
|---|---|
| [RackThermalBudget](https://github.com/Saldwais/RackThermalBudget/blob/main/validation/mlperf-recorded-ac-power.md) | 4,186 archived real AC power samples; held-out within-run energy error 0.59–2.36%; cooling/PUE not measured. |
| [AIComputeBudget](https://github.com/Saldwais/AIComputeBudget/blob/main/validation/pretrained-cpu-decode.md) | Real CPU decode with pretrained GPT-Neo: weight/KV bytes matched; ideal throughput estimate overpredicted measured speed 6.46–8.35×. This is a documented limitation, not a speed pass. |
| [InferenceCostLens](https://github.com/Saldwais/InferenceCostLens/blob/main/validation/swe-agent-historical-cost.md) | 12 external GPT-4 trajectories, 205 source calls; recomputed historical aggregate estimate $23.43900 matches recorded estimates (not invoice). |
| [TaskCheck](https://github.com/Saldwais/TaskCheck/blob/main/validation/swe-agent-external-traces.md) | 12 external trajectories; 6 resolved/6 unresolved correctly represented using supplied official outcomes; flagged 2 cost-budget overruns and 6 missing-evidence controls. |
| [AgentBoss](https://github.com/Saldwais/AgentBoss/blob/main/validation/local-model.md) | Live Qwen2.5-0.5B CPU integration; 6/6 model-driven scenarios and separate injected unknown-tool control; 21 verified audit entries in final run. Public Basic only. |
| [AbstentionEval](https://github.com/Saldwais/AbstentionEval/blob/main/validation/uci-sms-calibration.md) | Actual trained SMS classifier, 1,032 held-out messages; selective error 0.322% at 90.21% coverage (not an LLM factuality test). |
| [TraceLens](https://github.com/Saldwais/TraceLens/blob/main/validation/uci-digits-ablation.md) | 23,040 paired feature-ablation observations on real digit datasets; identical control zero drift; independent fits flagged 54 features. |
| [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor/blob/main/validation/sage-so101-real-recordings.md) | 23,479 real recorded rows across LeRobot and SAGE; audit found no selected original tabular issues and detected controlled corruption. Images not evaluated. [LeRobot report](https://github.com/Saldwais/RoboDatasetDoctor/blob/main/validation/lerobot-public-recordings.md). |
| [SimRealAudit](https://github.com/Saldwais/SimRealAudit/blob/main/validation/sage-so101-heldout-replay.md) | 57,228 real measured/estimated axis pairs per reference; simple held-out replay model exceeded illustrative tolerance 2,187 times; mismatch identified, not full physics validation. |
| [DesignReady](https://github.com/Saldwais/DesignReady/blob/main/validation/openflexure-block-stage.md) | Open hardware public documentary audit correctly refused current-release readiness using earlier-revision experimental evidence; 2/7 defined requirements covered. Not a hardware quality judgment. |
| [MaterialsDataDoctor](https://github.com/Saldwais/MaterialsDataDoctor/blob/main/validation/zenodo-nbn-wafer-thickness.md) | 21 published wafer thickness records accepted; 42 warnings about single observations and missing independently established absolute uncertainty. |
| [AgentToolBench](https://github.com/Saldwais/AgentToolBench/blob/main/validation/local-model-benchmark.md) | 26 genuine local Qwen model decisions on inert policy fixtures; 11/26 correct (42.31%), 8 false allows, 4 missed approval classifications and 3 false denials. Illustrates the risk of model-only decisions in this small benchmark. No tools were executed. |

## Research

- Ph.D. in Mechanical Engineering, University of Illinois Chicago (2025).
- Research: thin films, coatings, materials characterization, experimental methods, and computer vision.
- [Google Scholar and publications](https://scholar.google.com/citations?hl=en&user=YcPbWpq3By8C)

## Engineering principles

Reproducible experiments, transparent limitations, measurable results, and useful tools that others can run and improve. I welcome technical feedback, bug reports, and collaboration through the project repositories.

