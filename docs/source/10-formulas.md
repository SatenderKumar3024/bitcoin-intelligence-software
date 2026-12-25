[← 9. Reports](09-reports.md) · **Source 10 of 13** · [11. Evidence records →](11-evidence-records.md)

# 10. Formulas

![Twenty formulas in five groups](../images/15-formulas.svg)

Every formula has a plain explanation and a worked example. The answers are calculated by [`formulas.py`](../../bis_walkthrough/formulas.py) using the code in [`models.py`](../../bis_walkthrough/models.py). All example numbers are made up.

| # | Formula | In one line |
|---:|---|---|
| 1 | Logarithmic return | r = ln(price now / price before) |
| 2 | Z-score | z = (value - average) / standard deviation |
| 3 | Robust Z-score | z = 0.67449 x (value - median) / MAD |
| 4 | Pearson correlation | +1 move together, 0 unrelated, -1 move opposite |
| 5 | Average True Range (ATR) | new ATR = ((n - 1) x old ATR + latest true range) / n |
| 6 | EWMA volatility | new variance = 0.94 x old variance + 0.06 x latest return squared |
| 7 | GARCH(1,1) | next variance = base + reaction x latest move squared + memory x variance now |
| 8 | Annualized volatility | yearly volatility = volatility per bar x square root of bars per year |
| 9 | Open-interest change | change % = (open interest now / before - 1) x 100 |
| 10 | Futures basis | basis % = (derivative price / spot price - 1) x 100 |
| 11 | Options risk reversal | risk reversal = call volatility - put volatility |
| 12 | Volume delta and CVD | CVD = running total of (taker buys - taker sells) |
| 13 | Order-book imbalance | OBI = (bids - asks) / (bids + asks) |
| 14 | Microprice | microprice = (ask x bid size + bid x ask size) / total size |
| 15 | VWAP | VWAP = sum of (price x volume) / sum of volume |
| 16 | Relative volume | relative volume = volume now / average of the previous 20 bars |
| 17 | Bayesian updating | new belief = old belief adjusted by how well it explains the evidence |
| 18 | Logistic regression | probability = 1 / (1 + e^-score) |
| 19 | Monte Carlo simulation | simulate thousands of random futures, then count |
| 20 | Brier score | average squared distance between forecast and reality |

## Price and unusual moves

### 1. Logarithmic return

```math
r_t = \ln\left(\frac{P_t}{P_{t-1}}\right)
```

How much the price moved. Log returns can be added across time, which ordinary percentages cannot.

- **Example:** Bitcoin moves from 100,000 to 101,000. The log return is 0.00995, or about 0.995%.
- **Used by:** Engine 1; analysts 7 and 8
- **Watch out:** Use closed candles. An unfinished candle can still change.

### 2. Z-score

```math
z = \frac{x-\bar{x}}{s}
```

How unusual a value is. Zero is average, and beyond 2 or -2 is uncommon.

- **Example:** Recent values are 2, 4, 4, 4, 5, 5, 7 and 9. A new value of 9 has a Z-score of 1.87.
- **Used by:** Engine 1; analyst 7
- **Watch out:** Bitcoin has more extreme moves than a normal distribution expects.

### 3. Robust Z-score

```math
z_{robust} = \frac{0.67449\,(x-\mathrm{median})}{\mathrm{MAD}}
```

The same idea, using the median. One wild candle cannot distort it as much. MAD is the median distance from the median.

- **Example:** Values are 1, 2, 3, 4 and 5. The value 5 scores 1.349.
- **Used by:** Engine 1; analyst 7
- **Watch out:** It fails when more than half the values are identical.

### 4. Pearson correlation

```math
\rho = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum (x_i-\bar{x})^2\,\sum (y_i-\bar{y})^2}}
```

Whether two markets move together, such as Bitcoin and the Nasdaq.

- **Example:** Bitcoin returns are 1, 2, -1, 3 and the dollar's are -1, -1, 1, -2. The correlation is -0.969.
- **Used by:** Engine 1; analysts 1 and 7
- **Watch out:** Use returns, not prices. Correlation changes over time and does not prove a cause.

## Volatility

