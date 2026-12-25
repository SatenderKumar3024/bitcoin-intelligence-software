[← 12. Formula registry](12-formula-registry.md) · **Source 13 of 15** · [14. Master workflow →](14-master-workflow.md)

# 13. Tests

![46 checks at four points](../images/19-tests.svg)

V1.0 defines 46 checks. They cover the calculations, the analysts, the decision and the finished PDF. The 15 data gates, V01 to V15, are listed separately in [BIS-03](../modules/bis-03-data-engineering-and-computing.md).

## BIS-03: 15 computing tests

T01 Schema, T02 Instrument, T03 Units, T04 Timestamps, T05 Missing data, T06 Formula accuracy, T07 Boundary conditions, T08 Aggregation, T09 Indicator reproducibility, T10 Closed candles, T11 Probability, T12 No future leakage, T13 Model validation, T14 Evidence dependency, T15 Snapshot.

## BIS-04: 15 analyst tests

AT01 Research run, AT02 Snapshot, AT03 Mandate, AT04 Isolation, AT05 Traceability, AT06 Mathematics, AT07 Probability, AT08 Dependency, AT09 Contradiction, AT10 Horizon, AT11 Department independence, AT12 Report, AT13 Human authority, AT14 Publication, AT15 Executive handoff.

## BIS-05: 8 decision gates

See [Decision gates](08-decision-gates.md).

## BIS-06: 8 publication gates

P01 Intelligence recovery, P02 Snapshot consistency, P03 Numerical accuracy, P04 Chart integrity, P05 Visual quality, P06 Report completeness, P07 Decision integrity, P08 File integrity.

## What has been run

| Item | State |
|---|---|
| Eight decision gates | Run in the walkthrough with made-up data |
| This repository's own automatic tests | Run on every update |
| T01 to T15, AT01 to AT15 and P01 to P08 on the real system | NOT EXECUTED |
| End-to-end integration test | Pending |
| Earlier audit of the Quant Terminal, 32 checks | Reported by the owner. The results are not in this repository |

---

[← 12. Formula registry](12-formula-registry.md) · **Source 13 of 15** · [14. Master workflow →](14-master-workflow.md)
