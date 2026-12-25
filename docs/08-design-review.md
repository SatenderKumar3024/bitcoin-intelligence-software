[← 7. Storage and learning](07-storage-and-learning.md) · **Guide 8 of 8** · [Roadmap →](../ROADMAP.md)

# 8. Design review

![Readiness of twelve components](images/08-readiness.svg)

This review compares the V1.0 modules with what is needed to run them. It is based on BIS-01 to BIS-06, with a focus on their rules, formulas, gates and handoffs. BIS-07 has not been supplied.

## What V1.0 settled

| Earlier gap | V1.0 answer |
|---|---|
| No limits for old data | BIS-02 sets targets, such as 60 seconds for price and 30 for the order book |
| No source for ETF flows | BIS-02 names issuer and fund-flow publications, found through Exa. Structured access is still incomplete |
| No rule for weighing evidence | BIS-05 forbids invented weights. Evidence is reconciled in words until a model is validated |
| G06 blocked every decision | BIS-05 leaves this to the owner's policy |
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
| T01 to T15 | Computing tests (BIS-03) | Workflow steps T00 to T22 (blueprint) |

*Suggested fix:* give each type its own prefix, such as `EV-A01` for evidence, `SP-A01` for analysts, `DOM-01` for domains and `WF-01` for workflow steps.

**2. Analyst views do not fit the report.** BIS-04 has one class called "neutral or mixed". BIS-06 needs SIDEWAYS and MIXED as separate answers. BIS-06 cannot tell which one the analyst meant.

*Suggested fix:* split the BIS-04 class in two.

**3. BIS-07 is missing here.** It controls Stage 03 and creates Q2. Without it, the 23 workflow steps cannot be checked.

**4. Barrier distances are not set.** BIS-03 explains the triple-barrier method and offers four horizons. It does not say how far away the upper and lower barriers are, so forecasts still cannot be scored.

### Smaller

**5. Gate results have two spellings.** BIS-05 writes "PASS WITH LIMITATIONS" and BIS-06 writes "LIMITED".

**6. Formula numbers overlap.** Most executive formulas EX01 to EX20 repeat a research formula. The [registry](source/12-formula-registry.md) links each pair.

**7. Chart terms need exact rules.** Absorption, order blocks and liquidity sweeps are named as interpretations, but have no testable definition.

**8. Nine analysts are not nine votes.** They share data and may share one AI model, so their mistakes can match.

## Decisions for the system owner

| # | Decision | What the walkthrough assumes |
|---:|---|---|
| 1 | G06 policy: strict or flexible? | Strict |
| 2 | How far away are the barriers for each horizon? | Not set |
| 3 | Which prefix should each code family use? | V1.0 codes, unchanged |
| 4 | Should the full master prompts be public? | Summaries only |

## What was checked

| Claim | Result |
|---|---|
| 650 bid and 350 ask gives 0.300 | Correct |
| 87 research formulas, F01 to F87 | Confirmed in BIS-03 |
| 20 executive formulas, EX01 to EX20 | Confirmed in BIS-05 |
| 15 data gates, 15 + 15 tests, 8 + 8 gates | Confirmed in BIS-03 to BIS-06 |
| 23 workflow steps | Cannot be confirmed without BIS-07 |
| 32/32 synthetic indicator checks | Cannot be confirmed here; the results were not supplied |
| 12-page architecture PDF | Not supplied |

---

[← 7. Storage and learning](07-storage-and-learning.md) · **Guide 8 of 8** · [Roadmap →](../ROADMAP.md)