### 5. Average True Range (ATR)

```math
TR_t = \max(H_t-L_t,\ |H_t-C_{t-1}|,\ |L_t-C_{t-1}|) \qquad ATR_t = \frac{(n-1)\,ATR_{t-1}+TR_t}{n}
```

The typical size of a candle, including gaps. The walkthrough uses it to place invalidation and target levels.

- **Example:** Two candles have true ranges of 800 and 1,200. The first two-candle ATR is 1,000.
- **Used by:** Engine 2; analyst 8 and the CEO setup
- **Watch out:** ATR measures size, not direction. The first value is a simple average of n true ranges, so early readings need time to settle.

### 6. EWMA volatility

```math
\sigma_t^2 = \lambda\,\sigma_{t-1}^2 + (1-\lambda)\,r_t^2
```

Volatility that pays more attention to recent candles.

- **Example:** Volatility was 1% per bar and the latest move is 3%. With a decay of 0.94 it rises to 1.22%.
- **Used by:** Engine 2; analyst 7
- **Watch out:** The decay is a choice. A lower value reacts faster but is noisier.

### 7. GARCH(1,1)

```math
\sigma_{t+1}^2 = \omega + \alpha\,r_t^2 + \beta\,\sigma_t^2
```

Forecasts the next volatility. Large moves tend to be followed by large moves, and then calm slowly returns.

- **Example:** With illustrative settings of 0.000002, 0.08 and 0.90, volatility of 1% and a 3% move, the next volatility is 1.28%.
- **Used by:** Engine 2; analyst 7
- **Watch out:** The three settings must be fitted to real history. BIS has not done this yet.

### 8. Annualized volatility

```math
\sigma_{year} = \sigma_{bar}\sqrt{N}
```

Puts every timeframe on one yearly scale, so it can be compared with options volatility.

- **Example:** Volatility of 0.5% per hour, with 8,760 hours in a year, is 46.8% per year.
- **Used by:** Engine 2; analysts 5 and 7
- **Watch out:** Bitcoin trades 365 days a year. Using 252 trading days gives the wrong answer.

## Futures and options

### 9. Open-interest change

```math
\Delta OI = \left(\frac{OI_t}{OI_{t-1}}-1\right)\times 100
```

Whether positions are being opened or closed.

- **Example:** Open interest rises from 30,000 to 31,200 BTC, a change of +4.0%.
- **Used by:** Engine 3; analyst 5
- **Watch out:** Measure it in BTC. In dollars, open interest rises whenever the price rises.

### 10. Futures basis

```math
basis = \left(\frac{P_{derivative}}{P_{spot}}-1\right)\times 100
```

The gap between a futures or perpetual price and spot. Positive means the derivative costs more.

- **Example:** A perpetual trades at 100,050 while spot is 100,000. The basis is +0.05%.
- **Used by:** Engine 3; analyst 5
- **Watch out:** Both prices must have the same timestamp.

### 11. Options risk reversal

```math
RR_{25} = \sigma_{call,25\Delta} - \sigma_{put,25\Delta}
```

Whether traders pay more for upside or for protection. Negative means protection costs more.

- **Example:** Calls have 52% implied volatility and puts have 57%. The risk reversal is -5 points.
- **Used by:** Engine 3; analyst 5
- **Watch out:** Compare the same expiry and the same delta.

## Order flow

### 12. Volume delta and CVD

```math
\Delta_t = V_{buy,t}-V_{sell,t} \qquad CVD_t = \sum_{i=1}^{t}\Delta_i
```

Which side is trading more aggressively, added up over time.

- **Example:** Taker buys are 120, 90 and 150 BTC. Taker sells are 100, 110 and 100. CVD ends at +50 BTC.
- **Used by:** Engine 4; analyst 6
- **Watch out:** Real trades come first. The Quant Terminal estimates delta from candles.

### 13. Order-book imbalance

```math
OBI = \frac{Q_{bid}-Q_{ask}}{Q_{bid}+Q_{ask}}
```

Which side has more waiting orders. It runs from -1 to +1.

