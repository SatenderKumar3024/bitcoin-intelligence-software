[← 13. Tests](13-tests.md) · **Source 14 of 15** · [15. Recovery and states →](15-recovery-and-states.md)

# 14. Master workflow

![The 23 steps, T00 to T22](../images/20-master-workflow.svg)

BIS-07 controls Stage 03. It is not an analyst or a manager, and it never changes the decision. It makes each module start in the right order with the right inputs.

## Prepare

Confirm permission and bring the evidence up to date.

| Step | Module | What happens | Makes |
|---|---|---|---|
| **T00** | BIS-07 | Confirm that Satender Kumar authorized Stage 03, and for what scope |  |
| **T01** | BIS-07 | Find the active research run and the approved module versions |  |
| **T02** | BIS-07 | Open both repositories and the calculated snapshot |  |
| **T03** | BIS-07 | Check evidence, times and the ten readiness items |  |
| **T04** | BIS-02 | Fetch only decision-critical data that is out of date |  |
| **T05** | BIS-03 | Recalculate only the affected features | **Q1 revision** |

## Analyze

Nine analysts, then three managers.

| Step | Module | What happens | Makes |
|---|---|---|---|
| **T06** | BIS-04 | Complete nine separate specialist assessments | **9 reports** |
| **T07** | BIS-04 | Each manager reviews and challenges three reports | **3 reviews** |
| **T08** | BIS-07 | Combine and seal the institutional intelligence | **I1** |

## Decide

Decide, look at the market once more, then freeze.

| Step | Module | What happens | Makes |
|---|---|---|---|
| **T09** | BIS-05 | Weigh all the evidence and propose one decision |  |
| **T10** | BIS-05 | Check the recommendation, the price levels and the eight gates |  |
| **T11** | BIS-07 | Seal the executive decision record | **D1** |
| **T12** | BIS-07 | Take one limited look at whether the decision still applies |  |
| **T13** | BIS-07 | If something material changed, redo only the affected work |  |
| **T14** | BIS-07 | Freeze the snapshot that the report must match | **Q2** |

## Publish

Build, inspect and deliver the report.

| Step | Module | What happens | Makes |
|---|---|---|---|
| **T15** | BIS-06 | Generate the six-page report from Q2 | **PDF draft** |
| **T16** | BIS-06 | Compare every repeated value across the six pages |  |
| **T17** | BIS-06 | Open the real file and look at each page |  |
| **T18** | BIS-06 | Correct layout problems without touching the decision |  |
| **T19** | BIS-06 | Apply the eight publication gates |  |
| **T20** | BIS-07 | Hand the verified report to Satender Kumar | **Final PDF** |

## Keep

Store the record for later scoring.

| Step | Module | What happens | Makes |
|---|---|---|---|
| **T21** | BIS-07 | Store the records that the owner has authorized | **Archive** |
| **T22** | BIS-07 | Record where the run ended, so it can be resumed |  |

## How the walkthrough follows it

| Walkthrough command | Steps |
|---|---|
| 7. Activate nine specialists | T06 |
| 8. Activate three managers | T07, T08 |
| 9. Activate CEO intelligence | T09 |
| 10. Validate final decision | T10 to T14, without the market review |
| 11. Generate six-page PDF | T15 to T20, page outline only |
| 12. Archive session | T21, T22 |

T00 to T05 recover and refresh stored data. The walkthrough has no stored data, so it does not simulate them. The full sequence has not yet been run on real data.

---

[← 13. Tests](13-tests.md) · **Source 14 of 15** · [15. Recovery and states →](15-recovery-and-states.md)
