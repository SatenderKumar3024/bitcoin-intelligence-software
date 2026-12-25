[← 7. CEO](07-ceo.md) · **Source 8 of 10** · [9. Reports →](09-reports.md)

# 8. Decision gates

![Eight decision gates](../images/06-gates.svg)

The gates run after the CEO engine proposes and before anything is released.

| # | Gate | Question | Clean demo result | If it fails |
|---:|---|---|---|---|
| 1 | **Data Integrity** | Are the instruments, metrics and units correct? | Pass | Correct the data and run the session again |
| 2 | **Freshness** | Is the data current, or correctly labelled as a last observation? | Pass | Refresh the data |
| 3 | **Mathematical** | Are the calculations and model inputs verified? | Pass | Find the calculation error |
| 4 | **Independence** | Is the analyst evidence free of duplication and contamination? | Pass | Remove the duplicate or repeat the analysis |
| 5 | **Contradiction** | Are material conflicts resolved or disclosed? | Pass | Investigate which source is right |
| 6 | **Probability** | Is the forecast method validated and calibrated? | **Fail** | Build and validate a model on unseen data |
| 7 | **Technical** | Are entry, invalidation and target defined? | Pass | Define the levels, or stand aside |
| 8 | **Report Consistency** | Do the conclusions match the evidence? | Pass | Correct the report |

## The rule

```mermaid
flowchart LR
    A[Proposal] --> B{All eight pass?}
    B -->|Yes| C[Release BUY, SELL<br/>or STAND ASIDE]
    B -->|No| D[STAND ASIDE<br/>and state the reason]
```

The walkthrough treats every gate as critical. The specification does not say which gates are critical, so this is the strictest reading.

**Today:** Gate 6 fails in every honest run, because BIS has no calibrated model.

---

[← 7. CEO](07-ceo.md) · **Source 8 of 10** · [9. Reports →](09-reports.md)
