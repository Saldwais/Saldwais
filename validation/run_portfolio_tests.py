#!/usr/bin/env python3
"""Run offline tests for existing local checkouts of Saleh Aldwais's public projects.

This script does not clone, modify, install, or publish repositories.
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

PROJECTS = (
    "AgentBoss", "AgentToolBench", "TaskCheck", "AbstentionEval", "TraceLens",
    "InferenceCostLens", "RoboDatasetDoctor", "MaterialsDataDoctor",
    "DesignReady", "SimRealAudit", "RackThermalBudget", "AIComputeBudget",
    "robopilot", "RoboRecognizer", "maker-arm-bottle-handoff",
)


def commands(directory):
    test_dir = directory / "tests"
    command = [sys.executable, "-m", "unittest", "discover"]
    if test_dir.is_dir():
        command += ["-s", "tests"]
    result = [command + ["-v"]]
    if directory.name == "robopilot":
        game_tests = [name for name in ("test_gamepad.cjs", "test_gamepad_ui.cjs")
                      if (directory / name).is_file()]
        if game_tests:
            result.append(["node", "--test", *game_tests])
    return result


def parse(output, returncode):
    python = re.search(r"Ran (\d+) tests? in", output)
    if python:
        count = int(python.group(1))
        skipped = re.search(r"skipped=(\d+)", output)
        skip = int(skipped.group(1)) if skipped else 0
        failures = sum(int(n) for n in re.findall(r"(?:failures|errors)=(\d+)", output))
        return count, skip, failures
    node = re.search(r"^[#ℹ] tests (\d+)$", output, re.M)
    if node:
        def value(name):
            m = re.search(r"^[#ℹ] " + name + r" (\d+)$", output, re.M)
            return int(m.group(1)) if m else 0
        return int(node.group(1)), value("skipped"), value("fail") + value("cancelled")
    return 0, 0, 0


def run_project(root, name, timeout):
    directory = root / name
    if not directory.is_dir():
        return {"project": name, "status": "missing", "runs": []}
    env = os.environ.copy()
    for key in list(env):
        if any(word in key.upper() for word in ("API_KEY", "TOKEN", "SECRET", "PASSWORD")):
            del env[key]
    if name == "AgentToolBench" and (root / "AgentBoss").is_dir():
        env["PYTHONPATH"] = str(root / "AgentBoss")
    runs = []
    for command in commands(directory):
        try:
            p = subprocess.run(command, cwd=directory, env=env, text=True,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                               timeout=timeout)
            count, skipped, failed = parse(p.stdout, p.returncode)
            status = "passed" if p.returncode == 0 and count > 0 else "failed"
            runs.append({"command": command[1:] if command[0] == sys.executable else command,
                         "exit_code": p.returncode, "tests": count,
                         "passed": max(0, count - skipped - failed),
                         "skipped": skipped, "failures_and_errors": failed,
                         "status": status,
                         "output_tail": p.stdout.splitlines()[-12:] if status == "failed" else []})
        except (OSError, subprocess.TimeoutExpired) as exc:
            runs.append({"command": command[1:], "status": "failed",
                         "error": type(exc).__name__, "tests": 0, "passed": 0,
                         "skipped": 0, "failures_and_errors": 0})
    status = "passed" if all(r["status"] == "passed" for r in runs) else "failed"
    head = subprocess.run(["git", "-C", str(directory), "rev-parse", "HEAD"],
                          capture_output=True, text=True)
    dirty = subprocess.run(["git", "-C", str(directory), "status", "--porcelain"],
                           capture_output=True, text=True)
    return {"project": name, "status": status,
            "commit": head.stdout.strip() if head.returncode == 0 else None,
            "uncommitted_changes": bool(dirty.stdout.strip()) if dirty.returncode == 0 else None,
            "runs": runs}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory containing public project checkouts")
    parser.add_argument("--project", action="append", choices=PROJECTS,
                        help="run only this project; repeat to select several")
    parser.add_argument("--output", type=Path, help="save JSON report to a new file")
    parser.add_argument("--timeout", type=int, default=180, help="seconds allowed per test command")
    args = parser.parse_args(argv)
    root = args.directory.resolve()
    if not root.is_dir():
        parser.error("directory does not exist")
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    if args.output and (args.output.exists() or args.output.is_symlink()):
        parser.error("output already exists")
    names = list(dict.fromkeys(args.project or PROJECTS))
    results = [run_project(root, name, args.timeout) for name in names]
    report = {"schema_version": 1, "projects": results}
    for result in results:
        tests = sum(r["tests"] for r in result["runs"])
        skipped = sum(r["skipped"] for r in result["runs"])
        print(f"{result['project']}: {result['status']}; {tests} tests; {skipped} skipped")
    if args.output:
        with args.output.open("x", encoding="utf-8") as stream:
            json.dump(report, stream, indent=2)
            stream.write(chr(10))
    return 0 if all(r["status"] == "passed" for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
