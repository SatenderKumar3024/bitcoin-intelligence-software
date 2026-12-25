[![Bitcoin Intelligence Software at a glance: 10 layers, 80 instruments, 9 analysts, 8 gates. Today's answer is STAND ASIDE.](docs/images/00-dashboard.svg)](docs/01-architecture.md)

# Bitcoin Intelligence Software (BIS)

**By Satender Kumar, system owner and CEO**

BIS is a design for a Bitcoin research system. It checks raw market data, computes the numbers once, asks nine AI analysts for independent views, and releases a decision only if the evidence passes eight gates.

**[Get the interactive dashboard](https://github.com/SatenderKumar3024/bitcoin-intelligence-software/raw/refs/heads/main/docs/index.html)** · [See it in five pages](docs/visual-guide/README.md) · [Start with Guide 1](docs/01-architecture.md) · [Source files](docs/source/README.md) · [Roadmap](ROADMAP.md)

> **Current stage: architecture and early infrastructure.** The full system is not deployed. This repository holds the design and a small offline walkthrough that uses made-up data. No trading accuracy has been established. This is research software, not financial advice, and it does not place trades.

## How it works, in five pages

[![Page 1: six jobs turn raw data into one careful answer](docs/visual-guide/page-1.svg)](docs/visual-guide/README.md)

| | |
|---|---|
| [![Page 2: one number's journey](docs/visual-guide/page-2.svg)](docs/visual-guide/README.md) | [![Page 3: inside the team](docs/visual-guide/page-3.svg)](docs/visual-guide/README.md) |
| [![Page 4: the eight gates](docs/visual-guide/page-4.svg)](docs/visual-guide/README.md) | [![Page 5: after the decision](docs/visual-guide/page-5.svg)](docs/visual-guide/README.md) |

[Open the full-size pages](docs/visual-guide/README.md) or the [PDF](docs/visual-guide/BIS-Visual-Guide.pdf).

## The whole system in one picture

![The complete BIS architecture, from the system owner through ten layers to the learning loop](docs/images/01-architecture.svg)

## Main file and sub-files

![File map from README to every sub-file](docs/images/10-file-map.svg)

The [source index](docs/source/README.md) is the main reference file. Its ten sub-files list every part of BIS:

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
| 9 | [Reports](docs/source/09-reports.md) | The five report pages and their rules |
| 10 | [Formulas](docs/source/10-formulas.md) | 20 formulas with worked examples |

## Learn it in order

Open the guides from 1 to 8. Each has one main picture and a link to the next.

| | |
|---|---|
| **[1. Architecture](docs/01-architecture.md)**<br>What does each layer do?<br><br>[![Six jobs and their layers](docs/visual-guide/page-1.svg)](docs/01-architecture.md) | **[2. Session workflow](docs/02-session-workflow.md)**<br>What do I type, and in what order?<br><br>[![Twelve commands](docs/images/02-session.svg)](docs/02-session-workflow.md) |
| **[3. Data and connectors](docs/03-data-and-connectors.md)**<br>How is bad data stopped?<br><br>[![Nine data checks](docs/images/03-data.svg)](docs/03-data-and-connectors.md) | **[4. Quantitative engine](docs/04-quantitative-engine.md)**<br>Which formulas are used?<br><br>[![Eight engines](docs/images/04-engines.svg)](docs/04-quantitative-engine.md) |
| **[5. Analysts, managers and CEO](docs/05-analysts-managers-ceo.md)**<br>Who sees what?<br><br>[![Research organization](docs/images/05-organization.svg)](docs/05-analysts-managers-ceo.md) | **[6. Decision gates and report](docs/06-decision-gates-and-report.md)**<br>What can stop a decision?<br><br>[![Eight gates](docs/images/06-gates.svg)](docs/06-decision-gates-and-report.md) |
| **[7. Storage and learning](docs/07-storage-and-learning.md)**<br>How does it improve?<br><br>[![Learning loop](docs/images/07-learning.svg)](docs/07-storage-and-learning.md) | **[8. Design review](docs/08-design-review.md)**<br>What is missing?<br><br>[![Readiness board](docs/images/08-readiness.svg)](docs/08-design-review.md) |

## See it work in one minute

You need Python 3.10 or newer. There is nothing to install and no API key.

```sh
git clone https://github.com/SatenderKumar3024/bitcoin-intelligence-software.git
cd bitcoin-intelligence-software
python -m bis_walkthrough
```

All twelve commands run in order. Eight of the nine analysts say "bullish", and the system still answers **STAND ASIDE**. No calibrated probability model exists yet, so Gate 6 fails. BIS is built to behave this way.

Now break something on purpose:

| Add this to the command | What happens | What stops it |
|---|---|---|
| `--scenario stale` | The order book is three hours old | Gate 2 |
| `--scenario wrong-metric` | A price arrives in the open-interest field | Gate 1 |
| `--scenario conflict` | Two spot prices disagree by about 2% | Gate 5 |
| `--scenario calibrated-fixture` | A pretend model lets every gate pass | Nothing: it shows how a BUY would be released |

Gate 6 also fails in the first three. The [dashboard](https://github.com/SatenderKumar3024/bitcoin-intelligence-software/raw/refs/heads/main/docs/index.html) replays all five runs. Save the file, then open it in a browser. After cloning, it is at `docs/index.html`.

## Roadmap

[![Completed groundwork and the ten remaining steps](docs/images/09-roadmap.svg)](ROADMAP.md)

## What is real here and what is not

| Part | State |
|---|---|
| Architecture, roles, commands, gates | Designed and documented |
| TradingView watchlists | Complete; [all 80 instruments are listed](docs/source/02-instruments.md) |
| Connector audit | Reported complete in the specification; its results are not in this repository |
| Quant Terminal v1.1 (Pine Script) | Reported as 32/32 synthetic checks passed, final checks pending; its code is not in this repository |
| Walkthrough and dashboard | Working and tested, with synthetic data and placeholder analyst rules |
| 20 formulas | Working and tested; GARCH and logistic regression still need settings fitted to real history |
| Live connectors, forecasting models, AI analysts, PDF report, database | Not built |

## What is in each folder

| Path | Contents |
|---|---|
| `docs/` | Eight guides, the diagrams and the dashboard |
| `docs/visual-guide/` | The five-page visual guide and its PDF |
| `docs/source/` | Ten reference files and the [original specification](docs/source/original-specification.md) |
| `config/system.json` | The one place where layers, commands, roles, gates and statuses are defined |
| `config/instruments.json` | The 80 instruments |
| `config/metrics.json` | Example data limits for the walkthrough |
| `bis_walkthrough/` | The offline walkthrough |
| `tools/` | Builds the diagrams and dashboard |
| `tests/` | Checks the maths, firewall, gates, command order, links and visuals |

To change something, edit `config/system.json`, then run:

```sh
python tools/build_visuals.py
python -m unittest discover tests
```
