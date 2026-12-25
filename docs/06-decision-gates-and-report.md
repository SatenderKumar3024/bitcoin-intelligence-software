[← 5. Analysts, managers and CEO](05-analysts-managers-ceo.md) · **Guide 6 of 8** · [7. Storage and learning →](07-storage-and-learning.md)

# 6. Decision gates and report

![Eight decision gates](images/06-gates.svg)

**Source files:** [Decision gates](source/08-decision-gates.md) · [Reports](source/09-reports.md)

BIS can return **STAND ASIDE** even when several analysts favour a direction.

| Gate | Question | Example of a failure |
|---|---|---|
| G01 Evidence Integrity | Are sources, instruments and units correct? | A price stored as open interest |
| G02 Temporal Integrity | Is the data fresh and known before the cutoff? | A three-hour-old order book |
| G03 Mathematical Integrity | Are the calculations verified? | A number that cannot be recalculated |
| G04 Institutional Independence | Did analysts work apart, with no double counting? | One analyst saw another's report |
| G05 Contradictions & Regime | Are conflicts settled? | Two spot prices disagree without explanation |
| G06 Predictive Probability | Is there a validated, calibrated model? | None exists yet |
| G07 Technical Readiness | Are entry, invalidation and targets in order? | A BUY with its stop above the entry |
| G08 Executive Consistency | Does the decision match the evidence? | The report omits missing data |

## The choice behind G06

BIS-05 lets the system owner choose what happens without a validated probability model:

| Policy | Result | Try it |
|---|---|---|
| **Strict** | G06 fails: STAND ASIDE | `python -m bis_walkthrough` |
| **Flexible** | G06 passes with limitations. A conditional BUY or SELL is possible, marked "probability not validated" | `python -m bis_walkthrough --policy qualitative` |

The walkthrough and the sample report use the strict policy. A number is never invented under either one.

## The six-page report

![Six report pages](images/14-report.svg)

| Page | Title | Contents |
|---:|---|---|
| 1 | Bitcoin Institutional Research & Trading Intelligence | Title page, reference price, times, research coverage |
| 2 | Analyst Review & Departmental Intelligence | Nine analyst cards, direction matrix, three managers |
| 3 | Market Bias & Priority Price Levels | Timeframes, ten domains, starred price levels |
| 4 | Liquidity Map & Swing Structure | Bullish and bearish maps, swing chart, level register |
| 5 | CEO Trading Decision & Trade Cards | Decision, BUY and SELL cards, reward-to-risk |
| 6 | Executive Candlestick Chart & Final Trading Terminal | Candles with levels, eight gates, final decision |

**[See all six pages finished with made-up data](sample-report/README.md).**

Two numbers are easy to misread:

- **Alignment score**, from -100 to +100, says how far the ten domains agree. A score of +60 is not a 60% chance.
- **Priority stars** say how important a level is to read. They do not say how likely price is to reach it.

**Outside the scope of BIS:** FTMO account calculations, position sizing, leverage and automated trade execution.

---

[← 5. Analysts, managers and CEO](05-analysts-managers-ceo.md) · **Guide 6 of 8** · [7. Storage and learning →](07-storage-and-learning.md)
