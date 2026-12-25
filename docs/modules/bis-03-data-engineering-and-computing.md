[← BIS-02](bis-02-independent-research.md) · **Module 3 of 7** · [BIS-04 →](bis-04-nine-analysts-and-three-managers.md)

# BIS-03: Data Engineering & Computing

**Checks all evidence and calculates every number once.**

|  |  |
|---|---|
| Stage | 02: Independent Research & Computing |
| Takes in | Repository A and Repository B |
| Makes | **Q1** |

## What it does

1. Pass evidence through 15 validation gates
2. Move it from Bronze to Silver to Gold
3. Calculate the formulas that apply
4. Test the results
5. Freeze Q1 as a fixed version

## What it must never do

- Turn missing data into zero
- Run a formula without its inputs
- Publish a probability from an untested model

## How it is checked

87 registered formulas and 15 computing tests. Each test must report its real result.

## The 15 validation gates

| Code | Gate | It rejects | In the walkthrough |
|---|---|---|---|
| V01 | Source traceability | A number nobody can trace | Yes |
| V02 | Instrument identity | The wrong ticker, or a price labelled as open interest | Yes |
| V03 | Schema integrity | Missing or malformed fields | Yes |
| V04 | Numerical validity | Impossible or implausible values | Yes |
| V05 | Unit compatibility | USD mixed with USDT, BTC or contracts | Yes |
| V06 | Time order | Published before it was observed | Yes |
| V07 | Research cutoff | Information from the future | Yes |
| V08 | Freshness | Old data treated as current | Yes |
| V09 | Historical coverage | Too little history for the calculation | Not yet |
| V10 | Missing data | Gaps hidden or turned into zero | Yes |
| V11 | Duplicates | One source counted twice | Yes |
| V12 | Cross-source agreement | Conflicts ignored or averaged away | Yes |
| V13 | Candle integrity | Unfinished candles used as finished | Yes |
| V14 | Quarantine list | Sources with known faults | Yes |
| V15 | Reproducible steps | Changes nobody can repeat | Not yet |

See also the [formula registry](../source/12-formula-registry.md).

---

[← BIS-02](bis-02-independent-research.md) · **Module 3 of 7** · [BIS-04 →](bis-04-nine-analysts-and-three-managers.md)
