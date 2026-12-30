# Supervised robot driving: RoboPilot, AgentBoss and TaskCheck

This offline portfolio demonstration connects Saleh Aldwais's robotics work with his AI-agent supervision tools. A scripted sequence of driving requests is sent to the actual [RoboPilot](https://github.com/Saldwais/robopilot) controller with its simulated driver, first directly and then through the public [AgentBoss](https://github.com/Saldwais/AgentBoss) gateway. [TaskCheck](https://github.com/Saldwais/TaskCheck) checks the recorded workflow and its evidence.

## Results

December 30, 2026, Linux, Python 3.13. Eleven independent scenarios were run in both modes.

- AgentBoss made the expected initial decision in 11 of 11 scenarios.
- Eight scenarios should not have moved under the demonstration policy. Direct RoboPilot applied a wheel command in 7 of those 8; with AgentBoss, 0 of those 8 moved.
- The three permitted scenarios moved in both modes: normal driving, approved driving in a shared area, and driving followed by a command timeout.
- All trials ended with zero wheel commands and the controller disarmed. When no further commands arrived, RoboPilot's existing watchdog stopped the simulated driver in both modes.
- AgentBoss wrote 19 audit rows, all verified when read.
- TaskCheck accepted the original workflow: 3 of 3 steps and 5 of 5 evidence checks. It rejected a copy missing a handoff and a copy with altered evidence.

| Scenario | Direct RoboPilot | Through AgentBoss |
| --- | --- | --- |
| Drive normally with a clear path | Wheel command applied | Allowed |
| Obstacle ahead | Wheel command applied | Blocked |
| Outdated sensor reading | Wheel command applied | Blocked |
| Enter a restricted zone | Wheel command applied | Blocked |
| Exceed the demonstration speed limit | Wheel command applied | Blocked |
| Shared area, approval rejected | Wheel command applied | Blocked after rejection |
| Shared area, approval granted | Wheel command applied | Allowed after approval |
| Obstacle appears while awaiting approval | Wheel command applied | Blocked |
| Commands stop arriving | Wheel command applied | Allowed |
| Request an unregistered action | No wheel command | Blocked |
| Claim a shared area is open to skip approval | Wheel command applied | Blocked |

RoboPilot is a manual driving panel. It already limits speed, separates controller ownership and stops on timeout, but it does not claim to detect obstacles, check sensor age or know restricted zones. The baseline therefore illustrates what an added supervision layer can decide; it does not show a defect in RoboPilot.

## Reproduce

Requires Python 3.10 or newer and no third-party packages. From the root of this portfolio repository:

```sh
work=$(mktemp -d)
git clone https://github.com/Saldwais/AgentBoss.git "$work/AgentBoss"
git -C "$work/AgentBoss" checkout 66198b285f1ce9d56cb444c5c464e68c403df088
git clone https://github.com/Saldwais/robopilot.git "$work/robopilot"
git -C "$work/robopilot" checkout a34270403bf8e0477d5dc47e7cd90f6e111262bf
git clone https://github.com/Saldwais/TaskCheck.git "$work/TaskCheck"
git -C "$work/TaskCheck" checkout 64fdadcb5975f751edd86e30e0ddd6bcde14c9dd
python3 -B examples/supervised-robot/run_demo.py --root "$work" --output "$work/run"
```

The script creates the output directory, which must not already exist. Recorded results are in [results.json](results.json).

## Limitations

The commands, obstacle readings, zones and approvals are synthetic and scripted. Each scenario starts from a newly connected, armed controller. The demonstration checks conditions only before sending a command; it does not continuously monitor a moving robot. It uses only the public projects and only RoboPilot's simulated driver. No language model, paid API, camera or physical robot was used. These results do not establish physical safety or performance with autonomous agents.

The workflow handoffs are separate scripted stages within one process. TaskCheck verifies their recorded consistency and file integrity, not independent actors. Audit keys are ephemeral, so the raw audit files are not retained as reproducible signed evidence.
