"""Layer 09: gates G01 to G08. Any failure turns the proposal into STAND ASIDE.

G06 without a validated model (BIS-05 section 44, BIS-07 section 22):
  qualitative  the V1.0 default: a conditional call is allowed, marked "not validated"
  strict       only if the owner requires a validated probability: the gate fails
"""

import math

from . import load_config, models
from .organization import RULES


POLICIES = ("qualitative", "strict")


def run_gates(snapshot, features, reports, ceo, draft_report, policy="qualitative"):
    if policy not in POLICIES:
        raise ValueError(f"unknown policy: {policy}")
    accepted = snapshot.accepted
    results = []

    def gate(ok, passed, failed, limited=False):
        info = load_config("system")["gates"][len(results)]
        results.append({"id": info["id"], "code": info["code"], "name": info["name"], "passed": bool(ok),
                        "status": "FAIL" if not ok else "LIMITED" if limited else "PASS", "reason": passed if ok else failed})

    bad = snapshot.failed("V01", "V02", "V03", "V04", "V05", "V13", "V14")
    gate(not bad, "sources, instruments and units are correct",
         "; ".join(f"{m}: {why}" for _, m, why in bad))

    stale = snapshot.failed("V06", "V07", "V08")
    old = [m for m, o in accepted.items() if o.last_close]
    gate(not stale, "current" + (f"; labelled last close: {', '.join(old)}" if old else ""),
         "; ".join(f"{m}: {why}" for _, m, why in stale))

    # Recompute one feature by a second route instead of trusting the first.
    ok = all(math.isfinite(x) for x in features.values())
    if "book_imbalance" in features:
        share = accepted["bid_depth"].value / (accepted["bid_depth"].value + accepted["ask_depth"].value)
        ok = ok and math.isclose(features["book_imbalance"], 2 * share - 1, abs_tol=1e-12)
    if "basis_pct" in features:
        ok = ok and math.isclose(
            features["basis_pct"], models.basis_percent(accepted["perp_price"].value, accepted["spot_price"].value))
    gate(ok, "features recomputed and finite", "a feature does not match its recomputation")

    clean = all(set(r["evidence"]) <= set(RULES[r["id"]][0]) for r in reports)
    gate(clean and len(reports) == 9,
         f"nine isolated reports; {len(snapshot.duplicates)} duplicate feed(s) counted once",
         "an analyst used evidence outside its own inputs")

    # Analyst disagreements are disclosed in the report. Unreconciled data is not usable.
    gate(not snapshot.conflicts, "no unresolved data conflict",
         "; ".join(f"{m}: {why}" for m, why in snapshot.conflicts))

    probs = ceo["directional_probability"]
    validated = ceo["model_calibrated"] and probs and math.isclose(sum(probs.values()), 1)
    if policy == "qualitative" and not validated:
        gate(True, "policy allows a conditional call; probability NOT VALIDATED", "", limited=True)
    else:
        gate(validated, "calibrated model supplied (test fixture)", "the owner requires a validated probability model, and none exists")

    s, d = ceo["setup"], ceo["direction"]
    gate(s and d * (s["target"] - s["entry"]) > 0 and d * (s["entry"] - s["invalidation"]) > 0,
         "entry, invalidation and target are in a valid order", "no directional setup to validate")

    gate(draft_report["proposal"] == ceo["proposal"] and draft_report["analyst_count"] == len(reports)
         and draft_report["missing"] == snapshot.missing,
         "draft report matches the evidence", "draft report contradicts the evidence")

    final = ceo["proposal"] if all(g["passed"] for g in results) else "STAND ASIDE"
    return results, final
