[← 7. Storage and learning](07-storage-and-learning.md) · **Guide 8 of 8** · [Roadmap →](../ROADMAP.md)

# 8. Design review

![Readiness of twelve components](images/08-readiness.svg)

This review compares the V1.0 modules with what is needed to run them. It is based on a full reading of BIS-01 to BIS-07.

## What V1.0 settled

| Earlier gap | V1.0 answer |
|---|---|
| No limits for old data | BIS-02 sets targets, such as 60 seconds for price and 30 for the order book |
| No source for ETF flows | BIS-02 names issuer and fund-flow publications, found through Exa. Structured access is still incomplete |
| No rule for weighing evidence | BIS-05 forbids invented weights. Evidence is reconciled in words until a model is validated |
| G06 blocked every decision | BIS-07: a missing model does not block a sound conditional call, unless the owner requires one |
| No order for Stage 03 | BIS-07 defines [23 steps](source/14-master-workflow.md), T00 to T22 |
| No plan for failures | BIS-07 sends each fault to [one module](source/15-recovery-and-states.md) and limits retries |
| Analysts could only say "neutral or mixed" | BIS-07 asks for SIDEWAYS or MIXED as separate answers |
| Unclear what "ambiguous" outcomes mean | BIS-03 defines them. They are never counted as wins |
| BTC/USD mixed with USDT | BIS-03 converts only with a real stablecoin rate |
| 80 instruments | Confirmed: all of Core 20 is inside [Master 60](source/02-instruments.md) |

## What needs fixing

### Important

**1. The same codes mean different things.** In a sealed record this could send someone to the wrong evidence.

| Code | Meaning 1 | Meaning 2 |
|---|---|---|
| A01 to A03 | Evidence families (BIS-01) | Analysts (BIS-04) |
| B04 to B06 | Evidence families (BIS-02) | Analysts (BIS-04) |
| D1 | The decision record (BIS-05) | The daily chart (BIS-06) |
| D01 to D10 | Sections of the decision record (BIS-05) | The ten report domains (BIS-06) |
| T01 to T15 | Computing tests (BIS-03) | Master steps T00 to T22 (BIS-07) |
| R01 | The first run of the day (BIS-01) | Readiness check 1 (BIS-07) |
| S05, M02 | Report sections (BIS-04) | Example analyst and manager reports (BIS-07) |

*Suggested fix:* give each type its own prefix, such as `EV-A01` for evidence, `SP-A01` for analysts, `DOM-01` for domains, `WF-01` for master steps and `RC-01` for readiness checks.

**2. Barrier distances are not set.** BIS-03 explains the triple-barrier method and offers four horizons. It does not say how far away the upper and lower barriers are, or which horizon comes first. Until both are set, forecasts cannot be scored and no probability can be validated.

**3. BIS-04 still uses its older direction scale.** Its six levels, from strong bullish to insufficient evidence, need a written conversion to the five answers in BIS-06 and BIS-07.

*Suggested fix:* strong and moderate bullish become BULLISH, the same for BEARISH, insufficient becomes UNAVAILABLE, and the analyst must choose SIDEWAYS or MIXED instead of "neutral or mixed".

### Smaller

**4. Gate results have two spellings.** BIS-03, BIS-04 and BIS-05 write "PASS WITH LIMITATIONS". BIS-06 and BIS-07 write "LIMITED".

**5. Formula numbers overlap.** Most executive formulas EX01 to EX20 repeat a research formula. The [registry](source/12-formula-registry.md) links each pair.

**6. Chart terms need exact rules.** Absorption, order blocks and liquidity sweeps are named as interpretations, but have no testable definition.

**7. Nine analysts are not nine votes.** They share data and may share one AI model, so their mistakes can match.

## Decisions for the system owner

| # | Decision | What the walkthrough assumes |
|---:|---|---|
| 1 | Must BUY and SELL wait for a validated probability? | No, as in BIS-07 |
| 2 | How far away are the barriers for each horizon? | Not set |
| 3 | Which prefix should each code family use? | V1.0 codes, unchanged |
| 4 | Which horizon comes first: 1, 4, 12 or 24 hours? | 24 hours |

## What was checked

| Claim | Result |
|---|---|
| 650 bid and 350 ask gives 0.300 | Correct |
| 87 research formulas, F01 to F87 | Confirmed in BIS-03 |
| 20 executive formulas, EX01 to EX20 | Confirmed in BIS-05 |
| 15 data gates, 15 + 15 tests, 8 + 8 gates | Confirmed in BIS-03 to BIS-06 |
| 23 workflow steps, T00 to T22 | Confirmed in BIS-07 |
| Every research formula has at least one analyst | Confirmed in BIS-04 |
| 32/32 synthetic indicator checks | Cannot be confirmed here; the results were not supplied |
| 12-page architecture PDF | Not supplied |

---

[← 7. Storage and learning](07-storage-and-learning.md) · **Guide 8 of 8** · [Roadmap →](../ROADMAP.md)
