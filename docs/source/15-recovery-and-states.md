[← 14. Master workflow](14-master-workflow.md) · **Source 15 of 15** · [Source index →](README.md)

# 15. Recovery and states

![Nine repair routes, a retry limit and four kinds of change](../images/21-recovery.svg)

One small fault should never restart the whole system. BIS-07 sends it to the one module that can repair it.

## Nine repair routes

| What went wrong | Repair | Returns to |
|---|---|---|
| A source fails | Use an approved backup source | BIS-02 |
| A file cannot be read | Retry that extraction another way | Source module |
| A value fails validation | Quarantine or reconcile that value | BIS-03 |
| A calculation is wrong | Recalculate that feature | BIS-03 |
| An analyst report fails | Repeat that analyst's work | BIS-04 |
| A manager review fails | Redo that department's conclusion | BIS-04 |
| The decision is inconsistent | Return that part for correction | BIS-05 |
| A page is drawn wrongly | Redraw that page or chart | BIS-06 |
| Storage fails | Keep the file and disclose the limit | BIS-07 |

The last column follows each module's job in BIS-01 to BIS-07.

## When the market moves before publication

| Change | Meaning | Action |
|---|---|---|
| **Nonmaterial** | Nothing important changed | Keep the decision |
| **Material** | The view or plan may change | Redo the affected steps |
| **Invalidation** | A stated condition was broken | Withdraw or reassess the plan |
| **Unverifiable** | It cannot be confirmed | Record it; follow the policy |

BIS-07 sets no fixed percentage for a material change. It depends on the regime, the horizon and the plan.

## After Q2 is frozen

Nothing in the report may change: not the price, the analysts' views, the entry, the stop, the targets or the decision. A serious error goes back to its module, and a new Q2 version is made.

## The 25 system states

BIS always knows where it is. If it stops, it resumes from the last completed state.

| Stage | States |
|---|---|
| 01 | INITIALIZED, COLLECTING MANUAL RESEARCH, MANUAL INPUTS LOCKED |
| 02 | INDEPENDENT RESEARCH ACTIVE, DATA VALIDATION ACTIVE, QUANTITATIVE COMPUTING ACTIVE, Q1 READY, AWAITING FINAL AUTHORIZATION |
| 03 | STAGE 03 AUTHORIZED, REPOSITORY RECOVERY ACTIVE, TARGETED REFRESH ACTIVE, SPECIALIST INTELLIGENCE ACTIVE, DEPARTMENTAL REVIEW ACTIVE, I1 READY, CEO DECISION ACTIVE, D1 VALIDATED, FINAL MARKET REVIEW ACTIVE, Q2 FROZEN, PDF RENDERING ACTIVE, PUBLICATION VALIDATION ACTIVE, REPORT PUBLISHED, ARCHIVED |
| Any | PARTIAL, BLOCKED, FAILED |

PARTIAL and BLOCKED must name the part that is missing.

---

[← 14. Master workflow](14-master-workflow.md) · **Source 15 of 15** · [Source index →](README.md)
