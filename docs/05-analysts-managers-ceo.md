[← 4. Quantitative engine](04-quantitative-engine.md) · **Guide 5 of 8** · [6. Decision gates and report →](06-decision-gates-and-report.md)

# 5. Analysts, managers and CEO

![Nine analysts, three managers and the CEO engine](images/05-organization.svg)

**Source files:** [Specialist analysts](source/05-specialist-analysts.md) · [Department managers](source/06-department-managers.md) · [CEO](source/07-ceo.md)

These are AI research roles, not people with employment histories.

## Department A: Global Macro & Capital Intelligence

| Code | Analyst | Studies |
|---|---|---|
| A01 | Global Macro Analyst | Federal Reserve, inflation, rates, DXY, yields, gold, cross-asset links |
| A02 | Institutional Capital Flow Analyst | Bitcoin ETFs, stablecoin supply, institutional demand, capital rotation |
| A03 | News & Event Intelligence Analyst | News, regulation, geopolitical risk, event-driven sentiment |

**MA:** Chief Global Macro Strategist

## Department B: Crypto & Market Microstructure

| Code | Analyst | Studies |
|---|---|---|
| B04 | Blockchain & On-Chain Analyst | Exchange flows, activity, supply, holder behavior |
| B05 | Futures & Options Analyst | Open interest, funding, basis, implied volatility, skew, liquidations |
| B06 | Order Flow & Microstructure Analyst | Bookmap, taker trades, depth, absorption, imbalance |

**MB:** Chief Crypto Intelligence Strategist

## Department C: Quantitative & Technical Intelligence

| Code | Analyst | Studies |
|---|---|---|
| C07 | Quantitative Finance Analyst | Statistical models, volatility, regimes, calibration, machine learning |
| C08 | Multi-Timeframe Technical Analyst | Monthly, weekly, daily, 4H, 1H and 15M structure, and invalidation |
| C09 | Volume Profile & Auction Market Analyst | POC, value areas, VWAP, liquidity sweeps, order blocks, fair-value gaps |

**MC:** Chief Quantitative Trading Strategist

## Who can see what

| Role | Validated snapshot | Own department's reports | All nine reports | Manager reviews |
|---|:---:|:---:|:---:|:---:|
| Analyst, before submitting | Yes | No | No | No |
| Manager | For checking evidence | Yes | No | Own only |
| CEO engine | Yes | Yes | Yes | All three |

Isolation stops analysts from copying each other. It does **not** make them fully independent: they share the same data and possibly the same AI model, so they can still make the same mistake.

**Be honest about how it ran.** Each report must say one of these:

- **True isolated execution:** each analyst really ran in a separate context.
- **Sequential simulation:** one context played each role in turn. Isolation was limited.

## What a manager does

Managers do not average opinions. Each one:

1. checks sources and timestamps;
2. confirms calculations and assumptions;
3. investigates opposing conclusions;
4. removes evidence that was counted twice;
5. asks whether the signals suit the current regime;
6. names what is incomplete or unreliable;
7. writes one department conclusion.

## What the CEO engine does

It weighs evidence quality, adjusts for correlated signals, considers the regime, compares scenarios, and estimates probability only with a calibrated model. The result is a proposal with entry, invalidation and target levels. It is not yet a decision.

## Rules used in the walkthrough

BIS-05 forbids invented weights, so evidence is reconciled in words until a fusion model is validated. The walkthrough uses simple placeholders so that the flow is visible:

- **Analyst:** one threshold on one or two features, or "insufficient data" if an input is missing.
- **Manager:** takes a side only if at least two analysts agree and none opposes.
- **CEO:** takes a side only if at least two departments agree and none opposes.

These are not tested trading rules. See the [design review](08-design-review.md) for what must replace them.

---

[← 4. Quantitative engine](04-quantitative-engine.md) · **Guide 5 of 8** · [6. Decision gates and report →](06-decision-gates-and-report.md)
