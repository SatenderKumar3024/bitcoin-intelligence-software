"""python -m bis_walkthrough [--scenario NAME] [--list]"""

import argparse

from .scenarios import SCENARIOS
from .session import SYSTEM, run_session


def render(scenario):
    out = ["BIS WALKTHROUGH - SYNTHETIC DATA - NOT A MARKET FORECAST",
           f"Scenario: {scenario} ({SCENARIOS[scenario]})"]
    for _, step, lines in run_session(scenario):
        layer = SYSTEM["layers"][step["layer"] - 1]
        out += ["", f"[{step['id']:02}] {step['command']}  ->  Layer {layer['id']:02}, {layer['name']}"]
        out += [f"     {line}" for line in lines]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(prog="bis_walkthrough", description="Watch one BIS session move through ten layers.")
    parser.add_argument("--scenario", choices=SCENARIOS, default="default")
    parser.add_argument("--list", action="store_true", help="list the scenarios")
    args = parser.parse_args()
    if args.list:
        print("\n".join(f"{name:20} {about}" for name, about in SCENARIOS.items()))
    else:
        print(render(args.scenario))


if __name__ == "__main__":
    main()
