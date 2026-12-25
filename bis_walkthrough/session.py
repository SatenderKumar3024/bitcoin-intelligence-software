"""The twelve commands, run in order. Skipping ahead raises an error."""

from . import load_config, scenarios
from .firewall import run_firewall
from .gates import run_gates
from .organization import VIEW, compute_features, run_analysts, run_ceo, run_managers

SYSTEM = load_config("system")
COMMANDS = [c["command"] for c in SYSTEM["commands"]]


class OutOfOrder(RuntimeError):
    pass


class Session:
    def __init__(self, scenario="default", policy="qualitative"):
        self.policy = policy
        self.manual_source, self.external_source = scenarios.observations(scenario)
        self.scenario = scenario
        self.position = 0
        self.manual, self.external = [], []

    def run(self, command):
        """Run one command and return the lines it would show the user."""
        repeat = command == "INGEST PART N" and self.position == 2
        if command not in COMMANDS:
            raise ValueError(f"unknown command: {command}")
        if not repeat and (self.position >= len(COMMANDS) or COMMANDS[self.position] != command):
            expected = COMMANDS[self.position] if self.position < len(COMMANDS) else "a new session"
            raise OutOfOrder(f"{command!r} is not allowed now; expected {expected!r}")
        handler = getattr(self, f"_step_{COMMANDS.index(command) + 1}")
        lines = handler()
        if not repeat:
            self.position += 1
        return lines

    def _step_1(self):
        self.session_id = f"BIS-{scenarios.CUTOFF:%Y%m%d}-R01"
        return [f"Session {self.session_id}, {SYSTEM['instrument']}, internal time UTC",
                "Every feed is synthetic and offline"]

    def _step_2(self):
        if self.manual_source:
            self.manual.append(self.manual_source.pop(0))
        return [f"{len(self.manual)} manual observation(s) stored. Waiting for more, or for the lock"]

    def _step_3(self):
        self.manual = tuple(self.manual)
        return [f"Manual dataset locked with {len(self.manual)} observation(s)"]

    def _step_4(self):
        self.external = tuple(self.external_source)
        return [f"{len(self.external)} external observations retrieved for comparison"]

    def _step_5(self):
        config = load_config("metrics")
        rules = config["metrics"]
        self.snapshot = s = run_firewall([*self.manual, *self.external], rules, scenarios.CUTOFF, config["quarantined_sources"])
        self.coverage = len(s.accepted) / len(rules)
        lines = [f"{len(s.accepted)} of {len(rules)} metrics accepted"]
        lines += [f"Duplicate origin counted once: {m} from {o}" for m, o in s.duplicates]
        lines += [f"REJECTED {m} ({check}): {why}" for check, m, why in s.rejected]
        lines += [f"CONFLICT {m}: {why}" for m, why in s.conflicts]
        lines += [f"Missing, left missing: {', '.join(s.missing)}"] if s.missing else []
        return lines

    def _step_6(self):
        self.features = f = compute_features(self.snapshot, scenarios.bars())
        shown = ("book_imbalance", "basis_pct", "oi_change_pct", "return_z", "trend_pct")
        return [f"{len(f)} features computed once"] + [f"{k} = {f[k]:.3f}" if k in f else f"{k} = unavailable" for k in shown]

    def _step_7(self):
        self.reports = run_analysts(self.features)
        return [f"{r['code']} {r['name']}: {VIEW[r['view']]}" for r in self.reports]

    def _step_8(self):
        self.managers = run_managers(self.reports)
        return [f"M{m['department']} {m['manager']}: {VIEW[m['view']]}"
                + (" (contradiction)" if m["contradiction"] else "")
                + (" (incomplete)" if m["incomplete"] else "") for m in self.managers]

    def _step_9(self):
        model = scenarios.probability_model(self.scenario)
        self.ceo = c = run_ceo(self.reports, self.managers, self.features, model, self.coverage)
        lines = [f"Proposal: {c['proposal']}", f"Evidence coverage: {self.coverage:.0%}"]
        if c["directional_probability"]:
            lines.append(f"Probability: {c['directional_probability']}. {model['note']}")
        else:
            lines.append("Probability: unavailable, because no calibrated model exists")
        return lines

    def _step_10(self):
        # Gate 8 checks a draft, because the report itself is produced in Layer 10.
        self.draft = {"proposal": self.ceo["proposal"], "analyst_count": len(self.reports),
                      "missing": list(self.snapshot.missing)}
        self.gates, self.decision = run_gates(self.snapshot, self.features, self.reports, self.ceo, self.draft, self.policy)
        return [f"{g['code']} {g['name']}: {g['status']} - {g['reason']}" for g in self.gates] \
            + [f"FINAL DECISION: {self.decision}" + (" (conditional, probability not validated)"
               if self.decision != "STAND ASIDE" and not self.ceo["directional_probability"] else "")]

    def _step_11(self):
        return [f"Page {p['id']}: {p['name']}" for p in SYSTEM["report_pages"]] + ["Outline only. See docs/sample-report for a finished example"]

    def _step_12(self):
        self.record = {"session_id": self.session_id, "decision": self.decision,
                       "probability": self.ceo["directional_probability"], "outcome": None}
        return ["Record ready to archive. Its outcome stays empty until the forecast expires"]


def run_session(scenario="default", policy="qualitative"):
    """Run all twelve commands. Yields (command details, output lines)."""
    session = Session(scenario, policy)
    for details in SYSTEM["commands"]:
        lines = session.run(details["command"])
        while details["id"] == 2 and session.manual_source:
            lines = session.run(details["command"])
        yield session, details, lines
