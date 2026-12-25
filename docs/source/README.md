[← Home](../../README.md) · **Source index** · [1. System layers →](01-system-layers.md)

# Source files

This is the main file. It lists every part of BIS, with one sub-file for each part. Open them in order or go straight to what you need.

![File map](../images/10-file-map.svg)

| # | Sub-file | What it lists |
|---:|---|---|
| 1 | [System layers](01-system-layers.md) | 10 layers |
| 2 | [Instruments](02-instruments.md) | 80 instruments |
| 3 | [Integration groups](03-integration-groups.md) | 10 groups |
| 4 | [Quant engines](04-quant-engines.md) | 8 engines |
| 5 | [Specialist analysts](05-specialist-analysts.md) | 9 analysts |
| 6 | [Department managers](06-department-managers.md) | 3 managers |
| 7 | [CEO](07-ceo.md) | 1 owner, 1 engine |
| 8 | [Decision gates](08-decision-gates.md) | 8 gates |
| 9 | [Reports](09-reports.md) | 5 pages |
| 10 | [Formulas](10-formulas.md) | 20 formulas |

## Where the information comes from

| File | Purpose |
|---|---|
| [`config/system.json`](../../config/system.json) | Layers, commands, roles, engines, gates and statuses |
| [`config/instruments.json`](../../config/instruments.json) | The 80 instruments |
| [`bis_walkthrough/formulas.py`](../../bis_walkthrough/formulas.py) | The 20 formulas and their examples |
| [Original specification](original-specification.md) | The first design document, lightly edited |

These ten sub-files are generated from those sources by `python tools/build_visuals.py`. Edit the sources, not the sub-files.
