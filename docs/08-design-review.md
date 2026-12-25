[← 7. Storage and learning](07-storage-and-learning.md) · **Guide 8 of 8** · [Roadmap →](../ROADMAP.md)

# 8. Design review

![Readiness of twelve components](images/08-readiness.svg)

This review compares the [original specification](source/original-specification.md) with what is needed to build it.

## What is strong

- Validation comes before analysis, and missing data stays missing.
- The proposal and the final check are separate steps.
- Probability, evidence confidence and execution readiness are kept apart.
- The specification is open about what is not built.

## What was checked

| Claim | Result |
|---|---|
| Order-book example: 650 bid and 350 ask gives 0.300 | Correct |
| 62,468 tokens for nine analysts gives 562,212 | Correct |
| Reduction to 18,000 tokens is 96.8% | Correct as arithmetic; the 2,000-token package is an assumption |
| 10 layers, 12 commands, 9 analysts, 3 managers, 8 engines, 8 gates, 5 pages | Consistent throughout |
| 80 unique instruments from lists of 60, 20 and 20 | Confirmed from the [watchlists](source/02-instruments.md): all of Core 20 is inside Master 60 |
| 32/32 synthetic checks passed | Cannot be confirmed here; the code and results were not supplied |
| 20 sources evaluated, 10 selected | Cannot be confirmed here; the audit was not supplied |

## Gaps to close

### Important

**1. Gate 6 currently blocks every trade decision.**
It requires a validated, calibrated model, and none exists. If Gate 6 is critical, the only possible answer today is STAND ASIDE. That is a safe default, but the critical gates should be named.

**2. ETF flows have no named source.**
Analyst 2 depends on Bitcoin ETF flows, and none of the ten integration groups is assigned to them. The Macro 20 list includes the IBIT fund, but its price is not its inflows. Until a source is chosen, they must come from your manual inputs or be reported as missing.

**3. The forecast is not defined precisely enough to score.**
The upper barrier, lower barrier and expiry time have no values or formula. They must be fixed before a forecast is made, or accuracy cannot be measured.

**4. Evidence weighting has no formula.**
The CEO engine must weigh quality and adjust for correlated signals, but no method is given. Without one, two runs on the same data could disagree.

### Worth settling early

**5. Freshness has no limits.** "Reject stale observations" needs a maximum age for each metric. The values in `config/metrics.json` are examples only.

**6. Gate 8 runs before the report exists.** It checks the report in Layer 09, but the report is produced in Layer 10. The walkthrough solves this by checking a draft first.

**7. Several technical terms need exact rules.** Liquidity sweeps, order blocks, fair-value gaps and absorption can be read differently by two analysts. Each needs a testable definition.

**8. BTC/USD and USDT markets are different instruments.** The session instrument is BTC/USD, while many of the listed venues quote in USDT. Decide how to convert between them and when to flag a gap.

**9. Nine analysts may not mean nine independent opinions.** If all use the same AI model and snapshot, their errors will be related. Agreement between them should count for less than nine votes.

## Decisions for the system owner

| # | Decision | What the walkthrough assumes |
|---:|---|---|
| 1 | Which gates are critical? | All eight |
| 2 | Where do ETF flows come from? | Not included |
| 3 | What are the barriers and expiry for each horizon? | Not set |
| 4 | How is evidence weighted? | Two of three must agree, with none opposed |
| 5 | What is the maximum age for each metric? | Example values |

## Interpretations made in this repository

- Layer 10 combines the five-page report with the historical learning system, as the source diagram does.
- The Quantitative Computing Engine is marked "Pending" because the specification says "Not deployed".
- Layers 01 to 04 are marked "Designed" because the specification says the complete workflow is not deployed.
- The roadmap phases and acceptance tests are additions.

---

[← 7. Storage and learning](07-storage-and-learning.md) · **Guide 8 of 8** · [Roadmap →](../ROADMAP.md)
