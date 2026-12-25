"""Layer 04: the nine data-quality checks.

Bad observations are rejected with a reason. Nothing is ever filled in.
"""

from dataclasses import dataclass, field
from datetime import datetime


@dataclass(frozen=True)
class Observation:
    metric: str
    instrument: str
    value: float
    unit: str
    source: str            # who delivered it
    origin: str            # who measured it; two sources can share one origin
    observed_at: datetime  # when it was true
    published_at: datetime # when it could first be known
    last_close: bool = False  # labelled as the last value of a closed market


@dataclass
class Snapshot:
    accepted: dict = field(default_factory=dict)    # metric -> Observation
    rejected: list = field(default_factory=list)    # (check, metric, reason)
    missing: list = field(default_factory=list)
    conflicts: list = field(default_factory=list)   # (metric, reason)
    duplicates: list = field(default_factory=list)  # (metric, origin)

    def failed(self, *checks):
        return [r for r in self.rejected if r[0] in checks]


def check_one(obs, rules, cutoff):
    """Return (check, reason) for the first failure, or None."""
    rule = rules.get(obs.metric)
    if rule is None:
        return "Metric identity", "unknown metric"
    if obs.instrument not in rule["instruments"]:
        return "Instrument identity", f"{obs.instrument} is not valid for this metric"
    if obs.unit != rule["unit"]:
        return "Units", f"expected {rule['unit']}, received {obs.unit}"
    low, high = rule["range"]
    if not low <= obs.value <= high:
        return "Metric identity", f"{obs.value:,.0f} is outside the plausible range; possibly another metric"
    if not obs.source or not obs.origin:
        return "Source provenance", "no traceable source"
    if obs.observed_at > cutoff or obs.published_at > cutoff:
        return "Point-in-time integrity", "not knowable at the session cutoff"
    limit = rule["max_age_hours"]
    if obs.last_close:
        limit = rule.get("last_close_max_age_hours", limit)
    age = (cutoff - obs.observed_at).total_seconds() / 3600
    if age > limit:
        return "Freshness", f"{age:.1f}h old, limit {limit}h"
    return None


def run_firewall(observations, rules, cutoff):
    snap = Snapshot()
    by_metric = {}
    for obs in observations:
        problem = check_one(obs, rules, cutoff)
        if problem:
            snap.rejected.append((problem[0], obs.metric, problem[1]))
            continue
        kept = by_metric.setdefault(obs.metric, [])
        if any(k.origin == obs.origin for k in kept):  # Independence
            snap.duplicates.append((obs.metric, obs.origin))
        else:
            kept.append(obs)

    for metric, kept in by_metric.items():  # Reconciliation
        values = [k.value for k in kept]
        scale = max(abs(v) for v in values) or 1
        gap = (max(values) - min(values)) / scale * 100
        if gap > rules[metric]["tolerance_pct"]:
            names = " vs ".join(k.source for k in kept)
            snap.conflicts.append((metric, f"{names} differ by {gap:.2f}%"))
        else:
            snap.accepted[metric] = max(kept, key=lambda k: k.observed_at)

    snap.missing = [m for m in rules if m not in snap.accepted]  # Completeness
    return snap
