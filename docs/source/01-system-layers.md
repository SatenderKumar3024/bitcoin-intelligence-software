[← Source index](README.md) · **Source 1 of 15** · [2. Instruments →](02-instruments.md)

# 1. System layers

![Ten-layer architecture](../images/01-architecture.svg)

## Layer 01: System Initialization

**Status:** Designed · **Command:** `INITIALIZE BIS`

- **Takes in:** The INITIALIZE BIS command
- **Does:** Load configuration, source registries, permissions, models and history. Test which connectors respond now instead of assuming yesterday's access still works.
- **Passes on:** A session ID (BIS-YYYYMMDD-R01) and a live capability list

## Layer 02: User Research Ingestion

**Status:** Designed · **Command:** `INGEST PART N`, `LOCK MANUAL INPUTS`

- **Takes in:** Your own research, submitted as Part 1 to Part N
- **Does:** Extract observations, timestamps, instruments and values. Acknowledge each part and wait. No forecasting happens here.
- **Passes on:** Stored observations, then a locked manual dataset

## Layer 03: Independent Research Engine

**Status:** Designed · **Command:** `ACTIVATE EXTERNAL RESEARCH`

- **Takes in:** Your authorization, plus the list of missing, stale or conflicting items
- **Does:** A router calls only the connectors the research horizon needs.
- **Passes on:** An independent external dataset to compare with yours

## Layer 04: Data Engineering & Validation

**Status:** Designed · **Command:** `VALIDATE AND CONSOLIDATE`

- **Takes in:** Manual and external research
- **Does:** Move data from Bronze (raw) to Silver (validated) to Gold (analytical) and apply 15 validation gates.
- **Passes on:** One unified, validated snapshot. Missing data stays missing.

## Layer 05: Quantitative Computing Engine

**Status:** Pending · **Command:** `RUN QUANTITATIVE ENGINE`

- **Takes in:** The Gold dataset
- **Does:** Eight engines compute every number once, before any analyst starts.
- **Passes on:** Q1, the validated quantitative snapshot

## Layer 06: Nine Specialist Analysts

**Status:** Designed · **Command:** `ACTIVATE NINE SPECIALISTS`

- **Takes in:** The same validated snapshot, in nine isolated contexts
- **Does:** Each AI role analyses its own field without seeing another analyst's conclusion.
- **Passes on:** Nine sealed reports

## Layer 07: Three Department Managers

**Status:** Designed · **Command:** `ACTIVATE THREE MANAGERS`

- **Takes in:** Only the three reports from the manager's own department
- **Does:** Verify evidence and maths, investigate contradictions, and remove double-counted evidence. Opinions are not averaged.
- **Passes on:** Three sealed reviews, combined with the nine reports into I1

## Layer 08: CEO Decision Intelligence

**Status:** Designed · **Command:** `ACTIVATE CEO INTELLIGENCE`

- **Takes in:** All nine reports and all three management reports
- **Does:** Weight evidence quality, adjust for correlated signals, condition on regime, compare scenarios.
- **Passes on:** A proposed decision, with levels and scenarios

## Layer 09: Final Decision Validation

**Status:** Designed · **Command:** `VALIDATE FINAL DECISION`

- **Takes in:** The proposed decision and its supporting evidence
- **Does:** Run eight gates. A critical failure means stand aside or investigate.
- **Passes on:** D1, the sealed decision: BUY, SELL or STAND ASIDE

## Layer 10: Report & Learning System

**Status:** Designed · **Command:** `GENERATE SIX-PAGE PDF`, `ARCHIVE SESSION`

- **Takes in:** The validated decision
- **Does:** Produce the report, archive the session, then score the forecast after it expires.
- **Passes on:** A six-page PDF built from the frozen snapshot Q2, and a performance record

---

[← Source index](README.md) · **Source 1 of 15** · [2. Instruments →](02-instruments.md)
