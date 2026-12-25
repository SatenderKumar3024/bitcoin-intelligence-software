[← BIS-06](bis-06-visual-reporting.md) · **Module 7 of 7** · [All modules →](README.md)

# BIS-07: Authorization & Orchestration

**Runs Stage 03 in the right order and fixes only what needs fixing.**

|  |  |
|---|---|
| Stage | 03: Institutional Intelligence & Decision |
| Takes in | Your Stage 03 authorization, Repository A, Repository B and Q1 |
| Makes | **Q2, and control of the workflow** |

## What it does

1. Confirm Satender Kumar's authorization
2. Recover the evidence and refresh only what expired
3. Run BIS-04, then BIS-05, and seal I1 and D1
4. Review the market once more, then freeze Q2
5. Run BIS-06, check the report, deliver and archive it

## What it must never do

- Act as an extra analyst or change the CEO engine's decision
- Restart everything for one small error
- Change prices or conclusions after Q2 is frozen
- Execute a transaction

## How it is checked

Ten readiness checks come first. Then 23 steps, T00 to T22, run in order. No step may be skipped to save time.

## The 23 steps

![T00 to T22](../images/20-master-workflow.svg)

| Step | Module | What happens | Makes |
|---|---|---|---|
| **T00** | BIS-07 | Confirm that Satender Kumar authorized Stage 03, and for what scope |  |
| **T01** | BIS-07 | Find the active research run and the approved module versions |  |
| **T02** | BIS-07 | Open both repositories and the calculated snapshot |  |
| **T03** | BIS-07 | Check evidence, times and the ten readiness items |  |
| **T04** | BIS-02 | Fetch only decision-critical data that is out of date |  |
| **T05** | BIS-03 | Recalculate only the affected features | Q1 revision |
| **T06** | BIS-04 | Complete nine separate specialist assessments | 9 reports |
| **T07** | BIS-04 | Each manager reviews and challenges three reports | 3 reviews |
| **T08** | BIS-07 | Combine and seal the institutional intelligence | I1 |
| **T09** | BIS-05 | Weigh all the evidence and propose one decision |  |
| **T10** | BIS-05 | Check the recommendation, the price levels and the eight gates |  |
| **T11** | BIS-07 | Seal the executive decision record | D1 |
| **T12** | BIS-07 | Take one limited look at whether the decision still applies |  |
| **T13** | BIS-07 | If something material changed, redo only the affected work |  |
| **T14** | BIS-07 | Freeze the snapshot that the report must match | Q2 |
| **T15** | BIS-06 | Generate the six-page report from Q2 | PDF draft |
| **T16** | BIS-06 | Compare every repeated value across the six pages |  |
| **T17** | BIS-06 | Open the real file and look at each page |  |
| **T18** | BIS-06 | Correct layout problems without touching the decision |  |
| **T19** | BIS-06 | Apply the eight publication gates |  |
| **T20** | BIS-07 | Hand the verified report to Satender Kumar | Final PDF |
| **T21** | BIS-07 | Store the records that the owner has authorized | Archive |
| **T22** | BIS-07 | Record where the run ended, so it can be resumed |  |

## Ten checks before it starts

1. Stage 03 is authorized
2. The research run is identified
3. Repository A is accessible or classified
4. Repository B is accessible or classified
5. Q1 is accessible and applicable
6. Instrument and venue are verified
7. The research horizon is set
8. Material source limits are known
9. The required modules are available
10. Reporting capability is assessed

Each one is marked READY, LIMITED, UNAVAILABLE, NOT APPLICABLE or BLOCKED. A missing extra does not stop the work. A missing essential does.

## When something breaks

![Repair routes](../images/21-recovery.svg)

See [recovery and states](../source/15-recovery-and-states.md).

---

[← BIS-06](bis-06-visual-reporting.md) · **Module 7 of 7** · [All modules →](README.md)
