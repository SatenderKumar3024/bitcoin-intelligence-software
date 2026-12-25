import math
import re
import subprocess
import sys
import unittest
from dataclasses import replace
from datetime import timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from bis_walkthrough import load_config, models, scenarios
from bis_walkthrough.formulas import FORMULAS, example
from bis_walkthrough.firewall import check_one, run_firewall
from bis_walkthrough.organization import run_analysts, run_managers
from bis_walkthrough.session import COMMANDS, OutOfOrder, Session, run_session

SYSTEM = load_config("system")
RULES = load_config("metrics")["metrics"]


def finish(scenario):
    for session, _, _ in run_session(scenario):
        pass
    return session


class Maths(unittest.TestCase):
    def test_order_book_example_from_specification(self):
        self.assertAlmostEqual(models.order_book_imbalance(650, 350), 0.300)

    def test_token_example_from_specification(self):
        self.assertEqual(62_468 * 9, 562_212)
        self.assertEqual(round((1 - 18_000 / 562_212) * 100, 1), 96.8)

    def test_known_answers(self):
        self.assertAlmostEqual(models.log_returns([100, 110])[0], math.log(1.1))
        self.assertAlmostEqual(models.z_score(9, [2, 4, 4, 4, 5, 5, 7, 9]), 2)
        self.assertAlmostEqual(models.robust_z_score(5, [1, 2, 3, 4, 5]), 1.349)
        self.assertAlmostEqual(models.microprice(99, 101, 3, 1), 100.5)
        self.assertAlmostEqual(models.basis_percent(101, 100), 1)
        self.assertAlmostEqual(models.ewma_volatility([0.02, 0.02, 0.02]), 0.02)
        bar = {"high": 12, "low": 9, "close": 9, "volume": 5}
        self.assertAlmostEqual(models.vwap([bar]), 10)
        self.assertAlmostEqual(models.average_true_range([bar] * 15), 3)

    def test_brier_bounds(self):
        third = {"bullish": 1 / 3, "bearish": 1 / 3, "neutral": 1 / 3}
        self.assertAlmostEqual(models.brier_score([third], ["bullish"]), 2 / 3)
        sure = {"bullish": 1, "bearish": 0, "neutral": 0}
        self.assertEqual(models.brier_score([sure], ["bullish"]), 0)
        self.assertEqual(models.brier_score([sure], ["bearish"]), 2)

    def test_first_barrier_wins(self):
        self.assertEqual(models.triple_barrier([100, 106, 90], 105, 95), "bullish")
        self.assertEqual(models.triple_barrier([100, 94, 110], 105, 95), "bearish")
        self.assertEqual(models.triple_barrier([100, 101], 105, 95), "neutral")

    def test_bad_input_is_an_error(self):
        for call in (lambda: models.order_book_imbalance(0, 0), lambda: models.log_returns([1, 0]),
                     lambda: models.z_score(1, [2, 2])):
            self.assertRaises(ValueError, call)


class Formulas(unittest.TestCase):
    def test_twenty_formulas_with_calculated_examples(self):
        self.assertEqual(len(FORMULAS), 20)
        self.assertEqual(len({f["name"] for f in FORMULAS}), 20)
        for f in FORMULAS:
            self.assertNotIn("{}", example(f))

    def test_new_formulas_against_known_answers(self):
        self.assertAlmostEqual(models.pearson([1, 2, 3], [2, 4, 6]), 1)
        self.assertAlmostEqual(models.pearson([1, 2, 3], [3, 2, 1]), -1)
        self.assertAlmostEqual(models.garch_variance(0.1, 0.1, 0.8, 1, 1), 1.0)
        self.assertAlmostEqual(models.annualized_volatility(0.01, 365), 0.01 * math.sqrt(365))
        self.assertEqual(models.cumulative_volume_delta([5, 1], [2, 4]), [3, 0])
        self.assertEqual(models.relative_volume(20, [10] * 20), 2)
        self.assertAlmostEqual(models.bayes_update(0.5, 0.6, 0.4), 0.6)
        self.assertEqual(models.logistic_probability(0, [], []), 0.5)
        self.assertRaises(ValueError, models.garch_variance, 0.1, 0.5, 0.5, 1, 1)

    def test_monte_carlo_agrees_with_the_exact_answer(self):
        spread = 0.005 * math.sqrt(24)
        exact = 1 - NormalDist().cdf((math.log(1.02) + spread**2 / 2) / spread)
        self.assertAlmostEqual(models.monte_carlo_end_above(100, 102, 0.005, 24), exact, delta=0.01)


class Instruments(unittest.TestCase):
    def test_eighty_unique_and_core_is_a_subset(self):
        data = load_config("instruments")
        master, macro = ([i["symbol"] for g in data[k] for i in g["items"]] for k in ("master_60", "macro_20"))
        core = [s for g in data["core_20"] for s in g["symbols"]]
        self.assertEqual((len(master), len(macro), len(core)), (60, 20, 20))
        self.assertEqual(len(set(master + macro)), 80)
        self.assertLessEqual(set(core), set(master))


