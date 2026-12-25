[← 7. CEO](07-ceo.md) · **Source 8 of 13** · [9. Reports →](09-reports.md)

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
| G06 | **Predictive Probability** | Is there a validated, calibrated model? | **Fail** | Build and validate a model on unseen data |
| G07 | **Technical Readiness** | Are entry, invalidation and targets in order? | Pass | Define the levels, or stand aside |
| G08 | **Executive Consistency** | Does the decision match the evidence? | Pass | Correct the report |

## The rule

```mermaid
flowchart LR
    A[Proposal] --> B{All eight pass?}
    B -->|Yes| C[Release BUY, SELL<br/>or STAND ASIDE]
    B -->|No| D[STAND ASIDE<br/>and state the reason]
```

## G06 depends on your policy

BIS-05 leaves one choice to the system owner:

| Policy | Without a validated probability model | Try it |
|---|---|---|
| Strict | G06 fails and the answer is STAND ASIDE | `python -m bis_walkthrough` |
| Flexible | G06 passes with limitations. A conditional BUY or SELL may be released, marked "probability not validated" | `python -m bis_walkthrough --policy qualitative` |

The walkthrough uses the strict policy unless told otherwise.

## Possible results

PASS, PASS WITH LIMITATIONS, FAIL, NOT EXECUTED or NOT APPLICABLE. A gate that was not run must never be shown as passed, and gate results are never averaged into one score.

---

[← 7. CEO](07-ceo.md) · **Source 8 of 13** · [9. Reports →](09-reports.md)
