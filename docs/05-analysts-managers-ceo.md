[← 4. Quantitative engine](04-quantitative-engine.md) · **Guide 5 of 8** · [6. Decision gates and report →](06-decision-gates-and-report.md)

# 5. Analysts, managers and CEO

![Nine analysts, three managers and the CEO engine](images/05-organization.svg)

**Source files:** [Specialist analysts](source/05-specialist-analysts.md) · [Department managers](source/06-department-managers.md) · [CEO](source/07-ceo.md)

These are AI research roles, not people with employment histories.

## Department A: Global Macro & Capital Intelligence

| # | Analyst | Studies |
|---:|---|---|
| 1 | Global Macro Analyst | Federal Reserve, inflation, rates, DXY, yields, gold, cross-asset links |
| 2 | Institutional Capital Flow Analyst | Bitcoin ETFs, stablecoin supply, institutional demand, capital rotation |
| 3 | News & Event Intelligence Analyst | News, regulation, geopolitical risk, event-driven sentiment |

Manager A: Chief Global Macro Strategist

## Department B: Crypto & Market Microstructure

| # | Analyst | Studies |
|---:|---|---|
| 4 | Blockchain & On-Chain Analyst | Exchange flows, activity, supply, holder behavior |
| 5 | Futures & Options Analyst | Open interest, funding, basis, implied volatility, skew, liquidations |
| 6 | Order Flow & Microstructure Analyst | Bookmap, taker trades, depth, absorption, imbalance |

Manager B: Chief Crypto Intelligence Strategist

## Department C: Quantitative & Technical Intelligence

| # | Analyst | Studies |
|---:|---|---|
| 7 | Quantitative Finance Analyst | Statistical models, volatility, regimes, calibration, machine learning |
| 8 | Multi-Timeframe Technical Analyst | Monthly, weekly, daily, 4H, 1H and 15M structure, and invalidation |
| 9 | Volume Profile & Auction Market Analyst | POC, value areas, VWAP, liquidity sweeps, order blocks, fair-value gaps |

Manager C: Chief Quantitative Trading Strategist

## Who can see what

| Role | Validated snapshot | Own department's reports | All nine reports | Manager reviews |
|---|:---:|:---:|:---:|:---:|
| Analyst, before submitting | Yes | No | No | No |
| Manager | For checking evidence | Yes | No | Own only |
| CEO engine | Yes | Yes | Yes | All three |

Isolation stops analysts from copying each other. It does **not** make them fully independent: they share the same data and possibly the same AI model, so they can still make the same mistake.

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

The specification does not define a formula for combining views. The walkthrough uses simple placeholders so that the flow is visible:

- **Analyst:** one threshold on one or two features, or "insufficient data" if an input is missing.
- **Manager:** takes a side only if at least two analysts agree and none opposes.
- **CEO:** takes a side only if at least two departments agree and none opposes.

These are not tested trading rules. See the [design review](08-design-review.md) for what must replace them.

---

[← 4. Quantitative engine](04-quantitative-engine.md) · **Guide 5 of 8** · [6. Decision gates and report →](06-decision-gates-and-report.md)