class Firewall(unittest.TestCase):
    def setUp(self):
        manual, external = scenarios.observations()
        self.observations = manual + external
        self.spot = manual[0]

    def fails(self, check, **changes):
        problem = check_one(replace(self.spot, **changes), RULES, scenarios.CUTOFF)
        self.assertEqual(problem[0], check)

    def test_single_observation_checks(self):
        self.assertIsNone(check_one(self.spot, RULES, scenarios.CUTOFF))
        self.fails("Instrument identity", instrument="ETH/USD")
        self.fails("Metric identity", metric="made_up")
        self.fails("Units", unit="USDT")
        self.fails("Source provenance", source="")
        self.fails("Freshness", observed_at=scenarios.CUTOFF - timedelta(days=1))
        self.fails("Point-in-time integrity", published_at=scenarios.CUTOFF + timedelta(seconds=1))

    def test_closed_market_value_needs_its_label(self):
        dxy = next(o for o in self.observations if o.instrument == "DXY")
        self.assertIsNone(check_one(dxy, RULES, scenarios.CUTOFF))
        self.assertEqual(check_one(replace(dxy, last_close=False), RULES, scenarios.CUTOFF)[0], "Freshness")

    def test_shared_origin_counts_once(self):
        snap = run_firewall(self.observations, RULES, scenarios.CUTOFF)
        self.assertEqual(snap.duplicates, [("spot_price", "venue-1")])

    def test_missing_stays_missing(self):
        snap = run_firewall([self.spot], RULES, scenarios.CUTOFF)
        self.assertEqual(set(snap.accepted), {"spot_price"})
        self.assertEqual(len(snap.missing), len(RULES) - 1)


class Workflow(unittest.TestCase):
    def test_each_scenario_fails_the_expected_gates(self):
        expected = {"default": [6], "stale": [2, 6], "wrong-metric": [1, 6], "conflict": [5, 6], "calibrated-fixture": []}
        self.assertEqual(set(expected), set(scenarios.SCENARIOS))
        for name, gates in expected.items():
            with self.subTest(name):
                session = finish(name)
                self.assertEqual([g["id"] for g in session.gates if not g["passed"]], gates)
                self.assertEqual(session.decision, "STAND ASIDE" if gates else "BUY")

    def test_majority_cannot_overrule_a_gate(self):
        session = finish("default")
        self.assertEqual(sum(r["view"] == 1 for r in session.reports), 8)
        self.assertEqual(session.decision, "STAND ASIDE")
        self.assertIsNone(session.ceo["directional_probability"])

    def test_commands_must_run_in_order(self):
        session = Session()
        self.assertRaises(OutOfOrder, session.run, COMMANDS[6])
        session.run(COMMANDS[0])
        self.assertRaises(OutOfOrder, session.run, COMMANDS[0])

    def test_missing_input_means_no_opinion(self):
        self.assertTrue(all(r["view"] is None for r in run_analysts({})))

    def test_analysts_get_only_their_own_inputs(self):
        reports = finish("default").reports
        self.assertEqual(set(reports[0]["evidence"]), {"dollar_index_change_5d"})

    def test_manager_does_not_average_a_contradiction(self):
        reports = [{"id": i, "department": "A", "view": v} for i, v in enumerate([1, 1, -1])]
        manager = run_managers(reports)[0]
        self.assertTrue(manager["contradiction"])
        self.assertEqual(manager["view"], 0)


class Documentation(unittest.TestCase):
    def test_counts_match_specification(self):
        counts = {"layers": 10, "commands": 12, "departments": 3, "engines": 8, "gates": 8,
                  "quality_checks": 9, "integrations": 10, "report_pages": 5, "roadmap": 10, "readiness": 12, "storage": 11}
        for key, count in counts.items():
            self.assertEqual(len(SYSTEM[key]), count, key)
        self.assertEqual(sum(len(d["analysts"]) for d in SYSTEM["departments"]), 9)

    def test_docs_name_every_part(self):
        def text(name):
            return (ROOT / name).read_text(encoding="utf-8")
        checks = {
            "docs/01-architecture.md": [x["name"] for x in SYSTEM["layers"]],
            "docs/02-session-workflow.md": [f"`{x['command']}`" for x in SYSTEM["commands"]],
            "docs/03-data-and-connectors.md": [x["name"] for x in SYSTEM["integrations"]] + SYSTEM["quality_checks"],
            "docs/04-quantitative-engine.md": [x["name"] for x in SYSTEM["engines"]],
            "docs/05-analysts-managers-ceo.md": [a["name"] for d in SYSTEM["departments"] for a in d["analysts"]]
                                                + [d["manager"] for d in SYSTEM["departments"]],
            "docs/06-decision-gates-and-report.md": [x["name"] for x in SYSTEM["gates"] + SYSTEM["report_pages"]],
            "docs/07-storage-and-learning.md": SYSTEM["storage"],
            "ROADMAP.md": [x["name"] for x in SYSTEM["roadmap"]],
        }
        for name, parts in checks.items():
            for part in parts:
                self.assertIn(part, text(name), name)

    def test_local_links_exist(self):
        pages = [ROOT / "README.md", ROOT / "ROADMAP.md", *(ROOT / "docs").rglob("*.md")]
        for page in pages:
            for link in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", page.read_text(encoding="utf-8")):
                if "://" not in link:
                    self.assertTrue((page.parent / link).exists(), f"{page.name}: {link}")

    def test_visuals_are_up_to_date(self):
        generated = [p for p in (ROOT / "docs/source").glob("*.md") if p.name != "original-specification.md"]
        files = [*(ROOT / "docs").rglob("*.svg"), ROOT / "docs/index.html", *generated]
        self.assertEqual(len(files), 16 + 5 + 1 + 11)
        before = {f: f.read_bytes() for f in files}
        subprocess.run([sys.executable, str(ROOT / "tools/build_visuals.py")], check=True, capture_output=True)
        for f in files:
            self.assertEqual(before[f], f.read_bytes(), f"{f.name} was out of date; it has been rebuilt")


if __name__ == "__main__":
    unittest.main()
