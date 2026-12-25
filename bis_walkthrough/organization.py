"""Layers 05 to 08: features, nine analysts, three managers, CEO synthesis.

The analyst rules are one-line placeholders for the AI research roles. They
show how information moves. They are not trading signals.
"""

from copy import deepcopy

from . import load_config, models


def compute_features(snapshot, bars):
    """Compute once. A feature with a missing input is left out, never guessed."""
    v = {m: o.value for m, o in snapshot.accepted.items()}
    closes = [b["close"] for b in bars]
    returns = models.log_returns(closes)
    f = {
        "return_z": models.z_score(sum(returns[-12:]), [sum(returns[i:i + 12]) for i in range(len(returns) - 12)]),
        "trend_pct": models.percent_change(closes[-1], sum(closes[-48:]) / 48),
        "vwap_gap_pct": models.percent_change(closes[-1], models.vwap(bars[-24:])),
        "ewma_vol": models.ewma_volatility(returns),
        "atr": models.average_true_range(bars),
        "last_close": closes[-1],
    }
    if {"spot_price", "perp_price"} <= v.keys():
        f["basis_pct"] = models.basis_percent(v["perp_price"], v["spot_price"])
    if {"open_interest", "open_interest_24h_ago"} <= v.keys():
        f["oi_change_pct"] = models.percent_change(v["open_interest"], v["open_interest_24h_ago"])
    if {"bid_depth", "ask_depth"} <= v.keys():
        f["book_imbalance"] = models.order_book_imbalance(v["bid_depth"], v["ask_depth"])
    for name in ("exchange_netflow", "stablecoin_change_7d", "dollar_index_change_5d", "event_risk"):
        if name in v:
            f[name] = v[name]
    return f


def _sign(value, threshold):
    return 1 if value > threshold else -1 if value < -threshold else 0


# analyst id -> (features it needs, placeholder rule returning -1, 0 or +1)
RULES = {
    1: (["dollar_index_change_5d"], lambda f: -_sign(f["dollar_index_change_5d"], 0.25)),
    2: (["stablecoin_change_7d"], lambda f: _sign(f["stablecoin_change_7d"], 0.25)),
    3: (["event_risk"], lambda f: _sign(f["event_risk"], 0.3)),
    4: (["exchange_netflow"], lambda f: -_sign(f["exchange_netflow"], 1000)),
    5: (["basis_pct", "oi_change_pct"], lambda f: _sign(f["basis_pct"], 0.02) if f["oi_change_pct"] > 0 else 0),
    6: (["book_imbalance"], lambda f: _sign(f["book_imbalance"], 0.2)),
    7: (["return_z"], lambda f: _sign(f["return_z"], 0.5)),
    8: (["trend_pct"], lambda f: _sign(f["trend_pct"], 0.2)),
    9: (["vwap_gap_pct"], lambda f: _sign(f["vwap_gap_pct"], 0.1)),
}

VIEW = {1: "bullish", 0: "neutral", -1: "bearish", None: "insufficient data"}


def run_analysts(features):
    """Each analyst gets a private copy of only its own inputs."""
    reports = []
    for dept in load_config("system")["departments"]:
        for analyst in dept["analysts"]:
            needs, rule = RULES[analyst["id"]]
            private = deepcopy({k: features[k] for k in needs if k in features})
            view = rule(private) if len(private) == len(needs) else None
            reports.append({
                "id": analyst["id"], "code": analyst["code"], "name": analyst["name"], "department": dept["id"],
                "view": view, "evidence": private,
            })
    return reports


def run_managers(reports):
    """A department takes a side only when two reports agree and none opposes."""
    results = []
    for dept in load_config("system")["departments"]:
        own = [r for r in reports if r["department"] == dept["id"]]
        views = [r["view"] for r in own if r["view"] is not None]
        contradiction = 1 in views and -1 in views
        view = 0
        if not contradiction:
            view = 1 if views.count(1) >= 2 else -1 if views.count(-1) >= 2 else 0
        results.append({
            "department": dept["id"], "manager": dept["manager"], "view": view,
            "contradiction": contradiction, "incomplete": len(views) < len(own),
        })
    return results


def run_ceo(reports, managers, features, model, coverage):
    """Two departments must agree and none may oppose. Otherwise stand aside."""
    views = [m["view"] for m in managers]
    direction = 0
    if views.count(1) >= 2 and -1 not in views:
        direction = 1
    elif views.count(-1) >= 2 and 1 not in views:
        direction = -1
    setup = None
    if direction:
        price, atr = features["last_close"], features["atr"]
        setup = {
            "entry": price,
            "invalidation": price - direction * 1.5 * atr,
            "target": price + direction * 3 * atr,
        }
    return {
        "proposal": {1: "BUY", -1: "SELL", 0: "STAND ASIDE"}[direction],
        "direction": direction,
        "directional_probability": model["probabilities"] if model else None,
        "model_calibrated": bool(model and model["calibrated"]),
        "evidence_coverage": coverage,
        "setup": setup,
        "contradictions": [m["department"] for m in managers if m["contradiction"]],
    }
