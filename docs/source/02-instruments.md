[← 1. System layers](01-system-layers.md) · **Source 2 of 13** · [3. Integration groups →](03-integration-groups.md)

# 2. Instruments

![The 80 instruments in nine groups](../images/11-instruments.svg)

**Master 60 + Macro 20 = 80 unique instruments.** Core 20 is a shortlist taken from Master 60, so it adds no new ones. The symbols come from the BIS watchlists on TradingView.

## Master 60: crypto research

### Bitcoin spot and price discovery (10)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `COINBASE:BTCUSD` | Bitcoin in US dollars, Coinbase | Yes |
| 2 | `BINANCE:BTCUSDT` | Bitcoin in Tether, Binance | Yes |
| 3 | `BITSTAMP:BTCUSD` | Bitcoin in US dollars, Bitstamp |  |
| 4 | `KRAKEN:BTCUSD` | Bitcoin in US dollars, Kraken | Yes |
| 5 | `OKX:BTCUSDT` | Bitcoin in Tether, OKX |  |
| 6 | `BYBIT:BTCUSDT` | Bitcoin in Tether, Bybit |  |
| 7 | `BITFINEX:BTCUSD` | Bitcoin in US dollars, Bitfinex |  |
| 8 | `BITGET:BTCUSDT` | Bitcoin in Tether, Bitget |  |
| 9 | `BINANCE:BTCUSDC` | Bitcoin in USD Coin, Binance |  |
| 10 | `CRYPTO:BTCUSD` | Bitcoin reference price |  |

### Futures and derivatives (10)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `BINANCE:BTCUSDT.P` | Tether-margined perpetual, Binance | Yes |
| 2 | `BYBIT:BTCUSDT.P` | Tether-margined perpetual, Bybit | Yes |
| 3 | `OKX:BTCUSDT.P` | Tether-margined perpetual, OKX | Yes |
| 4 | `BINANCE:BTCUSD.P` | US dollar perpetual, Binance | Yes |
| 5 | `DERIBIT:BTCUSD.P` | US dollar perpetual, Deribit | Yes |
| 6 | `BITGET:BTCUSDT.P` | Tether-margined perpetual, Bitget |  |
| 7 | `HTX:BTCUSDT.P` | Tether-margined perpetual, HTX |  |
| 8 | `BYBIT:BTCUSD.P` | US dollar perpetual, Bybit |  |
| 9 | `GATE:BTCUSDT.P` | Tether-margined perpetual, Gate |  |
| 10 | `KUCOIN:BTCUSDT.P` | Tether-margined perpetual, KuCoin |  |

### Volatility and positioning (10)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `BITFINEX:BVIVUST.P` | Perpetual on BVIV, a Bitcoin implied-volatility index |  |
| 2 | `BITFINEX:EVIVUST.P` | Perpetual on EVIV, an Ether implied-volatility index |  |
| 3 | `BITFINEX:BTCUSDLONGS` | Bitcoin margin longs, Bitfinex |  |
| 4 | `BITFINEX:BTCUSDSHORTS` | Bitcoin margin shorts, Bitfinex |  |
| 5 | `BITFINEX:ETHUSDLONGS` | Ether margin longs, Bitfinex |  |
| 6 | `BITFINEX:ETHUSDSHORTS` | Ether margin shorts, Bitfinex |  |
| 7 | `MEXC:BTCUSDT.P` | Tether-margined perpetual, MEXC |  |
| 8 | `KRAKEN:BTCUSD.PM` | Multi-collateral Bitcoin perpetual, Kraken |  |
| 9 | `BINANCE:ETHUSDT.P` | Ether perpetual, Binance |  |
| 10 | `DERIBIT:ETHUSD.P` | Ether perpetual, Deribit |  |

### Crypto capital and market breadth (10)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `CRYPTOCAP:TOTAL` | Total crypto market value | Yes |
| 2 | `CRYPTOCAP:TOTAL2` | Total, excluding Bitcoin |  |
| 3 | `CRYPTOCAP:TOTAL3` | Total, excluding Bitcoin and Ether |  |
| 4 | `CRYPTOCAP:TOTALES` | Total, excluding stablecoins |  |
| 5 | `CRYPTOCAP:TOTAL2ES` | Total, excluding Bitcoin and stablecoins | Yes |
| 6 | `CRYPTOCAP:TOTAL3ES` | Total, excluding Bitcoin, Ether and stablecoins | Yes |
| 7 | `CRYPTOCAP:BTC.D` | Bitcoin share of the market, % | Yes |
| 8 | `CRYPTOCAP:ETH.D` | Ether share of the market, % |  |
| 9 | `CRYPTOCAP:OTHERS` | Total, excluding the top 10 |  |
| 10 | `CRYPTOCAP:TOTAL3ESBTC` | TOTAL3ES measured against Bitcoin |  |

