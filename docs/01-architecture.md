[← Home](../README.md) · **Guide 1 of 8** · [2. Session workflow →](02-session-workflow.md)

# 1. Architecture

![Ten-layer architecture](images/01-architecture.svg)

**Source files:** [System layers](source/01-system-layers.md)

BIS is a one-way pipeline of ten layers. Each layer accepts a defined input, does one job and passes one result forward. In V1.0, [seven modules](modules/README.md) run these layers in three stages.

## The ten layers

| Layer | Takes in | Does | Passes on |
|---|---|---|---|
| **01 System Initialization** | `INITIALIZE BIS` | Loads configuration, registries, models and history. Tests which connectors respond now. | Session ID and live capability list |
| **02 User Research Ingestion** | Your PDFs, charts, Bookmap images, spreadsheets, news | Extracts values, timestamps and instruments. Makes no forecast. | A locked manual dataset |
| **03 Independent Research Engine** | Your authorization and the list of gaps | Calls only the connectors that are needed | An independent external dataset |
| **04 Data Engineering & Validation** | Both datasets | Cleans the data and applies 15 validation gates | One validated snapshot |
| **05 Quantitative Computing Engine** | The validated snapshot | Runs eight mathematical engines once | Q1, the validated numbers |
| **06 Nine Specialist Analysts** | The same snapshot, in isolated contexts | Each role studies its own field | Nine sealed reports |
| **07 Three Department Managers** | The three reports from one department | Checks evidence, maths, contradictions and double counting | Three reviews, combined into I1 |
| **08 CEO Decision Intelligence** | All nine reports and three reviews | Weighs evidence, regime and scenarios | A proposed decision |
| **09 Final Decision Validation** | The proposal and its evidence | Runs eight gates | D1: BUY, SELL or STAND ASIDE |
| **10 Report & Learning System** | The validated decision | Reports, archives and later scores the forecast | A six-page PDF and a performance record |

## How the layers fit the modules

![Seven modules in three stages](images/16-modules.svg)

## The four rules behind the design

1. **Bad data stops early.** Layer 04 comes before any analysis, so a stale price cannot shape an opinion.
2. **Compute once, share everywhere.** Analysts receive finished numbers, not raw feeds.
3. **Independence before agreement.** Analysts submit before they see anyone else's view.
4. **The decision engine cannot approve itself.** Layer 08 proposes and Layer 09 decides whether the proposal is released.

You stay in control throughout. Each stage starts only after you authorize it, and BIS does not size positions, calculate leverage or execute trades.

## Why compute once?

The specification gives this example:

| Approach | Data context for nine analysts |
|---|---:|
| Every analyst reads 62,468 raw tokens | 562,212 |
| Every analyst reads a 2,000-token package | 18,000 |
| Reduction | 96.8% |

This is an illustration, not a measurement. It covers data context only, and leaves out instructions, tool calls, computation and output.

---

[← Home](../README.md) · **Guide 1 of 8** · [2. Session workflow →](02-session-workflow.md)
