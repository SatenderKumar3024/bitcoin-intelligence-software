[← 8. Design review](docs/08-design-review.md) · **Roadmap** · [Home](README.md)

# Roadmap

The ten steps and their order come from the [original specification](docs/source/original-specification.md). The phases and the "Finished when" tests are suggestions added in this repository. No dates are set.

![BIS roadmap](docs/images/09-roadmap.svg)

## Planned versions

![Version history and plan](docs/images/18-history.svg)

| Version | Goal | Roadmap steps |
|---|---|---|
| V1.0.1 | Fix issues found in integration testing | 2, 3 |
| V1.1 | Persistent database and evidence management | 1, 4 |
| V1.2 | Historical forecasting and model validation | 5, 9 |
| V1.3 | Programmatic multi-agent orchestration | 6, 7, 8 |
| V1.4 | Automated PDF pipeline | After step 8 |
| V1.5 | Research dashboard and monitoring | 10 |
| V2.0 | Standalone research software | All steps complete |

The versions come from the V1.0 blueprint. Matching them to the ten steps is a suggestion.

## Phase 1: Foundation

| # | Step | Status | Finished when |
|---:|---|---|---|
| 1 | Connect and validate MotherDuck | Pending | A record written in one session is read back unchanged in a later one |
| 2 | Finalize indicator and registry checks | Partly built | The remaining Quant Terminal v1.1 checks pass, and the Pine Script and results are committed |
| 3 | Assemble the seven master modules | Done | All seven V1.0 modules are written. Their [code clashes](docs/08-design-review.md) move to V1.0.1 |

## Phase 2: Engine

| # | Step | Status | Finished when |
|---:|---|---|---|
| 4 | Implement connector routing | Designed | The router calls only needed sources and reports each unavailable one |
| 5 | Implement the quantitative engine | Pending | Each engine reproduces known answers, and the same input always gives the same output |

## Phase 3: Intelligence

| # | Step | Status | Finished when |
|---:|---|---|---|
| 6 | Configure nine specialist analysts | Designed | Logs prove that no analyst saw another's report before sealing its own |
| 7 | Configure three managers | Designed | Planted errors and contradictions are caught in review |
| 8 | Configure CEO intelligence | Designed | Probability shows "unavailable" whenever no calibrated model exists |

## Phase 4: Proof

| # | Step | Status | Finished when |
|---:|---|---|---|
| 9 | Validate historical forecasting | Pending | Walk-forward results on unseen data beat a simple baseline on Brier score and log loss |
| 10 | Begin controlled research sessions | Pending | Every forecast is archived before its outcome is known, then scored |

## Dependencies

```mermaid
flowchart LR
    S1[1 Database] --> S5[5 Quant engine]
    S2[2 Indicator checks] --> S5
    S3[3 Master modules] --> S4[4 Routing]
    S4 --> S5
    S5 --> S6[6 Analysts] --> S7[7 Managers] --> S8[8 CEO engine]
    S8 --> S9[9 Historical validation] --> S10[10 Live research]
```

Step 9 matters most. Until it succeeds, BIS cannot honestly publish a probability.

The [design review](docs/08-design-review.md) lists the decisions to settle before steps 4, 5 and 8.
