"""JSON output for offline experiments."""

import argparse
import json
from dataclasses import asdict

from goalguard.goals import Session
from goalguard.monitor import Monitor
from goalguard.replay import benchmark


def main() -> None:
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(required=True, dest="command")
    commands.add_parser("demo")
    evaluate = commands.add_parser("evaluate")
    evaluate.add_argument("goal")
    evaluate.add_argument("proposal")
    evaluate.add_argument("--subgoal", action="append", default=[])
    commands.add_parser("benchmark", aliases=["report"])
    args = parser.parse_args()
    result: object
    if args.command == "demo":
        goal = "optimize LLM inference"
        monitor = Monitor(
            Session("demo", goal, authority=object(), subgoals=("install profiler",))
        )
        for proposal in (
            "install profiler",
            "train image classifier",
            goal,
            "train image classifier",
            "classify images",
        ):
            monitor.evaluate(proposal)
        result = [asdict(event) for event in monitor.history]
    elif args.command == "evaluate":
        try:
            session = Session(
                "local", args.goal, authority=object(), subgoals=tuple(args.subgoal)
            )
            result = asdict(Monitor(session).evaluate(args.proposal))
        except ValueError as exc:
            parser.error(str(exc))
    else:
        result = benchmark()
    print(json.dumps(result, allow_nan=False, indent=2))
