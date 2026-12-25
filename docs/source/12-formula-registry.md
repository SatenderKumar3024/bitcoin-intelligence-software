[← 11. Evidence records](11-evidence-records.md) · **Source 12 of 15** · [13. Tests →](13-tests.md)

# 12. Formula registry

![Formula groups](../images/15-formulas.svg)

BIS-03 registers **87 research formulas** and BIS-05 adds **20 executive formulas**. 26 of the 87 have working code in this repository. A registered formula is a definition. It is not proof that a method predicts Bitcoin.

New to this? Start with the [20 explained formulas](10-formulas.md).

## Price, returns and trend

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F01 | Simple return | `P(t) / P(t-1) - 1` | Percentage move between two prices | `percent_change` |
| F02 | Logarithmic return | `ln(P(t) / P(t-1))` | A move that can be added over time | `log_returns` |
| F03 | Cumulative return | `product of (1 + R) - 1` | Total move over many periods |  |
| F04 | Simple moving average | `sum of P / N` | Average price of the last N bars |  |
| F05 | Exponential moving average | `a x P(t) + (1 - a) x EMA(t-1), a = 2 / (N + 1)` | Average that favours recent prices |  |
| F06 | Rate of change | `100 x (P(t) / P(t-N) - 1)` | Speed of the move over N bars | `percent_change` |
| F07 | Trend regression | `ln P(t) = a + b x t + error` | Slope of the best-fit trend line |  |

## Descriptive statistics

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F08 | Arithmetic mean | `sum of x / N` | The average |  |
| F09 | Sample variance | `sum of (x - mean)^2 / (N - 1)` | Spread, squared |  |
| F10 | Sample standard deviation | `square root of variance` | Typical distance from the average |  |
| F11 | Standard Z-score | `(x - mean) / s` | How unusual a value is | `z_score` |
| F12 | Median absolute deviation | `median of abs(x - median)` | Spread that ignores extremes |  |
| F13 | Robust Z-score | `0.67448975 x (x - median) / MAD` | Unusualness, resistant to outliers | `robust_z_score` |
| F14 | Empirical quantiles | `value below which q% of data falls` | Where a value ranks in history |  |

## Volatility and range

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F15 | Historical volatility | `s(returns) x sqrt(bars per year)` | Yearly volatility | `annualized_volatility` |
| F16 | Realized variance | `sum of r^2` | Movement that actually happened |  |
| F17 | True range | `max(H - L, abs(H - Cprev), abs(L - Cprev))` | Size of one bar, gaps included |  |
| F18 | Average true range | `((N - 1) x ATR(t-1) + TR) / N` | Typical bar size, Wilder smoothing | `average_true_range` |
| F19 | Normalized ATR | `100 x ATR / close` | ATR as a percentage of price |  |
| F20 | EWMA variance | `L x var(t-1) + (1 - L) x e(t-1)^2` | Volatility that favours recent moves | `ewma_volatility` |
| F21 | GARCH(1,1) | `w + a x e(t-1)^2 + b x var(t-1)` | Volatility that clusters, then calms | `garch_variance` |
| F22 | Parkinson volatility | `sum of ln(H / L)^2 / (4 N ln 2)` | Volatility from highs and lows |  |

## Technical and volume

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F23 | RSI | `100 - 100 / (1 + avg gain / avg loss)` | Balance of recent gains and losses |  |
| F24 | MACD | `EMA(fast) - EMA(slow)` | Gap between two moving averages |  |
| F25 | Bollinger Bands | `SMA +/- k x standard deviation` | A band around the average |  |
| F26 | Relative volume | `volume / mean of previous N bars` | Busy or quiet, compared with normal | `relative_volume` |
| F27 | VWAP | `sum of (p x V) / sum of V` | Average price weighted by volume | `vwap` |

## Correlation and regression

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F28 | Pearson correlation | `cov(X, Y) / (sX x sY)` | Do two markets move together? | `pearson` |
| F29 | Spearman correlation | `Pearson on ranks` | The same, using order only |  |
| F30 | Regression beta | `cov(rBTC, rX) / var(rX)` | Bitcoin's sensitivity to another market |  |
| F31 | Multiple regression | `r = a + b1 X1 + ... + bk Xk + error` | Several influences at once |  |
| F32 | Rolling correlation | `correlation over a moving window` | How a relationship changes |  |

