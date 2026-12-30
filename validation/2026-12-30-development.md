# Verification results — December 30, 2026

Recorded: 2026-12-30 15:57 CST (America/Chicago, local clock).
Base commit: `e09b112a0611878bc79a9477c8f2704670a380ea`. Tests cover the working changes on branch `grok/develop-and-evidence`, before the evidence commit.

## Change

Added `validation/run_portfolio_tests.py`, which runs tests in local checkouts of the public projects and records per-project results.

## Results

| Command (from repository root) | Tests | Result | Exit code |
|---|---:|---|---:|
| `python3 -m unittest discover -s validation -p 'test_*.py' -v` | 5 | 5 passed, 0 skipped, 0 failed | 0 |

Baseline: 0 tests. Final: 5 tests (5 added).

## Integration run

Ran `python3 validation/run_portfolio_tests.py /path/to/checkouts --output /tmp/portfolio-tests.json` against the 15 public projects with automated tests, using their uncommitted development changes on `grok/develop-and-evidence`. The command exited with 0. It recorded 984 passing tests across those projects. AgentToolBench used the modified sibling AgentBoss checkout in this integration run.

The counts below are a snapshot of that review branch work, not a claim that the changes have been merged. The historical counts elsewhere in the README describe earlier recorded runs.

| Project | Tests | Skipped | Result |
|---|---:|---:|---|
| AgentBoss | 202 | 0 | passed |
| AgentToolBench | 92 | 0 | passed |
| TaskCheck | 55 | 0 | passed |
| AbstentionEval | 67 | 0 | passed |
| TraceLens | 43 | 0 | passed |
| InferenceCostLens | 59 | 0 | passed |
| RoboDatasetDoctor | 71 | 0 | passed |
| MaterialsDataDoctor | 58 | 0 | passed |
| DesignReady | 58 | 0 | passed |
| SimRealAudit | 82 | 0 | passed |
| RackThermalBudget | 67 | 0 | passed |
| AIComputeBudget | 69 | 0 | passed |
| robopilot | 52 | 0 | passed |
| RoboRecognizer | 5 | 0 | passed |
| maker-arm-bottle-handoff | 4 | 0 | passed |

## Environment and limitations

- Linux; Python 3.13.5.
- The runner checks existing local directories only. Counts do not establish real-world performance.
- No paid API calls were made.
