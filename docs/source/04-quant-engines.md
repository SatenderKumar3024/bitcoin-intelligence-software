[← 3. Integration groups](03-integration-groups.md) · **Source 4 of 10** · [5. Specialist analysts →](05-specialist-analysts.md)

# 4. Quant engines

![Eight quantitative engines](../images/04-engines.svg)

The engines run after validation and before any analyst starts. The full engine is not deployed. The formulas listed here work in the walkthrough code.

## Engine 1: Statistical

**Question:** How unusual is this move?

- **Input:** Prices
- **Covers:** Returns, Z-scores, correlations, distributions
- **Formulas:** [1. Logarithmic return](10-formulas.md#1-logarithmic-return), [2. Z-score](10-formulas.md#2-z-score), [3. Robust Z-score](10-formulas.md#3-robust-z-score), [4. Pearson correlation](10-formulas.md#4-pearson-correlation)

## Engine 2: Volatility

**Question:** How large are moves right now?

- **Input:** Prices
- **Covers:** ATR, EWMA, GARCH, volatility regimes
- **Formulas:** [5. Average True Range (ATR)](10-formulas.md#5-average-true-range-atr), [6. EWMA volatility](10-formulas.md#6-ewma-volatility), [7. GARCH(1,1)](10-formulas.md#7-garch11), [8. Annualized volatility](10-formulas.md#8-annualized-volatility)

## Engine 3: Derivatives

**Question:** How are leveraged traders positioned?

- **Input:** Futures and options data
- **Covers:** Funding, basis, open interest, options skew
- **Formulas:** [9. Open-interest change](10-formulas.md#9-open-interest-change), [10. Futures basis](10-formulas.md#10-futures-basis), [11. Options risk reversal](10-formulas.md#11-options-risk-reversal)

## Engine 4: Microstructure

**Question:** Who is pressing harder?

- **Input:** Order books and trades
- **Covers:** Order imbalance, CVD, depth, taker volume
- **Formulas:** [12. Volume delta and CVD](10-formulas.md#12-volume-delta-and-cvd), [13. Order-book imbalance](10-formulas.md#13-order-book-imbalance), [14. Microprice](10-formulas.md#14-microprice), [15. VWAP](10-formulas.md#15-vwap), [16. Relative volume](10-formulas.md#16-relative-volume)

## Engine 5: Regime Detection

**Question:** Which kind of market is this?

- **Input:** Returns and volatility
- **Covers:** Trending, ranging, high or low volatility
- **Formulas:** None yet. Its rules still need to be defined.

## Engine 6: Probability

**Question:** How likely is each outcome?

- **Input:** All tested features
- **Covers:** Bayesian, logistic, calibrated classification
- **Formulas:** [17. Bayesian updating](10-formulas.md#17-bayesian-updating), [18. Logistic regression](10-formulas.md#18-logistic-regression)

## Engine 7: Simulation

**Question:** Which futures are plausible?

- **Input:** Volatility and price
- **Covers:** Monte Carlo, bootstrap, scenario analysis
- **Formulas:** [19. Monte Carlo simulation](10-formulas.md#19-monte-carlo-simulation)

## Engine 8: Model Validation

**Question:** Can the model be trusted?

- **Input:** Past forecasts and outcomes
- **Covers:** Walk-forward, Brier score, calibration
- **Formulas:** [20. Brier score](10-formulas.md#20-brier-score)

---

[← 3. Integration groups](03-integration-groups.md) · **Source 4 of 10** · [5. Specialist analysts →](05-specialist-analysts.md)