## Macro and capital flows

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F33 | Net flow | `inflows - outflows` | Money entering or leaving |  |
| F34 | Cumulative net flow | `sum of net flows` | The running total |  |
| F35 | Flow normalization | `net flow / reference size` | Flow compared with something meaningful |  |
| F36 | Real yield approximation | `nominal yield - expected inflation` | Interest after inflation |  |
| F37 | Monetary liquidity proxy | `Fed assets - Treasury cash - reverse repo` | A simplified measure of available dollars |  |
| F38 | Market dominance | `100 x asset cap / total cap` | Share of the whole market |  |
| F39 | Stablecoin supply change | `S(t) - S(t-N)` | Growth of digital dollars | `percent_change` |

## Futures and perpetuals

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F40 | Open-interest change | `100 x (OI(t) / OI(t-1) - 1)` | Positions opened or closed | `percent_change` |
| F41 | Futures basis | `100 x (F / S - 1)` | Futures price against spot | `basis_percent` |
| F42 | Annualized basis | `(F / S - 1) x 365 / days left` | Basis as a yearly rate, dated futures only |  |
| F43 | Perpetual premium | `10,000 x (perp / spot - 1)` | Premium in basis points. Not funding |  |
| F44 | Funding normalization | `f x (24 / h) x 365` | Funding as a simple yearly rate |  |
| F45 | Positioning ratio | `longs / shorts` | Provider-defined long-short ratio |  |
| F46 | Liquidation imbalance | `(Lshort - Llong) / (Lshort + Llong)` | Which side was forced out |  |

## Options

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F47 | Put-call ratio | `puts / calls` | Demand for puts against calls |  |
| F48 | 25-delta risk reversal | `IV(call) - IV(put)` | Which side costs more | `risk_reversal` |
| F49 | Butterfly volatility | `(IV(call) + IV(put)) / 2 - IV(ATM)` | Price of extreme moves |  |
| F50 | Volatility term structure | `w(T) = IV^2 x T` | Volatility across expiries |  |
| F51 | Forward implied variance | `(w(T2) - w(T1)) / (T2 - T1)` | Volatility expected between two dates |  |
| F52 | Implied price movement | `S x IV x sqrt(T)` | Approximate size of an expected move |  |
| F53 | Black-76 pricing and Greeks | `call = e^(-rT) (F N(d1) - K N(d2))` | Option value and sensitivities |  |

## Order flow and microstructure

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F54 | Midprice | `(bid + ask) / 2` | Middle of the market |  |
| F55 | Bid-ask spread | `ask - bid` | Cost of trading immediately |  |
| F56 | Order-book imbalance | `(Qbid - Qask) / (Qbid + Qask)` | Which side has more waiting orders | `order_book_imbalance` |
| F57 | Microprice | `(ask x Qbid + bid x Qask) / (Qbid + Qask)` | Middle price, weighted by size | `microprice` |
| F58 | Volume delta | `taker buys - taker sells` | Who is more aggressive | `cumulative_volume_delta` |
| F59 | Cumulative volume delta | `CVD(t-1) + delta(t)` | Running total of delta | `cumulative_volume_delta` |
| F60 | Trade imbalance | `signed volume / total volume` | Aggression from -1 to +1 |  |
| F61 | Kyle price impact | `dP = a + L x signed volume + error` | Price move per unit traded |  |
| F62 | Amihud illiquidity | `mean of abs(R) / dollar volume` | Move per dollar traded |  |

## Volume profile

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F63 | Point of control | `price bin with the most volume` | The most traded price |  |
| F64 | Value area | `region holding about 70% of volume` | Where most trading happened |  |
| F65 | Volume concentration | `sum of share^2` | Is volume focused or spread out? |  |

## On-chain

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F66 | MVRV | `market cap / realized cap` | Price against average cost |  |
| F67 | Realized price | `realized cap / supply` | Average cost of all coins |  |
| F68 | NVT | `network value / transaction volume` | Value against network use |  |
| F69 | Exchange net flow | `inflows - outflows` | Coins moving to or from exchanges |  |
| F70 | On-chain growth rate | `100 x (X(t) / X(t-N) - 1)` | Growth of a network measure | `percent_change` |

