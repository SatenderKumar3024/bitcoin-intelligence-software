[← 7. CEO](07-ceo.md) · **Source 8 of 15** · [9. Reports →](09-reports.md)

# 8. Decision gates

![Eight decision gates](../images/06-gates.svg)

The gates run after the CEO engine proposes and before anything is released.

| Code | Gate | Question | Clean demo result | If it fails |
|---|---|---|---|---|
| G01 | **Evidence Integrity** | Are sources, instruments and units correct and traceable? | Pass | Correct the data and run the session again |
| G02 | **Temporal Integrity** | Is the data fresh, and known before the cutoff? | Pass | Refresh the data |
| G03 | **Mathematical Integrity** | Are the calculations verified? | Pass | Find the calculation error |
| G04 | **Institutional Independence** | Did analysts work apart, with no double counting? | Pass | Remove the duplicate or repeat the analysis |
| G05 | **Contradictions & Regime** | Are conflicts settled and does the regime fit? | Pass | Investigate which source is right |
| G06 | **Predictive Probability** | Is there a validated, calibrated model? | Limited | Show no probability, or stand aside if a model is required |
| G07 | **Technical Readiness** | Are entry, invalidation and targets in order? | Pass | Define the levels, or stand aside |
| G08 | **Executive Consistency** | Does the decision match the evidence? | Pass | Correct the report |

## The rule

```mermaid
flowchart LR
    A[Proposal] --> B{Any critical failure?}
    B -->|No| C[Release BUY, SELL<br/>or STAND ASIDE]
    B -->|Yes| D[STAND ASIDE<br/>and state the reason]
```

## G06 without a probability model

BIS-07 says a missing model must not block a sound conditional call by itself, unless the owner's approved policy requires one.

| Setting | G06 result | What may be released |
|---|---|---|
| V1.0 default | LIMITED | A conditional BUY or SELL marked "not validated", or STAND ASIDE |
| Owner requires a model | FAIL | STAND ASIDE |

No percentage is ever invented under either setting.

## Possible results

PASS, LIMITED, FAIL, NOT EXECUTED or NOT APPLICABLE. A gate that was not run must never be shown as passed, and gate results are never averaged into one score. BIS-05 writes "PASS WITH LIMITATIONS" where BIS-06 and BIS-07 write LIMITED. This repository uses LIMITED.

---

[← 7. CEO](07-ceo.md) · **Source 8 of 15** · [9. Reports →](09-reports.md)
