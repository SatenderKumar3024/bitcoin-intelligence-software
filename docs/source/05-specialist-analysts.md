[← 4. Quant engines](04-quant-engines.md) · **Source 5 of 15** · [6. Department managers →](06-department-managers.md)

# 5. Specialist analysts

![Nine analysts in three departments](../images/05-organization.svg)

Each analyst is an AI research role with one clear question. It works alone, sees only validated data and seals its report before anyone else reads it.

## Department A: Global Macro & Capital Intelligence

### A01 Global Macro Analyst

*Global Macroeconomics & Cross-Asset Intelligence*

**Question:** Is the wider economy helping or hurting Bitcoin?

|  |  |
|---|---|
| Studies | Federal Reserve, inflation, rates, DXY, yields, gold, cross-asset relationships |
| Suggested sources | FRED; TradingView Macro 20 |
| Delivers | Direction of liquidity, rates and the dollar |
| BIS-04 formulas | F01-F07, F11-F14, F28-F32, F36, F37 |
| Walkthrough rule | If the dollar index fell more than 0.25% in five days: bullish; the reverse is bearish |

### A02 Institutional Capital Flow Analyst

*Institutional Capital Flows & Liquidity Intelligence*

**Question:** Is large money entering or leaving?

|  |  |
|---|---|
| Studies | Bitcoin ETFs, stablecoin supply, institutional demand, capital rotation |
| Suggested sources | DefiLlama; ETF issuers and fund-flow publications, found through Exa |
| Delivers | Stablecoin growth and institutional demand |
| BIS-04 formulas | F28-F35, F37-F39 |
| Walkthrough rule | If stablecoin supply grew more than 0.25% in seven days: bullish; the reverse is bearish |

### A03 News & Event Intelligence Analyst

*News, Events, Geopolitics & Sentiment Intelligence*

**Question:** Is there news that changes the picture?

|  |  |
|---|---|
| Studies | Financial news, regulation, geopolitical risk, event-driven sentiment |
| Suggested sources | Bigdata.com; Exa |
| Delivers | Dated events, their source and their risk |
| BIS-04 formulas | Event study: surprise, abnormal return |
| Walkthrough rule | If the event score is above 0.3: bullish; the reverse is bearish |

## Department B: Crypto & Market Microstructure

### B04 Blockchain & On-Chain Analyst

*Blockchain, On-Chain & Supply-Demand Intelligence*

**Question:** Are coins moving to or from exchanges?

|  |  |
|---|---|
| Studies | Exchange flows, blockchain activity, supply dynamics, holder behavior |
| Suggested sources | Coin Metrics |
| Delivers | Exchange flows, activity and supply |
| BIS-04 formulas | F33-F35, F66-F70 |
| Walkthrough rule | If more than 1,000 BTC left exchanges: bullish; the reverse is bearish |

### B05 Futures & Options Analyst

*Futures, Options & Derivatives Intelligence*

**Question:** How are futures and options traders positioned?

|  |  |
|---|---|
| Studies | Open interest, funding, basis, implied volatility, skew, liquidations |
| Suggested sources | Deribit; OKX and Gate |
| Delivers | Open interest, funding, basis and skew |
| BIS-04 formulas | F40-F53 |
| Walkthrough rule | If basis is above 0.02% while open interest grows: bullish; the reverse is bearish |

### B06 Order Flow & Microstructure Analyst

*Order Flow, Liquidity & Market Microstructure Intelligence*

**Question:** Which side is stronger in the order book?

|  |  |
|---|---|
| Studies | Bookmap, taker trades, order-book depth, absorption, liquidity imbalance |
| Suggested sources | OKX and Gate; your Bookmap images |
| Delivers | Imbalance, absorption and taker flow |
| BIS-04 formulas | F26, F27, F54-F62 |
| Walkthrough rule | If order-book imbalance is above 0.2: bullish; the reverse is bearish |

## Department C: Quantitative & Technical Intelligence

### C07 Quantitative Finance Analyst

*Quantitative Finance, Statistics & Probability Intelligence*

**Question:** Is this move unusual, and in which regime?

|  |  |
|---|---|
| Studies | Statistical models, volatility, regimes, probability calibration, machine learning |
| Suggested sources | The quantitative engine |
| Delivers | Volatility, regime and model quality |
| BIS-04 formulas | F01-F22, F28-F32, F71-F87 |
| Walkthrough rule | If the 12-hour return Z-score is above 0.5: bullish; the reverse is bearish |

### C08 Multi-Timeframe Technical Analyst

*Multi-Timeframe Technical & Price-Action Intelligence*

**Question:** What is the price structure on each timeframe?

|  |  |
|---|---|
| Studies | Monthly to 15M price structure and technical invalidation |
| Suggested sources | TradingView |
| Delivers | Structure from monthly to 15M, and invalidation |
| BIS-04 formulas | F01-F07, F15-F19, F23-F27 |
| Walkthrough rule | If price is more than 0.2% above its 48-hour average: bullish; the reverse is bearish |

### C09 Volume Profile & Auction Market Analyst

*Volume Profile, Auction-Market & Market-Structure Intelligence*

**Question:** Where did the most trading happen?

|  |  |
|---|---|
| Studies | POC, value areas, VWAP, liquidity sweeps, order blocks, fair-value gaps |
| Suggested sources | TradingView |
| Delivers | POC, value area, VWAP and liquidity zones |
| BIS-04 formulas | F26, F27, F63-F65 |
| Walkthrough rule | If price is more than 0.1% above VWAP: bullish; the reverse is bearish |

Between them, the nine analysts use all 87 research formulas. The formula codes are listed in the [registry](12-formula-registry.md).

The walkthrough rules are simple placeholders that show how information moves. They are not trading signals. The question, sources and deliverables are suggestions based on each role in the specification.

---

[← 4. Quant engines](04-quant-engines.md) · **Source 5 of 15** · [6. Department managers →](06-department-managers.md)
