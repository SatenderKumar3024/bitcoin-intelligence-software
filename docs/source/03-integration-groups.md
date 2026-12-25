[← 2. Instruments](02-instruments.md) · **Source 3 of 13** · [4. Quant engines →](04-quant-engines.md)

# 3. Integration groups

![Ten integration groups](../images/12-integrations.svg)

| # | Integration | What it provides | Mainly used by |
|---:|---|---|---|
| 1 | **Python, DuckDB, Parquet** | Mathematical computation and analytical storage | Every layer |
| 2 | **Deribit API** | Options chains, DVOL, implied volatility, funding | Analyst 5 |
| 3 | **OKX and Gate APIs** | Funding, liquidations, order books, taker trades | Analysts 5 and 6 |
| 4 | **FRED** | Federal Reserve and macroeconomic data | Analyst 1 |
| 5 | **TradingView MCP** | Prices, technical structure, watchlists | Analysts 1, 8 and 9 |
| 6 | **DefiLlama API** | Stablecoin supply and liquidity | Analyst 2 |
| 7 | **Coin Metrics API** | Blockchain and exchange capital flows | Analyst 4 |
| 8 | **CoinGecko API** | Cross-exchange cryptocurrency metrics | Cross-checks |
| 9 | **Exa** | Independent financial research | Analyst 3 |
| 10 | **Bigdata.com** | Institutional financial news and events | Analyst 3 |

The last column is a suggestion based on each analyst's role. The specification does not assign sources one by one.

## Outside the ten

| Service | State |
|---|---|
| MotherDuck | Proposed permanent database, not yet validated |
| CoinGlass | Optional paid source for wider derivatives data |
| Google Drive | Planned for configuration and document backups |

## Rules for every connection

1. Test it at the start of each session. Yesterday's access proves nothing.
2. Call it only when the research needs it.
3. Record the source and time of every value.
4. If it fails, report the gap. Never invent a value.
5. Keep passwords and API keys out of this repository.

## Main and backup routes

| Need | First choice | Backup |
|---|---|---|
| Bitcoin spot and OHLCV | TradingView, exchange data | Other validated market sources |
| Bitcoin options | Deribit | Other qualified options sources |
| Perpetuals | OKX, Gate | Kraken, Bitget |
| Whole-market derivatives | CoinGecko, exchange data | Approved derivatives providers |
| Macro data | FRED, official releases | TradingView macro series |
| Stablecoin supply | DefiLlama | TradingView market-cap series |
| Blockchain metrics | Coin Metrics Community | Other authorized providers |
| ETF flows | Issuer and fund-flow publications, found through Exa | Qualified financial research |
| Financial news | Bigdata.com | Exa, original publications |

These routes come from BIS-02. A backup is used only when the first choice fails. **Still weak:** structured access to ETF flows is incomplete, so check each value by hand.

---

[← 2. Instruments](02-instruments.md) · **Source 3 of 13** · [4. Quant engines →](04-quant-engines.md)
