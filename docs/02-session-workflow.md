[← 1. Architecture](01-architecture.md) · **Guide 2 of 8** · [3. Data and connectors →](03-data-and-connectors.md)

# 2. Session workflow

![Twelve commands in four stages](images/02-session.svg)

**Source files:** [System layers](source/01-system-layers.md) · [Master workflow](source/14-master-workflow.md) · [Recovery and states](source/15-recovery-and-states.md)

V1.0 has **three stages**, and only Satender Kumar can unlock each one. The walkthrough splits them into twelve small commands so that every step is visible. You can watch them on the [live dashboard](https://satenderkumar3024.github.io/bitcoin-intelligence-software/#session).

| Stage | Commands | What becomes possible |
|---|---|---|
| 01 Initialization & Manual Research | 1 to 3 | Your own research is stored in Repository A |
| 02 Independent Research & Computing | 4 to 6 | Outside research, validation and all calculations |
| 03 Institutional Intelligence & Decision | 7 to 12 | Analysts, managers, decision and report |

Text inside a file can never unlock a stage, even if it says "activate". 

## Inside Stage 03: 23 steps

![T00 to T22](images/20-master-workflow.svg)

BIS-07 runs [T00 to T22](source/14-master-workflow.md) in order. If something breaks, it [repairs only that part](source/15-recovery-and-states.md).

## The twelve commands

| # | Command | Layer | Result |
|---:|---|---:|---|
| 1 | `INITIALIZE BIS` | 01 | A new session with a list of working connectors |
| 2 | `INGEST PART N` | 02 | One part of your research is stored. Repeat as needed. |
| 3 | `LOCK MANUAL INPUTS` | 02 | Your dataset can no longer change |
| 4 | `ACTIVATE EXTERNAL RESEARCH` | 03 | You authorize outside data retrieval |
| 5 | `VALIDATE AND CONSOLIDATE` | 04 | The quality firewall runs |
| 6 | `RUN QUANTITATIVE ENGINE` | 05 | All numbers are computed |
| 7 | `ACTIVATE NINE SPECIALISTS` | 06 | Nine sealed reports |
| 8 | `ACTIVATE THREE MANAGERS` | 07 | Three department reviews |
| 9 | `ACTIVATE CEO INTELLIGENCE` | 08 | A proposed decision |
| 10 | `VALIDATE FINAL DECISION` | 09 | Eight gates run |
| 11 | `GENERATE SIX-PAGE PDF` | 10 | The final report |
| 12 | `ARCHIVE SESSION` | 10 | Research and forecast are preserved |

## Who does what

```mermaid
sequenceDiagram
    actor You
    participant Data as Layers 01-04
    participant Quant as Layer 05
    participant Team as Layers 06-08
    participant Gate as Layers 09-10
    You->>Data: INITIALIZE BIS
    loop Part 1 to Part N
        You->>Data: INGEST PART N
        Data-->>You: Stored, waiting
    end
    You->>Data: LOCK MANUAL INPUTS
    You->>Data: ACTIVATE EXTERNAL RESEARCH
    You->>Data: VALIDATE AND CONSOLIDATE
    Data->>Quant: Validated snapshot
    You->>Quant: RUN QUANTITATIVE ENGINE
    Quant->>Team: Feature packages
    You->>Team: ACTIVATE specialists, managers, CEO
    Team->>Gate: Proposed decision
    You->>Gate: VALIDATE FINAL DECISION
    Gate-->>You: BUY, SELL or STAND ASIDE
    You->>Gate: GENERATE PDF, then ARCHIVE
```

The walkthrough refuses commands that arrive out of order. For example, analysts cannot start before the data is validated.

## Daily and weekend research

Bitcoin trades all week. Most other markets do not.

| Data | At the weekend |
|---|---|
| Bitcoin spot and perpetual | Live |
| Crypto derivatives and options | Refresh weekend positioning |
| Order flow and depth | Refresh close to decision time |
| On-chain and stablecoin data | Latest provider publication |
| Macro and traditional markets | Latest valid close, or the reopened session |
| ETF flows | Latest published business day |
| Economic indicators | Latest official release |

**A Friday value must never appear as a live Saturday price.** The walkthrough takes place on a Saturday and labels its dollar-index input as a last close.

A weekend or holiday never forces STAND ASIDE by itself. Bitcoin is judged on its actual liquidity and data.

Times are stored in UTC. Reports show New York time first and Indian time second.

---

[← 1. Architecture](01-architecture.md) · **Guide 2 of 8** · [3. Data and connectors →](03-data-and-connectors.md)