- **Example:** There are 650 BTC of bids and 350 BTC of asks. The imbalance is +0.300.
- **Used by:** Engine 4; analyst 6
- **Watch out:** It is not a signal by itself. Orders can be cancelled or moved.

### 14. Microprice

```math
P_{micro} = \frac{P_{ask}\,Q_{bid}+P_{bid}\,Q_{ask}}{Q_{bid}+Q_{ask}}
```

A fairer middle price that leans toward the side with less resistance.

- **Example:** The bid is 99,999 with 3 BTC and the ask is 100,001 with 1 BTC. The microprice is 100,000.5.
- **Used by:** Engine 4; analyst 6
- **Watch out:** It describes the next few moments, not the next few hours.

### 15. VWAP

```math
VWAP = \frac{\sum P_i V_i}{\sum V_i} \qquad P_i = \frac{H_i+L_i+C_i}{3}
```

The average price paid, giving busy candles more weight.

- **Example:** 100 BTC trade at 100,000 and 300 BTC trade at 100,400. VWAP is 100,300.
- **Used by:** Engine 4; analyst 9
- **Watch out:** State where it starts. A daily and a weekly VWAP are different lines.

### 16. Relative volume

```math
RVOL_t = \frac{V_t}{\frac{1}{20}\sum_{i=1}^{20}V_{t-i}}
```

Whether trading is busier than normal. 1 is normal and 2 is twice as busy.

- **Example:** This bar trades 180 BTC and the previous 20 average 100 BTC. Relative volume is 1.8.
- **Used by:** Engine 4; analysts 6 and 9
- **Watch out:** Compare closed bars. A new candle always looks quiet at first.

## Probability and proof

### 17. Bayesian updating

```math
P(H\mid E) = \frac{P(E\mid H)\,P(H)}{P(E\mid H)\,P(H)+P(E\mid \neg H)\,P(\neg H)}
```

Changes a belief by the right amount when new evidence arrives.

- **Example:** You start at 50%. A signal appears 60% of the time before rises and 40% before falls. The new belief is 60%.
- **Used by:** Engine 6; CEO engine
- **Watch out:** Nine related signals are not nine separate pieces of evidence.

### 18. Logistic regression

```math
P(y=1) = \frac{1}{1+e^{-(\beta_0+\beta_1x_1+\dots+\beta_kx_k)}}
```

Turns several measurements into one probability between 0 and 1.

- **Example:** With illustrative weights of 0.8 and 0.5, and inputs of 0.3 and 0.4, the probability is 60.8%.
- **Used by:** Engine 6; CEO engine
- **Watch out:** Weights must be learned from history and tested on unseen data. BIS has none yet.

### 19. Monte Carlo simulation

```math
P_{T} = P_0\,\exp\left[\left(\mu-\tfrac{1}{2}\sigma^2\right)T+\sigma\sqrt{T}\,Z\right]
```

Creates many possible futures and counts how often something happens. Z is a random normal number.

- **Example:** With 0.5% volatility per hour and no trend, 20,000 simulated paths finish more than 2% higher after 24 hours about 21% of the time.
- **Used by:** Engine 7; analyst 7
- **Watch out:** The result is only as good as its assumptions. Real Bitcoin jumps more than this model.

### 20. Brier score

```math
Brier = \frac{1}{N}\sum_{i=1}^{N}\sum_{k=1}^{3}(p_{ik}-y_{ik})^2
```

Scores forecasts after the outcome is known. 0 is perfect, 2 is worst, and guessing one third each scores 0.667.

- **Example:** A forecast says 55% bullish, 25% bearish, 20% neutral, and the outcome is bullish. It scores 0.305.
- **Used by:** Engine 8; Gate G06 and the learning system
- **Watch out:** One forecast proves nothing. Judge it over many.

## The rule that joins them

A three-outcome forecast must always add up to 100%:

```math
P_{bullish}+P_{bearish}+P_{neutral}=1
```

Formulas 7 and 18 need settings learned from history. Until that is done and tested, BIS reports probability as unavailable.

Want every formula? See the [registry](12-formula-registry.md).

---

[← 9. Reports](09-reports.md) · **Source 10 of 13** · [11. Evidence records →](11-evidence-records.md)
