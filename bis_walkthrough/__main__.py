"""python -m bis_walkthrough [--scenario NAME] [--policy qualitative|strict] [--list]"""

import argparse

from .gates import POLICIES
from .scenarios import SCENARIOS
from .session import SYSTEM, run_session


def render(scenario, policy="qualitative"):
    out = ["BIS WALKTHROUGH - SYNTHETIC DATA - NOT A MARKET FORECAST",
           f"Scenario: {scenario} ({SCENARIOS[scenario]})", f"Policy: {policy}"]
    for _, step, lines in run_session(scenario, policy):
        layer = SYSTEM["layers"][step["layer"] - 1]
        out += ["", f"[{step['id']:02}] {step['command']}  ->  Layer {layer['id']:02}, {layer['name']}"]
        out += [f"     {line}" for line in lines]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(prog="bis_walkthrough", description="Watch one BIS session move through ten layers.")
    parser.add_argument("--scenario", choices=SCENARIOS, default="default")
    parser.add_argument("--policy", choices=POLICIES, default="qualitative", help="how G06 treats a missing probability model")
    parser.add_argument("--list", action="store_true", help="list the scenarios")
    args = parser.parse_args()
    if args.list:
        print("\n".join(f"{name:20} {about}" for name, about in SCENARIOS.items()))
    else:
        print(render(args.scenario, args.policy))


if __name__ == "__main__":
    main()
