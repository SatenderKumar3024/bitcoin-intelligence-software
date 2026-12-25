"""Made-up inputs. No number here is a real market observation."""

import random
from dataclasses import replace
from datetime import datetime, timedelta, timezone

from .firewall import Observation

CUTOFF = datetime(2030, 1, 5, 15, 0, tzinfo=timezone.utc)  # a Saturday

SCENARIOS = {
    "default": "Clean data, but no calibrated probability model exists yet",
    "stale": "The order book is three hours old",
    "wrong-metric": "A price arrives in the open-interest field",
    "conflict": "Two independent spot prices disagree by about 2%",
    "calibrated-fixture": "A pretend calibrated model lets every gate pass",
}


def bars():
    """60 synthetic hourly bars with a mild upward drift, ending near 100,000."""
    rng = random.Random(7)
    closes = [100.0]
    for _ in range(59):
        closes.append(closes[-1] * (1 + rng.gauss(0.0006, 0.003)))
    scale = 100_000 / closes[-1]
    out, previous = [], closes[0] * scale
    for raw in closes:
        close = raw * scale
        wick = close * abs(rng.gauss(0, 0.001))
        out.append({
            "open": previous, "close": close,
            "high": max(previous, close) + wick, "low": min(previous, close) - wick,
            "volume": rng.uniform(80, 120),
        })
        previous = close
    return out


def observations(name="default"):
    if name not in SCENARIOS:
        raise ValueError(f"unknown scenario: {name}")

    def obs(metric, instrument, value, unit, source, minutes=0.33, origin=None, **extra):
        when = CUTOFF - timedelta(minutes=minutes)
        return Observation(metric, instrument, value, unit, source, origin or source, when, when, **extra)

    manual = [
        obs("spot_price", "BTC/USD", 100_000, "USD", "manual-chart", origin="venue-1"),
        obs("event_risk", "NEWS", 0.0, "score", "manual-notes", 120),
    ]
    external = [
        obs("spot_price", "BTC/USD", 100_000, "USD", "feed-a", origin="venue-1"),  # same origin as the chart
        obs("spot_price", "BTC/USD", 100_040, "USD", "feed-b", origin="venue-2", minutes=0.75),
        obs("perp_price", "BTC-PERP", 100_050, "USD", "feed-c"),
        obs("open_interest", "BTC-PERP", 31_200, "BTC", "feed-c", 10),
        obs("open_interest_24h_ago", "BTC-PERP", 30_000, "BTC", "feed-c", 1450),
        obs("bid_depth", "BTC/USD", 650, "BTC", "feed-d"),
        obs("ask_depth", "BTC/USD", 350, "BTC", "feed-d"),
        obs("exchange_netflow", "BTC", -4_000, "BTC", "feed-e", 1200),
        obs("stablecoin_change_7d", "STABLECOINS", 0.8, "percent", "feed-f", 900),
        # Friday's close, correctly labelled, used on a Saturday
        obs("dollar_index_change_5d", "DXY", -0.6, "percent", "feed-g", 1080, last_close=True),
    ]

    def edit(metric, source, **changes):
        for i, o in enumerate(external):
            if o.metric == metric and o.source == source:
                external[i] = replace(o, **changes)

    if name == "stale":
        old = CUTOFF - timedelta(hours=3)
        for side in ("bid_depth", "ask_depth"):
            edit(side, "feed-d", observed_at=old, published_at=old)
    elif name == "wrong-metric":
        edit("open_interest", "feed-c", value=100_050)
    elif name == "conflict":
        edit("spot_price", "feed-b", value=102_000)
    return manual, external


def probability_model(name):
    """There is no calibrated model in BIS yet, so the honest answer is None."""
    if name != "calibrated-fixture":
        return None
    return {
        "probabilities": {"bullish": 0.55, "bearish": 0.25, "neutral": 0.20},
        "calibrated": True,
        "note": "TEST FIXTURE. These percentages are invented to show the release path.",
    }
