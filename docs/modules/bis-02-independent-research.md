[← BIS-01](bis-01-initialization-and-manual-research.md) · **Module 2 of 7** · [BIS-03 →](bis-03-data-engineering-and-computing.md)

# BIS-02: Independent Research

**Gathers outside evidence to test, complete and challenge yours.**

|  |  |
|---|---|
| Stage | 02: Independent Research & Computing |
| Takes in | Repository A and your Stage 02 authorization |
| Makes | **Repository B** |

## What it does

1. Compare your research with what is needed
2. Choose one main source for each metric
3. Use a fallback only when the main source fails
4. Look for evidence that disagrees
5. Record what could not be found

## What it must never do

- Overwrite your research
- Average two values that conflict
- Call three copies of one story three sources

## How it is checked

Targets include a Bitcoin price about 60 seconds old and an order book about 30 seconds old.

## Where each kind of data comes from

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

---

[← BIS-01](bis-01-initialization-and-manual-research.md) · **Module 2 of 7** · [BIS-03 →](bis-03-data-engineering-and-computing.md)
