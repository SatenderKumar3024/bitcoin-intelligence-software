[← 2. Session workflow](02-session-workflow.md) · **Guide 3 of 8** · [4. Quantitative engine →](04-quantitative-engine.md)

# 3. Data and connectors

![Raw data passing 15 validation gates](images/03-data.svg)

**Source files:** [80 instruments](source/02-instruments.md) · [Integration groups](source/03-integration-groups.md)

## From raw data to one trusted snapshot

```mermaid
flowchart LR
    A[Your research] --> B[Bronze<br/>original evidence]
    C[External research] --> B
    B --> D{15 gates}
    D -->|pass| E[Silver<br/>validated data]
    D -->|fail| F[Rejected or disclosed<br/>never filled in]
    E --> G[Gold<br/>computed features]
```

| Gate | Name | It rejects |
|---|---|---|
| V01 | Source traceability | A number nobody can trace |
| V02 | Instrument identity | The wrong ticker, or a price labelled as open interest |
| V03 | Schema integrity | Missing or malformed fields |
| V04 | Numerical validity | Impossible or implausible values |
| V05 | Unit compatibility | USD mixed with USDT, BTC or contracts |
| V06 | Time order | Published before it was observed |
| V07 | Research cutoff | Information from the future |
| V08 | Freshness | Old data treated as current |
| V09 | Historical coverage | Too little history for the calculation |
| V10 | Missing data | Gaps hidden or turned into zero |
| V11 | Duplicates | One source counted twice |
| V12 | Cross-source agreement | Conflicts ignored or averaged away |
| V13 | Candle integrity | Unfinished candles used as finished |
| V14 | Quarantine list | Sources with known faults |
| V15 | Reproducible steps | Changes nobody can repeat |

The walkthrough runs 13 of the 15. V09 and V15 are still to be built.

Neither your research nor external research wins automatically. Disagreements are investigated and written down.

## How fresh must data be?

| Data | BIS-02 target |
|---|---|
| Bitcoin reference price | About 60 seconds |
| Order book | About 30 seconds |
| Candles | The latest closed candle |
| Funding and open interest | The provider's latest update |
| ETF flows | The latest published business day |
| Macro data | The latest official release |
| Closed markets | The latest valid value, labelled as closed |

These are research targets, not guarantees.

## Ten integration groups

| # | Integration | Used for |
|---:|---|---|
| 1 | Python, DuckDB, Parquet | Computation and analytical storage |
| 2 | Deribit API | Options chains, DVOL, implied volatility, funding |
| 3 | OKX and Gate APIs | Funding, liquidations, order books, taker trades |
| 4 | FRED | Federal Reserve and macroeconomic data |
| 5 | TradingView MCP | Prices, technical structure, watchlists |
| 6 | DefiLlama API | Stablecoin supply and liquidity |
| 7 | Coin Metrics API | Blockchain and exchange capital flows |
| 8 | CoinGecko API | Cross-exchange metrics |
| 9 | Exa | Independent financial research |
| 10 | Bigdata.com | Institutional news and events |

MotherDuck is proposed for permanent storage and is still pending. CoinGlass is an optional paid extra. BIS can start without it, provided the missing coverage is disclosed.

## TradingView watchlists

| Watchlist | Instruments | Purpose |
|---|---:|---|
| Master 60 | 60 | Broad crypto research |
| Core 20 | 20 | Rapid scan of priority instruments |
| Macro 20 | 20 | Cross-asset research |

That makes **80 unique instruments**, because all of Core 20 is also in Master 60. See the [full list](source/02-instruments.md).

Master 60 has six groups of ten: Bitcoin spot and price discovery, futures and derivatives, volatility and positioning, crypto capital and market breadth, stablecoins and liquidity, and relative strength and risk sentiment.

## BIS Quant Terminal v1.1

This is a custom Pine Script indicator with 22 outputs, intended for crypto timeframes from 5 minutes to 4 hours. Its code is not in this repository yet.

| Output | Meaning |
|---|---|
| Estimated Volume Delta | Buying versus selling, inferred from lower-timeframe candles |
| Estimated CVD | Running total of that estimate |
| VWAP | Volume-weighted price |
| ATR | Typical trading range |
| Historical Volatility | Annualized volatility over a fixed duration |
| Relative Volume | Current volume against the previous 20 bars |
| Perpetual Premium | Gap between perpetual and spot price |
| Open Interest | Positioning on a specific exchange |

The other outputs include timestamps, coverage measurements and data-quality flags. Volume delta here is an **estimate**. Real exchange trades take precedence when they are available.

---

[← 2. Session workflow](02-session-workflow.md) · **Guide 3 of 8** · [4. Quantitative engine →](04-quantitative-engine.md)
