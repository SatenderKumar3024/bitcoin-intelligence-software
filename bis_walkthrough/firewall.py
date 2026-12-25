"""Layer 04: the BIS-03 validation gates V01 to V15.

V09 (historical coverage) and V15 (reproducible steps) are not implemented here.

Bad observations are rejected with a reason. Nothing is ever filled in.
"""

import math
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
    candle_complete: bool = True
    last_close: bool = False  # labelled as the last value of a closed market


@dataclass
class Snapshot:
    accepted: dict = field(default_factory=dict)    # metric -> Observation
    rejected: list = field(default_factory=list)    # (check, metric, reason)
    missing: list = field(default_factory=list)
    conflicts: list = field(default_factory=list)   # (metric, reason)
    duplicates: list = field(default_factory=list)  # (metric, origin)

    def failed(self, *codes):
        return [r for r in self.rejected if r[0] in codes]


def check_one(obs, rules, cutoff, quarantined=()):
    """Return (gate code, reason) for the first failure, or None."""
    rule = rules.get(obs.metric)
    if rule is None:
        return "V02", "unknown metric"
    if obs.instrument not in rule["instruments"]:
        return "V02", f"{obs.instrument} is not valid for this metric"
    if isinstance(obs.value, bool) or not isinstance(obs.value, (int, float)) or not math.isfinite(obs.value):
        return "V03", "the value is not a finite number"
    if obs.unit != rule["unit"]:
        return "V05", f"expected {rule['unit']}, received {obs.unit}"
    low, high = rule["range"]
    if not low <= obs.value <= high:
        return "V04", f"{obs.value:,.0f} is outside the plausible range; possibly another metric"
    if not obs.source or not obs.origin:
        return "V01", "no traceable source"
    if obs.observed_at > cutoff or obs.published_at > cutoff:
        return "V07", "not knowable at the session cutoff"
    if obs.published_at < obs.observed_at:
        return "V06", "published before it was observed"
    if not obs.candle_complete:
        return "V13", "the candle has not closed"
    if obs.source in quarantined:
        return "V14", "the source is on the quarantine list"
    limit = rule["max_age_hours"]
    if obs.last_close:
        limit = rule.get("last_close_max_age_hours", limit)
    age = (cutoff - obs.observed_at).total_seconds() / 3600
    if age > limit:
        return "V08", f"{_span(age)} old, limit {_span(limit)}"
    return None


def _span(hours):
    seconds = round(hours * 3600)
    return f"{seconds} seconds" if seconds < 120 else f"{seconds / 60:.0f} minutes" if seconds < 7200 else f"{hours:.0f} hours"


def run_firewall(observations, rules, cutoff, quarantined=()):
    snap = Snapshot()
    by_metric = {}
    for obs in observations:
        problem = check_one(obs, rules, cutoff, quarantined)
        if problem:
            snap.rejected.append((problem[0], obs.metric, problem[1]))
            continue
        kept = by_metric.setdefault(obs.metric, [])
        if any(k.origin == obs.origin for k in kept):  # V11
            snap.duplicates.append((obs.metric, obs.origin))
        else:
            kept.append(obs)

    for metric, kept in by_metric.items():  # V12
        values = [k.value for k in kept]
        scale = max(abs(v) for v in values) or 1
        gap = (max(values) - min(values)) / scale * 100
        if gap > rules[metric]["tolerance_pct"]:
            names = " vs ".join(k.source for k in kept)
            snap.conflicts.append((metric, f"{names} differ by {gap:.2f}%"))
        else:
            snap.accepted[metric] = max(kept, key=lambda k: k.observed_at)

    snap.missing = [m for m in rules if m not in snap.accepted]  # V10
    return snap
