"""Layer 05: the formulas from the BIS mathematical framework.

These are correct building blocks, not trained models. GARCH and logistic
regression still need parameters fitted to real history.
"""

import math
import random
from statistics import mean, median, stdev


def log_returns(prices):
    if len(prices) < 2 or min(prices) <= 0:
        raise ValueError("need at least two positive prices")
    return [math.log(b / a) for a, b in zip(prices, prices[1:])]


def z_score(value, history):
    spread = stdev(history)  # F10: sample standard deviation
    if spread == 0:
        raise ValueError("history has no variation")
    return (value - mean(history)) / spread


def robust_z_score(value, history):
    """Median-based Z-score. 0.67448975 scales MAD to a normal standard deviation."""
    centre = median(history)
    mad = median(abs(x - centre) for x in history)
    if mad == 0:
        raise ValueError("history has no variation")
    return 0.67448975 * (value - centre) / mad


def ewma_volatility(returns, decay=0.94):
    """Per-bar volatility. Seeded with the first squared return."""
    variance = returns[0] ** 2
    for r in returns[1:]:
        variance = decay * variance + (1 - decay) * r**2
    return math.sqrt(variance)


def average_true_range(bars, period=14):
    """Wilder ATR (F18), started with a simple average. Bars need high, low, close."""
    if len(bars) < period + 1:
        raise ValueError("not enough bars")
    ranges = [
        max(b["high"] - b["low"], abs(b["high"] - a["close"]), abs(b["low"] - a["close"]))
        for a, b in zip(bars, bars[1:])
    ]
    atr = mean(ranges[:period])
    for tr in ranges[period:]:
        atr = ((period - 1) * atr + tr) / period
    return atr


def vwap(bars):
    volume = sum(b["volume"] for b in bars)
    if volume <= 0:
        raise ValueError("no volume")
    return sum((b["high"] + b["low"] + b["close"]) / 3 * b["volume"] for b in bars) / volume


def order_book_imbalance(bid_qty, ask_qty):
    """+1 is all bids, -1 is all asks."""
    if bid_qty < 0 or ask_qty < 0 or bid_qty + ask_qty == 0:
        raise ValueError("invalid book quantities")
    return (bid_qty - ask_qty) / (bid_qty + ask_qty)


def microprice(bid, ask, bid_qty, ask_qty):
    """Leans toward the ask when bids are larger, and the reverse."""
    if bid_qty + ask_qty <= 0:
        raise ValueError("invalid book quantities")
    return (ask * bid_qty + bid * ask_qty) / (bid_qty + ask_qty)


def percent_change(now, before):
    if before == 0:
        raise ValueError("cannot divide by zero")
    return (now / before - 1) * 100


def basis_percent(derivative_price, spot_price):
    return percent_change(derivative_price, spot_price)


def brier_score(forecasts, outcomes):
    """Three-outcome Brier score: 0 is perfect, 2 is worst.

    forecasts: dicts of outcome -> probability. outcomes: the outcome names.
    """
    if not forecasts or len(forecasts) != len(outcomes):
        raise ValueError("forecasts and outcomes must match")
    total = 0.0
    for forecast, actual in zip(forecasts, outcomes):
        if actual not in forecast or not math.isclose(sum(forecast.values()), 1, abs_tol=1e-9):
            raise ValueError("invalid forecast")
        total += sum((p - (name == actual)) ** 2 for name, p in forecast.items())
    return total / len(forecasts)


def triple_barrier(path, upper, lower):
    """Which barrier is touched first by a sequence of prices?"""
    for price in path:
        if price >= upper:
            return "bullish"
        if price <= lower:
            return "bearish"
    return "neutral"


# --- Remaining formulas from the framework. The walkthrough does not use these yet. ---

def pearson(xs, ys):
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("need two equal-length series")
    mx, my = mean(xs), mean(ys)
    top = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    bottom = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    if bottom == 0:
        raise ValueError("a series has no variation")
    return top / bottom


def garch_variance(omega, alpha, beta, last_return, last_variance):
    """One-step GARCH(1,1) forecast. The parameters must be fitted elsewhere."""
    if omega <= 0 or alpha < 0 or beta < 0 or alpha + beta >= 1:
        raise ValueError("parameters are not stationary")
    return omega + alpha * last_return**2 + beta * last_variance


def annualized_volatility(per_bar_volatility, bars_per_year):
    return per_bar_volatility * math.sqrt(bars_per_year)


def risk_reversal(call_iv, put_iv):
    """Same delta and expiry, in volatility points. Negative means puts cost more."""
    return call_iv - put_iv


def cumulative_volume_delta(buys, sells):
    """Running total of taker buys minus taker sells."""
    total, out = 0, []
    for b, s in zip(buys, sells):
        total += b - s
        out.append(total)
    return out


def relative_volume(current, previous):
    base = mean(previous)
    if base <= 0:
        raise ValueError("no previous volume")
    return current / base


def bayes_update(prior, likelihood_if_true, likelihood_if_false):
    evidence = likelihood_if_true * prior + likelihood_if_false * (1 - prior)
    if evidence == 0:
        raise ValueError("the evidence is impossible under both cases")
    return likelihood_if_true * prior / evidence


def logistic_probability(intercept, weights, features):
    score = intercept + sum(w * x for w, x in zip(weights, features))
    return 1 / (1 + math.exp(-score))


def monte_carlo_end_above(price, level, volatility, steps, paths=20_000, drift=0.0, seed=7):
    """Share of random paths that finish above a level (geometric Brownian motion)."""
    rng = random.Random(seed)
    move = (drift - volatility**2 / 2) * steps
    spread = volatility * math.sqrt(steps)
    return sum(price * math.exp(move + spread * rng.gauss(0, 1)) > level for _ in range(paths)) / paths


# --- Rules added from BIS-05 and BIS-06 ---

def triple_barrier_candles(candles, upper, lower):
    """Like triple_barrier, but honest about candles that touch both levels."""
    for c in candles:
        up, down = c["high"] >= upper, c["low"] <= lower
        if up and down:
            return "ambiguous"
        if up or down:
            return "bullish" if up else "bearish"
    return "neutral"


def alignment_score(directions):
    """BIS-06 ten-domain score, -100 to +100. None means unavailable and is left out.

    It describes agreement. It is not a probability.
    """
    assessed = [d for d in directions if d is not None]
    return 100 * sum(assessed) / len(assessed) if assessed else None


def reward_to_risk(direction, entry, stop, target):
    """R-multiple. direction is +1 for BUY and -1 for SELL. Costs are not included."""
    risk, reward = direction * (entry - stop), direction * (target - entry)
    if risk <= 0 or reward <= 0:
        raise ValueError("stop, entry and target are in the wrong order")
    return reward / risk
