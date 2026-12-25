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
| 9 | [Reports](09-reports.md) | 6 pages |
| 10 | [Formulas](10-formulas.md) | 20 formulas, explained |
| 11 | [Evidence records](11-evidence-records.md) | 6 records |
| 12 | [Formula registry](12-formula-registry.md) | 87 research and 20 executive formulas |
| 13 | [Tests](13-tests.md) | 46 checks and gates |
| 14 | [Master workflow](14-master-workflow.md) | 23 steps, T00 to T22 |
| 15 | [Recovery and states](15-recovery-and-states.md) | 9 repair routes, 25 system states |

## Where the information comes from

| File | Purpose |
|---|---|
| [`config/system.json`](../../config/system.json) | Layers, commands, roles, engines, gates and statuses |
| [`config/instruments.json`](../../config/instruments.json) | The 80 instruments |
| [`bis_walkthrough/formulas.py`](../../bis_walkthrough/formulas.py) | The 20 formulas and their examples |
| [`config/modules.json`](../../config/modules.json) | Module summaries, data routes and test names |
| [`config/formula_registry.json`](../../config/formula_registry.json) | All 107 registered formulas |
| [`config/workflow.json`](../../config/workflow.json) | The 23 steps, repair routes and states |
| [Original specification](original-specification.md) | The design before V1.0, kept for history. Where it differs, V1.0 wins |

These 15 sub-files are generated from those sources by `python tools/build_visuals.py`. Edit the sources, not the sub-files.
