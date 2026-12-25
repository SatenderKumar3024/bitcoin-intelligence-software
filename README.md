[![BIS V1.0 at a glance: 7 modules, 9 analysts, 3 managers, 80 instruments, 8 engines and a 6-page report](docs/images/00-dashboard.svg)](docs/01-architecture.md)

# Bitcoin Intelligence Software (BIS)

**V1.0 · By Satender Kumar, system owner and CEO**

BIS is a design for a Bitcoin research system. It checks raw market data, computes the numbers once, asks nine AI analysts for independent views, and releases a decision only if the evidence passes eight gates.

### [▶ Open the live dashboard](https://satenderkumar3024.github.io/bitcoin-intelligence-software/)

It opens in your browser. There is nothing to download.

**Read it here** · [See it in five pages](docs/visual-guide/README.md) · [Start with Guide 1](docs/01-architecture.md) · [Source files](docs/source/README.md) · [Roadmap](ROADMAP.md)

> **Current stage: V1.0 architecture.** The full system is not deployed. This repository holds the design, a sample report and a small offline walkthrough, all with made-up data. No trading accuracy has been established. This is research, not financial advice, and it does not place trades.

> **© 2026 Satender Kumar. All rights reserved.** This repository is for viewing. To download, copy or use any part of it, [ask first](#viewing-and-copyright).

## Seven modules, three stages

[![Seven modules in three stages, unlocked by the owner](docs/images/16-modules.svg)](docs/modules/README.md)

[Open the seven modules](docs/modules/README.md) to see what each one does, makes and must never do.

## Stage 03, step by step

[![The 23 master steps, T00 to T22](docs/images/20-master-workflow.svg)](docs/source/14-master-workflow.md)

Twenty-three steps take the evidence from your authorization to the finished report. If one part fails, [only that part is repaired](docs/source/15-recovery-and-states.md).

## What the final report looks like

BIS ends with a six-page PDF. This sample follows the real layout with made-up numbers.

| | | |
|---|---|---|
| [![Page 1](docs/sample-report/page-1.svg)](docs/sample-report/README.md) | [![Page 2](docs/sample-report/page-2.svg)](docs/sample-report/README.md) | [![Page 3](docs/sample-report/page-3.svg)](docs/sample-report/README.md) |
| [![Page 4](docs/sample-report/page-4.svg)](docs/sample-report/README.md) | [![Page 5](docs/sample-report/page-5.svg)](docs/sample-report/README.md) | [![Page 6](docs/sample-report/page-6.svg)](docs/sample-report/README.md) |

[Read the full-size pages](docs/sample-report/README.md).

## How it works, in five pages

[![Page 1: six jobs turn raw data into one careful answer](docs/visual-guide/page-1.svg)](docs/visual-guide/README.md)

| | |
|---|---|
| [![Page 2: one number's journey](docs/visual-guide/page-2.svg)](docs/visual-guide/README.md) | [![Page 3: inside the team](docs/visual-guide/page-3.svg)](docs/visual-guide/README.md) |
| [![Page 4: the eight gates](docs/visual-guide/page-4.svg)](docs/visual-guide/README.md) | [![Page 5: after the decision](docs/visual-guide/page-5.svg)](docs/visual-guide/README.md) |

[Open the full-size pages](docs/visual-guide/README.md).

## The whole system in one picture

![The complete BIS architecture, from the system owner through ten layers to the learning loop](docs/images/01-architecture.svg)

## Main file and sub-files

![File map from README to every sub-file](docs/images/10-file-map.svg)

The [source index](docs/source/README.md) is the main reference file. Its 15 sub-files list every part of BIS:

| # | Sub-file | What it lists |
|---:|---|---|
| 1 | [System layers](docs/source/01-system-layers.md) | All 10 layers, their input, work and output |
| 2 | [Instruments](docs/source/02-instruments.md) | All 80 symbols, with plain names |
| 3 | [Integration groups](docs/source/03-integration-groups.md) | 10 groups and the connection rules |
| 4 | [Quant engines](docs/source/04-quant-engines.md) | 8 engines and the formulas in each |
| 5 | [Specialist analysts](docs/source/05-specialist-analysts.md) | 9 roles, their question, sources and output |
| 6 | [Department managers](docs/source/06-department-managers.md) | 3 managers and how they decide |
| 7 | [CEO](docs/source/07-ceo.md) | Satender Kumar's authority and the CEO engine |
| 8 | [Decision gates](docs/source/08-decision-gates.md) | 8 gates, demo results and what to do on failure |
| 9 | [Reports](docs/source/09-reports.md) | The six report pages and their rules |
| 10 | [Formulas](docs/source/10-formulas.md) | 20 formulas with worked examples |
| 11 | [Evidence records](docs/source/11-evidence-records.md) | 6 sealed records, from research to report |
| 12 | [Formula registry](docs/source/12-formula-registry.md) | All 107 registered formulas |
| 13 | [Tests](docs/source/13-tests.md) | 46 checks, and which have been run |
| 14 | [Master workflow](docs/source/14-master-workflow.md) | 23 steps, T00 to T22 |
| 15 | [Recovery and states](docs/source/15-recovery-and-states.md) | 9 repair routes and 25 system states |

## Learn it in order

Open the guides from 1 to 8. Each has one main picture and a link to the next.

| | |
|---|---|
| **[1. Architecture](docs/01-architecture.md)**<br>What does each layer do?<br><br>[![Six jobs and their layers](docs/visual-guide/page-1.svg)](docs/01-architecture.md) | **[2. Session workflow](docs/02-session-workflow.md)**<br>What do I type, and in what order?<br><br>[![Twelve commands](docs/images/02-session.svg)](docs/02-session-workflow.md) |
| **[3. Data and connectors](docs/03-data-and-connectors.md)**<br>How is bad data stopped?<br><br>[![Fifteen data gates](docs/images/03-data.svg)](docs/03-data-and-connectors.md) | **[4. Quantitative engine](docs/04-quantitative-engine.md)**<br>Which formulas are used?<br><br>[![Eight engines](docs/images/04-engines.svg)](docs/04-quantitative-engine.md) |
| **[5. Analysts, managers and CEO](docs/05-analysts-managers-ceo.md)**<br>Who sees what?<br><br>[![Research organization](docs/images/05-organization.svg)](docs/05-analysts-managers-ceo.md) | **[6. Decision gates and report](docs/06-decision-gates-and-report.md)**<br>What can stop a decision?<br><br>[![Eight gates](docs/images/06-gates.svg)](docs/06-decision-gates-and-report.md) |
| **[7. Storage and learning](docs/07-storage-and-learning.md)**<br>How does it improve?<br><br>[![Learning loop](docs/images/07-learning.svg)](docs/07-storage-and-learning.md) | **[8. Design review](docs/08-design-review.md)**<br>What is missing?<br><br>[![Readiness board](docs/images/08-readiness.svg)](docs/08-design-review.md) |

## See it work in one minute

Open the [live dashboard](https://satenderkumar3024.github.io/bitcoin-intelligence-software/#session) and press **Play**. All twelve commands run in order, with made-up data.

Eight of the nine analysts say "bullish", and no gate fails. The answer is a **conditional BUY** marked "probability not validated", because no tested model exists. BIS never invents a percentage.

Then choose a problem and watch one gate stop the same proposal:

| Choose | What happens | Result |
|---|---|---|
| Clean data | All evidence is usable | Conditional BUY; G06 is LIMITED |
| Model required | The owner insists on a validated probability | G06 fails: STAND ASIDE |
| Old order book | The order book is three hours old | G02 fails: STAND ASIDE |
| Wrong metric | A price arrives in the open-interest field | G01 fails: STAND ASIDE |
| Prices disagree | Two spot prices differ by about 2% | G05 fails: STAND ASIDE |
| Pretend model | A test fixture supplies a probability | BUY, for demonstration only |

## From V0.1 to V2.0

[![Version history](docs/images/18-history.svg)](docs/development-history.md)

See the [changelog](CHANGELOG.md) for what is new in V1.0.

## Roadmap

[![Completed groundwork and the ten remaining steps](docs/images/09-roadmap.svg)](ROADMAP.md)

## What is real here and what is not

| Part | State |
|---|---|
| Architecture, roles, commands, gates | Designed and documented |
| TradingView watchlists | Complete; [all 80 instruments are listed](docs/source/02-instruments.md) |
| Connector audit | Reported complete in the specification; its results are not in this repository |
| Six-page report | Sample drawn from made-up data; the automatic report system is not built |
| Master modules | All seven written and summarized here; the full prompts are private |
| Stage 03 workflow | All 23 steps documented; not yet run on real data |
| Quant Terminal v1.1 (Pine Script) | Reported as 32/32 synthetic checks passed, final checks pending; its code is not in this repository |
| Walkthrough and dashboard | Working and tested, with synthetic data and placeholder analyst rules |
| Formulas | 26 of the 87 research formulas have tested code; GARCH and logistic regression still need settings fitted to real history |
| Live connectors, forecasting models, AI analysts, database | Not built |

## What is in each folder

| Path | Contents |
|---|---|
| `docs/` | Eight guides, the diagrams and the dashboard |
| `docs/visual-guide/` | The five-page visual guide |
| `docs/modules/` | The seven V1.0 modules, explained |
| `docs/sample-report/` | The six-page sample report |
| `docs/source/` | 15 reference files and the [original specification](docs/source/original-specification.md) |
| `config/system.json` | The one place where layers, commands, roles, gates and statuses are defined |
| `config/instruments.json` | The 80 instruments |
| `config/modules.json`, `config/formula_registry.json` | Module summaries and all registered formulas |
| `config/workflow.json` | The 23 steps, repair routes and states |
| `config/metrics.json` | Example data limits for the walkthrough |
| `bis_walkthrough/` | The offline walkthrough |
| `tools/` | Builds the diagrams and dashboard |
| `tests/` | Checks the maths, firewall, gates, command order, links and visuals |

## Viewing and copyright

**© 2026 Satender Kumar. All rights reserved.**

You are welcome to view everything here and to share a link. This is not open source. You need written permission before you download, copy, change, publish or use any part of it.

**To ask:** email [khushyanil@gmail.com](mailto:khushyanil@gmail.com?subject=BIS%20permission%20request) with your name, what you want to use, and why. No reply means no permission.

The full terms are in the [licence notice](LICENSE).