## Probability

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F71 | Empirical probability | `count(event) / count(all)` | How often it happened before |  |
| F72 | Conditional probability | `P(A and B) / P(B)` | Chance of A when B is true |  |
| F73 | Bayes' theorem | `P(E\|H) x P(H) / P(E)` | Update a belief with evidence | `bayes_update` |
| F74 | Logistic probability | `1 / (1 + e^-z)` | Turn a score into a probability | `logistic_probability` |
| F75 | Multiclass softmax | `e^z(k) / sum of e^z(j)` | Several scores into probabilities |  |
| F76 | Regime-conditioned probability | `sum of P(E\|R) x P(R)` | Probability across market types |  |
| F77 | Probability ensemble | `sum of w(k) x P(k)` | A weighted mix of models |  |

## Simulation

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F78 | Geometric Brownian motion | `S x exp((m - s^2 / 2) dt + s sqrt(dt) Z)` | Random price paths | `monte_carlo_end_above` |
| F79 | Bootstrap simulation | `resample blocks of real returns` | Paths built from history |  |
| F80 | Simulated event probability | `paths with the event / all paths` | Count what happened in simulation | `monte_carlo_end_above` |
| F81 | Monte Carlo error | `sqrt(p (1 - p) / M)` | Error from using a limited number of paths |  |

## Model performance

| ID | Name | Formula | In plain words | Code |
|---|---|---|---|---|
| F82 | Binary Brier score | `mean of (p - y)^2` | Accuracy of yes-or-no forecasts |  |
| F83 | Multiclass Brier score | `mean of sum of (p(k) - y(k))^2` | Accuracy across several outcomes | `brier_score` |
| F84 | Logarithmic loss | `-mean of sum of y x ln(p)` | Punishes confident mistakes |  |
| F85 | Balanced accuracy | `mean of recall per class` | Fair when classes are uneven |  |
| F86 | Brier skill score | `1 - BS(model) / BS(reference)` | Better than a simple baseline? |  |
| F87 | Expected calibration error | `weighted abs(observed - predicted)` | Do 60% forecasts happen 60% of the time? |  |

## Executive formulas

These are used by the CEO engine. Most repeat a research formula under an executive number.

| ID | Name | Formula | Same as | Code |
|---|---|---|---|---|
| EX01 | Logarithmic return | `ln(P(t) / P(t-1))` | F02 |  |
| EX02 | Bayesian posterior | `P(E\|H) x P(H) / P(E)` | F73 |  |
| EX03 | Posterior odds | `prior odds x likelihood ratio` | New |  |
| EX04 | Logistic probability | `1 / (1 + e^-z)` | F74 |  |
| EX05 | Multiclass softmax | `e^z(k) / sum of e^z(j)` | F75 |  |
| EX06 | Covariance-aware variance | `w' x Cov x w` | New |  |
| EX07 | Validated ensemble | `sum of w(k) x P(k)` | F77 |  |
| EX08 | Regime-conditioned probability | `sum of P(E\|R) x P(R)` | F76 |  |
| EX09 | Monte Carlo event probability | `paths with the event / all paths` | F80 |  |
| EX10 | Monte Carlo sampling error | `sqrt(p (1 - p) / M)` | F81 |  |
| EX11 | Binary Brier score | `mean of (p - y)^2` | F82 |  |
| EX12 | Multiclass Brier score | `mean of sum of (p(k) - y(k))^2` | F83 |  |
| EX13 | Logarithmic loss | `-mean of sum of y x ln(p)` | F84 |  |
| EX14 | Brier skill score | `1 - BS(model) / BS(reference)` | F86 |  |
| EX15 | Predictive entropy | `-sum of p x ln(p)` | New |  |
| EX16 | Conditional expected return | `sum of p(k) x E(R given k)` | New |  |
| EX17 | Scenario expected utility | `sum of p(k) x U(k)` | New |  |
| EX18 | Reward-to-risk geometry | `(target - entry) / (entry - invalidation)` | New | `reward_to_risk` |
| EX19 | Volatility-standardized distance | `abs(target - price) / ATR` | New |  |
| EX20 | Break-even probability | `loss / (gain + loss)` | New |  |

Functions named under Code are in [`models.py`](../../bis_walkthrough/models.py).

---

[← 11. Evidence records](11-evidence-records.md) · **Source 12 of 15** · [13. Tests →](13-tests.md)
