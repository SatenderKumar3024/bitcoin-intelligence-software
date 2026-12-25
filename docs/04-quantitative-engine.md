[← 3. Data and connectors](03-data-and-connectors.md) · **Guide 4 of 8** · [5. Analysts, managers and CEO →](05-analysts-managers-ceo.md)

# 4. Quantitative engine

![Eight engines and three possible outcomes](images/04-engines.svg)

**Source files:** [Quant engines](source/04-quant-engines.md) · [20 formulas](source/10-formulas.md)

Layer 05 computes every number before an analyst starts. The full engine is not deployed.

| # | Engine | Covers | In this code |
|---:|---|---|---|
| 1 | Statistical | Returns, Z-scores, correlations, distributions | Returns and Z-scores |
| 2 | Volatility | ATR, EWMA, GARCH, volatility regimes | ATR, EWMA and GARCH |
| 3 | Derivatives | Funding, basis, open interest, options skew | Basis and open-interest change |
| 4 | Microstructure | Order imbalance, CVD, depth, taker volume | Order imbalance and microprice |
| 5 | Regime Detection | Trending, ranging, high or low volatility | No |
| 6 | Probability | Bayesian, logistic, calibrated classification | Formulas only, no trained model |
| 7 | Simulation | Monte Carlo, bootstrap, scenarios | Monte Carlo formula only |
| 8 | Model Validation | Walk-forward, Brier score, calibration | Brier score |

The most important formulas are below. [All 20 are explained here](source/10-formulas.md), each with a worked example. The [registry](source/12-formula-registry.md) lists all 87 research formulas and 20 executive formulas.

## Core formulas

**Log return** measures the price move between two bars.

```math
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
```

**Z-score** says how unusual a value is. The robust version uses the median, so one extreme candle distorts it less.

```math
z = \frac{x-\bar{x}}{s} \qquad z_{robust} = \frac{0.67449\,(x-\mathrm{median})}{\mathrm{MAD}}
```

**EWMA volatility** gives recent moves more weight. The walkthrough uses a decay of 0.94.

```math
\sigma_t^2 = \lambda\,\sigma_{t-1}^2 + (1-\lambda)\,r_t^2
```

**Basis** is the gap between the derivative and spot price.

```math
basis = \left(\frac{P_{derivative}}{P_{spot}}-1\right)\times 100
```

**Order-book imbalance** runs from -1 (all asks) to +1 (all bids).

```math
OBI = \frac{Q_{bid}-Q_{ask}}{Q_{bid}+Q_{ask}}
```

With 650 BTC bid and 350 BTC ask, the result is 0.300. Bids dominate, but this is not a buy signal by itself, because orders can be cancelled or moved.

**Microprice** leans toward the side more likely to be hit next.

```math
P_{micro} = \frac{P_{ask}\,Q_{bid}+P_{bid}\,Q_{ask}}{Q_{bid}+Q_{ask}}
```

## Measuring the future: three outcomes

A forecast needs an upper price, a lower price and an expiry time. The outcome depends on what happens first.

```mermaid
flowchart LR
    A[Forecast starts] --> B{First event}
    B -->|Upper barrier| C[Bullish]
    B -->|Lower barrier| D[Bearish]
    B -->|Time expires| E[Neutral]
```

```math
P_{bullish}+P_{bearish}+P_{neutral}=1
```

If one candle touches both barriers and the order is unknown, the result is **ambiguous**. It is never counted as a win. BIS suggests horizons of 1, 4, 12 and 24 hours, and their probabilities are never mixed.

After expiry, the **Brier score** measures the forecast, where $y$ is 1 for the outcome that happened and 0 for the others:

```math
Brier = \frac{1}{N}\sum_{i=1}^{N}\sum_{k=1}^{3}(p_{ik}-y_{ik})^2
```

In this three-outcome form, 0 is perfect and 2 is worst. Always answering one third each scores about 0.667, so a useful model has to do better than that.

## Three numbers that must not be mixed

| Measure | Question |
|---|---|
| Directional probability | How likely is the defined outcome? |
| Evidence confidence | How complete and reliable are the inputs? |
| Execution readiness | Do technical conditions support the setup? |

If no calibrated model exists, probability is reported as **unavailable**. A percentage is never invented.

---

[← 3. Data and connectors](03-data-and-connectors.md) · **Guide 4 of 8** · [5. Analysts, managers and CEO →](05-analysts-managers-ceo.md)
