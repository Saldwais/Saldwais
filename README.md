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

## Research

- Ph.D. in Mechanical Engineering, University of Illinois Chicago (2025).
- Research: thin films, coatings, materials characterization, experimental methods, and computer vision.
- [Google Scholar and publications](https://scholar.google.com/citations?hl=en&user=YcPbWpq3By8C)

## Engineering principles

Reproducible experiments, transparent limitations, measurable results, and useful tools that others can run and improve. I welcome technical feedback, bug reports, and collaboration through the project repositories.