### Stablecoins and liquidity (10)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `CRYPTOCAP:STABLE.C` | Stablecoin market value | Yes |
| 2 | `CRYPTOCAP:FIATSTABLE.C` | Fiat-backed stablecoin market value |  |
| 3 | `CRYPTOCAP:STABLE.C.D` | Stablecoin share of the market, % |  |
| 4 | `CRYPTOCAP:USDT` | Tether market value |  |
| 5 | `CRYPTOCAP:USDC` | USD Coin market value |  |
| 6 | `CRYPTOCAP:USDT.D` | Tether share of the market, % | Yes |
| 7 | `CRYPTOCAP:USDC.D` | USD Coin share of the market, % | Yes |
| 8 | `CRYPTOCAP:DAI` | DAI market value |  |
| 9 | `KRAKEN:USDTUSD` | Tether in US dollars: is the peg holding? | Yes |
| 10 | `KRAKEN:USDCUSD` | USD Coin in US dollars: is the peg holding? |  |

### Relative strength and risk sentiment (10)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `BINANCE:ETHUSDT` | Ether in Tether | Yes |
| 2 | `BINANCE:SOLUSDT` | Solana in Tether | Yes |
| 3 | `BINANCE:BNBUSDT` | BNB in Tether |  |
| 4 | `BINANCE:XRPUSDT` | XRP in Tether |  |
| 5 | `BINANCE:DOGEUSDT` | Dogecoin in Tether |  |
| 6 | `BINANCE:ETHBTC` | Ether measured in Bitcoin | Yes |
| 7 | `BINANCE:SOLBTC` | Solana measured in Bitcoin | Yes |
| 8 | `CRYPTOCAP:LAYER1.C` | Layer 1 blockchain market value |  |
| 9 | `CRYPTOCAP:TOTALDEFI` | DeFi market value |  |
| 10 | `CRYPTOCAP:MEME.C` | Memecoin market value |  |

## Macro 20: the wider market

### Monetary liquidity (9)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `TVC:DXY` | US dollar index |  |
| 2 | `TVC:US10Y` | US 10-year government yield |  |
| 3 | `TVC:US02Y` | US 2-year government yield |  |
| 4 | `FRED:DFII10` | US 10-year real yield |  |
| 5 | `FRED:WALCL` | Federal Reserve total assets |  |
| 6 | `FRED:WTREGEN` | US Treasury General Account |  |
| 7 | `FRED:RRPONTSYD` | Overnight reverse repo balance |  |
| 8 | `FRED:M2SL` | US M2 money supply |  |
| 9 | `FRED:SOFR` | Secured Overnight Financing Rate |  |

### Cross-asset risk (7)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `CME_MINI:NQ1!` | Nasdaq-100 futures |  |
| 2 | `CME_MINI:ES1!` | S&P 500 futures |  |
| 3 | `CBOE:VIX` | US stock volatility index |  |
| 4 | `TVC:MOVE` | US bond volatility index |  |
| 5 | `OANDA:XAUUSD` | Gold in US dollars |  |
| 6 | `AMEX:HYG` | High-yield corporate bond ETF |  |
| 7 | `NASDAQ:TLT` | 20+ year US Treasury ETF |  |

### Institutional Bitcoin (4)

| # | Symbol | What it is | Core 20 |
|---:|---|---|---|
| 1 | `CME:BTC1!` | CME Bitcoin futures |  |
| 2 | `NASDAQ:IBIT` | iShares Bitcoin Trust ETF |  |
| 3 | `NASDAQ:MSTR` | Strategy Inc shares |  |
| 4 | `NASDAQ:COIN` | Coinbase shares |  |

## Core 20: the rapid scan

| Purpose | Symbols |
|---|---|
| Spot price discovery | `COINBASE:BTCUSD`, `BINANCE:BTCUSDT`, `KRAKEN:BTCUSD` |
| Derivatives intelligence | `BINANCE:BTCUSDT.P`, `BYBIT:BTCUSDT.P`, `OKX:BTCUSDT.P`, `BINANCE:BTCUSD.P`, `DERIBIT:BTCUSD.P` |
| Market breadth | `CRYPTOCAP:TOTAL`, `CRYPTOCAP:TOTAL2ES`, `CRYPTOCAP:TOTAL3ES`, `CRYPTOCAP:BTC.D` |
| Stablecoin liquidity | `CRYPTOCAP:STABLE.C`, `CRYPTOCAP:USDT.D`, `CRYPTOCAP:USDC.D`, `KRAKEN:USDTUSD` |
| Relative strength | `BINANCE:ETHUSDT`, `BINANCE:SOLUSDT`, `BINANCE:ETHBTC`, `BINANCE:SOLBTC` |

## Good to know

- `.P` marks a perpetual contract, which has no expiry date. `1!` marks a continuous futures chart.
- Bitcoin priced in USD, USDT and USDC are three different instruments. A stablecoin can move away from one dollar.
- `NASDAQ:IBIT` gives the price of one Bitcoin ETF. It does not give ETF inflows and outflows, which still need a source.

---

[← 1. System layers](01-system-layers.md) · **Source 2 of 13** · [3. Integration groups →](03-integration-groups.md)
