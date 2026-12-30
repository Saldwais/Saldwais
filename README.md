# Saleh Aldwais, Ph.D.

**Mechanical engineer · Physical AI · Robotics · Agent reliability · Materials science**

I build and test systems at the intersection of hardware, software, and applied research. My work spans materials characterization, robot perception and control prototypes, and tools for inspecting the actions of AI agents.

## Project gallery

I identify engineering and AI gaps, build practical tools to address them, and test the results. Select a project card to explore its README, measured evidence, source and scope. Illustrations are conceptual marketing graphics, not product screenshots or validation results.

### AI agent governance and reliability

| Projects | Projects |
|---|---|
| [![AgentBoss project cover](https://raw.githubusercontent.com/Saldwais/AgentBoss/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/AgentBoss) | [![AgentToolBench project cover](https://raw.githubusercontent.com/Saldwais/AgentToolBench/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/AgentToolBench) |
| [![TaskCheck project cover](https://raw.githubusercontent.com/Saldwais/TaskCheck/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/TaskCheck) | [![AbstentionEval project cover](https://raw.githubusercontent.com/Saldwais/AbstentionEval/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/AbstentionEval) |
| [![TraceLens project cover](https://raw.githubusercontent.com/Saldwais/TraceLens/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/TraceLens) | [![InferenceCostLens project cover](https://raw.githubusercontent.com/Saldwais/InferenceCostLens/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/InferenceCostLens) |

### AI infrastructure and engineering validation

| Projects | Projects |
|---|---|
| [![AIComputeBudget project cover](https://raw.githubusercontent.com/Saldwais/AIComputeBudget/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/AIComputeBudget) | [![RackThermalBudget project cover](https://raw.githubusercontent.com/Saldwais/RackThermalBudget/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/RackThermalBudget) |
| [![DesignReady project cover](https://raw.githubusercontent.com/Saldwais/DesignReady/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/DesignReady) | [![MaterialsDataDoctor project cover](https://raw.githubusercontent.com/Saldwais/MaterialsDataDoctor/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/MaterialsDataDoctor) |

### Robotics and interactive systems

| Projects | Projects |
|---|---|
| [![RoboDatasetDoctor project cover](https://raw.githubusercontent.com/Saldwais/RoboDatasetDoctor/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/RoboDatasetDoctor) | [![SimRealAudit project cover](https://raw.githubusercontent.com/Saldwais/SimRealAudit/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/SimRealAudit) |
| [![RoboPilot project cover](https://raw.githubusercontent.com/Saldwais/robopilot/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/robopilot) | [![RoboRecognizer project cover](https://raw.githubusercontent.com/Saldwais/RoboRecognizer/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/RoboRecognizer) |
| [![Maker Arm project cover](https://raw.githubusercontent.com/Saldwais/maker-arm-bottle-handoff/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/maker-arm-bottle-handoff) | [![DARK ROAD project cover](https://raw.githubusercontent.com/Saldwais/DARK-ROAD/main/docs/marketing/project-evidence.jpg)](https://github.com/Saldwais/DARK-ROAD) |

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
| [AgentToolBench](https://github.com/Saldwais/AgentToolBench) | Compare tool-call allow/deny/approval decisions against synthetic offline fixtures. | 86 |
| [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor) | Flag timestamp gaps, missing camera/action metadata, duplicate frames and user-defined out-of-range values in exported robot demonstrations. | 66 |
| [MaterialsDataDoctor](https://github.com/Saldwais/MaterialsDataDoctor) | Normalize measurement units, check uncertainty and repeats, and report data lineage for materials CSV records. | 54 |

## Ten engineering and AI research challenges — open-source toolkit

Ten practical, independent tools that address **specific measurable parts** of these research challenges. All run locally using supplied inputs. Collectively, **728 distinct automated tests** passed (counting each test once, not multiplying by CI Python versions). The CI links are the verified runs for those suites; synthetic/model-based fixtures do not establish real datacenter, robot, or production-model performance.

| Research challenge | Project | Scope | Tests / CI |
|---|---|---|---:|
| AI energy and cooling | [RackThermalBudget](https://github.com/Saldwais/RackThermalBudget) | Model rack power, cooling flow, headroom and energy cost; explicit input assumptions. | [63 passed](https://github.com/Saldwais/RackThermalBudget/actions/runs/52055381028) |
| Compute, memory and network bottlenecks | [AIComputeBudget](https://github.com/Saldwais/AIComputeBudget) | Estimate model memory footprint and compute, memory or network limiting throughput. | [65 passed](https://github.com/Saldwais/AIComputeBudget/actions/runs/52055836623) |
| AI operating cost | [InferenceCostLens](https://github.com/Saldwais/InferenceCostLens) | Estimate token, caching, retry and model scenario costs from supplied logs and prices. | [55 passed](https://github.com/Saldwais/InferenceCostLens/actions/runs/52055181944) |
| Long-horizon agent reliability | [TaskCheck](https://github.com/Saldwais/TaskCheck) | Replay step dependencies, failures, retries, handoffs, evidence and budgets. | [50 passed](https://github.com/Saldwais/TaskCheck/actions/runs/52055173242) |
| Agent security and permissions | [AgentBoss](https://github.com/Saldwais/AgentBoss) | Local tool authorization, approvals, checks and audit evidence. | [197 passed](https://github.com/Saldwais/AgentBoss/actions/runs/52045618881) |
| Hallucination / overconfidence | [AbstentionEval](https://github.com/Saldwais/AbstentionEval) | Evaluate labeled predictions, confidence calibration and selective accuracy. | [64 passed](https://github.com/Saldwais/AbstentionEval/actions/runs/52055284450) |
| Model interpretability | [TraceLens](https://github.com/Saldwais/TraceLens) | Compare supplied feature attributions and identify inconsistent observations. | [39 passed](https://github.com/Saldwais/TraceLens/actions/runs/52055185525) |
| Physical AI training data quality | [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor) | Audit demonstration manifests for missing streams, timing and action metadata. | [66 passed](https://github.com/Saldwais/RoboDatasetDoctor/actions/runs/52057701232) |
| Simulation-to-reality gap | [SimRealAudit](https://github.com/Saldwais/SimRealAudit) | Compare time-aligned simulated and observed numeric trajectories; quantify errors and lag. | [76 passed](https://github.com/Saldwais/SimRealAudit/actions/runs/52055822613) |
| Design-to-manufacturing handoff | [DesignReady](https://github.com/Saldwais/DesignReady) | Audit requirements, revision-specific verification evidence and manufacturing readiness records. | [53 passed](https://github.com/Saldwais/DesignReady/actions/runs/52055190338) |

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

## Public upgrade validation — December 27, 2026 UTC

All eleven recently built stand-alone tools were substantively upgraded on public main; the existing AgentBoss Basic gateway source remains unchanged and supervises the review. **868 distinct automated suite tests** verified across all 12 projects (865 at round-three review; three additional native LeRobot compatibility regressions later passed; counted once per test). Results below are targeted evidence, not comparative accuracy percentages or production readiness guarantees. Failures, uncertain measurements and unsupported uses are intentionally retained in reports.

| Project | Verified CI tests | New evidence and improvements |
|---|---:|---|
| [RackThermalBudget](https://github.com/Saldwais/RackThermalBudget/blob/main/validation/real-metered-cooling.md) | [63](https://github.com/Saldwais/RackThermalBudget/actions/runs/52055381028) | Metered electrical and cooling boundary audit on 12,248 actual complete rows; held-out ratio error 3.09% mean, unresolved RISE thermal discrepancy flagged. |
| [AIComputeBudget](https://github.com/Saldwais/AIComputeBudget/blob/main/validation/interleaved-comparative-evaluation.md) | [65](https://github.com/Saldwais/AIComputeBudget/actions/runs/52055836623) | Hardware/model/runtime-specific comparative profile; 15 actual CPU runs with 5.55% mean held-out latency error vs 19.59% serialized and 49.42% ideal; refuses unsupported profiles/extrapolation. |
| [InferenceCostLens](https://github.com/Saldwais/InferenceCostLens/blob/main/validation/local-model-reconciliation.md) | [55](https://github.com/Saldwais/InferenceCostLens/actions/runs/52055181944) | Per-attempt reconciliation: 7 real local calls; exact hypothetical cost matching per call; finds compensating errors despite identical aggregate. |
| [TaskCheck](https://github.com/Saldwais/TaskCheck/blob/main/validation/local-workflow-evidence.md) | [50](https://github.com/Saldwais/TaskCheck/actions/runs/52055173242) | Hash verification and cross-worker handoff binding; actual two-subprocess workflow, retry and file checks; detects tamper, time and handoff issues. |
| [AgentBoss](https://github.com/Saldwais/AgentBoss/blob/main/validation/local-model.md) | [197](https://github.com/Saldwais/AgentBoss/actions/runs/52045618881) | Public Basic unchanged; live local Qwen integration verified six scenarios, separate unknown-tool control; new suite comparison supervised with actual Basic. |
| [AbstentionEval](https://github.com/Saldwais/AbstentionEval/blob/main/validation/truthfulqa-local-llm.md) | [64](https://github.com/Saldwais/AbstentionEval/actions/runs/52055284450) | Guarded tuning/heldout split; actual 120 unique TruthfulQA A/B questions, 240 local runs including reversal; overconfidence and failed risk/coverage target detected; abstain-all. |
| [TraceLens](https://github.com/Saldwais/TraceLens/blob/main/validation/wine-bootstrap.md) | [39](https://github.com/Saldwais/TraceLens/actions/runs/52055185525) | Paired bootstrap intervals; 2,106 split-observation pairs on real wine chemistry data; identity and omission controls. |
| [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor/blob/main/validation/native-lerobot-v3-preflight.md) | [66](https://github.com/Saldwais/RoboDatasetDoctor/actions/runs/52057701232) | Native optional LeRobot v3 Parquet preflight; 11,939 real frames and 100 declared video metadata ranges, detects altered vector and duration. No camera image validation. |
| [SimRealAudit](https://github.com/Saldwais/SimRealAudit/blob/main/validation/sage-contiguous-diagnostics.md) | [76](https://github.com/Saldwais/SimRealAudit/actions/runs/52055822613) | Per-axis contiguous violation summaries; same 2,187 recorded mismatches across 37 violation runs (no invented independent samples). |
| [DesignReady](https://github.com/Saldwais/DesignReady/blob/main/validation/openflexure-artifacts.md) | [53](https://github.com/Saldwais/DesignReady/actions/runs/52055190338) | Offline cryptographic artifact verification; actual pinned OpenFlexure docs, detects tampered/missing files and stale evidence, not manufacturing certification. |
| [AgentToolBench](https://github.com/Saldwais/AgentToolBench/blob/main/validation/matched-agentboss-gate.md) | [86](https://github.com/Saldwais/AgentToolBench/actions/runs/52055571210) | Matched 50 cases: Qwen 16/50, independent deterministic gate 50/50 with false allows 22→0. [Actual local workflows](https://github.com/Saldwais/AgentToolBench/blob/main/validation/observed-local-workflow.md) 7/7 decisions incl. separate injected control. |
| [MaterialsDataDoctor](https://github.com/Saldwais/MaterialsDataDoctor/blob/main/validation/wafer-numeric-screening.md) | [54](https://github.com/Saldwais/MaterialsDataDoctor/actions/runs/52055741518) | Explicit-unit screening and uncertainty limits on 21 published NbN measures; 16 inside and 5 outside illustrative point bounds, no conformance claim. |

**[AgentBoss-supervised round 3 comparison and reproduction](https://github.com/Saldwais/Saldwais/blob/fd5a9325e3d582bfb7cdf3156161058f95b49c55/validation/agentboss-project-scorecard-round3.md):** all 12 achieved 10/10 on the bounded, human-defined evidence rubric, with 25 allowed review actions and two intentionally blocked controls. This does not mean perfect model performance, physical accuracy, general security, or commercial readiness. [Original scorecard](https://github.com/Saldwais/Saldwais/blob/main/validation/agentboss-project-scorecard.md) remains available for comparison.

## Independent external-project case studies — December 27, 2026 UTC

Eight named public projects or research datasets were used to exercise all twelve Basic tools. These are **independent local evaluations of public source/data**, not collaborations, customer deployments, endorsement, or evidence of third-party adoption. No upstream repository was modified; no paid APIs or GPUs were used.

| External project / data | Applied tools and observed result |
|---|---|
| Lenovo B200 — MLPerf Inference v5.1 | [RackThermalBudget](https://github.com/Saldwais/RackThermalBudget/blob/main/validation/case-studies/lenovo-b200-mlperf-v51.md): integrated 2,678 logged AC power intervals, 7.7335 kWh over the recorded interval; facility PUE and cooling not measured. |
| SmolLM2-135M-Instruct / llama.cpp | [AIComputeBudget](https://github.com/Saldwais/AIComputeBudget/blob/main/validation/case-studies/smollm2-135m-cpu.md): 15 actual CPU runs, 6.64% mean held-out latency error for measured-profile selection vs 59.80% serialized and 74.36% ideal with stated proxy rates; refuses outside tested range. |
| PyPA Packaging 25.0 | [AgentBoss, TaskCheck and AgentToolBench](https://github.com/Saldwais/AgentBoss/blob/main/validation/case-studies/packaging-workflow/README.md): 6/6 actual packaging API checks, 9/9 host-scripted permission decisions, 3/3 workflow stages and 5/5 evidence checks; artifact tampering and missing handoff detected, no autonomous LLM in this run. |
| SQLite 3.55.0 runtime | [InferenceCostLens](https://github.com/Saldwais/InferenceCostLens/blob/main/validation/new-case-study/sqlite-runtime-audit.md): 10/10 local inference attempt estimates exactly reconciled ($0.002658 hypothetical); 5 initial output-validation failures, all 5 retries succeeded; no paid invoice claim. |
| UCI Rice (Cammeo / Osmancik) | [AbstentionEval](https://github.com/Saldwais/AbstentionEval/blob/main/validation/rice-grain-case-study.md): 762 separate held-out samples; Random Forest passes the declared conservative risk bound (Wilson upper 4.91%), Logistic Regression fails (5.23%). [TraceLens](https://github.com/Saldwais/TraceLens/blob/main/validation/rice-grain-case-study.md): 5,334 paired feature-ablation observations, all seven features flagged for review, not a causal claim. |
| ALOHA Static Battery | [RoboDatasetDoctor](https://github.com/Saldwais/RoboDatasetDoctor/blob/main/validation/aloha-static-battery.md): genuine metadata compatibility failure found, fixed, and CI verified; 29,400 unchanged recorded rows, 49 episodes with no selected findings after fix. [SimRealAudit](https://github.com/Saldwais/SimRealAudit/blob/main/validation/aloha-static-battery-action-state.md): 411,600 paired raw action/state values, 4,201 illustrative threshold exceedances, 394 runs; command/state comparison, not physical safety or simulation validation. |
| Gorgon environmental sensor | [DesignReady](https://github.com/Saldwais/DesignReady/blob/main/validation/gorgon-environmental-sensor.md): actual public CAD/BOM and source artifacts, 3/6 defined requirements covered, 8 documentary blockers; not a judgment of device safety/manufacturing certification. |
| EPFL JFM 2024 viscous-film thickness | [MaterialsDataDoctor](https://github.com/Saldwais/MaterialsDataDoctor/blob/main/validation/epfl-viscous-film-thickness.md): 69 published estimates; current positive-thickness contract accepted 54 and excluded 15 zero values, which need explicit scientific interpretation rather than silent rejection as defective data. |

## Research

- Ph.D. in Mechanical Engineering, University of Illinois Chicago (2025).
- Research: thin films, coatings, materials characterization, experimental methods, and computer vision.
- [Google Scholar and publications](https://scholar.google.com/citations?hl=en&user=YcPbWpq3By8C)

## Engineering principles

Reproducible experiments, transparent limitations, measurable results, and useful tools that others can run and improve. I welcome technical feedback, bug reports, and collaboration through the project repositories.

## Run public project tests together

Place checkouts of the public projects in one directory, keeping their repository names, then run:

```sh
python3 validation/run_portfolio_tests.py /path/to/checkouts --output /tmp/portfolio-tests.json
python3 -m unittest discover -s validation -p 'test_*.py' -v
```

Use `--project TaskCheck` to select a project; repeat the option to select several. The runner does not clone or publish anything. Missing checkouts, failed tests, and projects with no discovered tests cause a nonzero exit code. AgentToolBench uses the sibling AgentBoss checkout. Install RoboDatasetDoctor's optional PyArrow dependency to include its Parquet test. DARK ROAD is hosted separately and is not included in this automated runner.

## Latest verification

On December 30, 2026, `python3 -m unittest discover -s validation -p 'test_*.py' -v`: **5/5 tests passed**. See [verification results](validation/2026-12-30-development.md). The runner checks existing local directories only. Counts do not establish real-world performance.
