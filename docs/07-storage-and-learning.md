[← 6. Decision gates and report](06-decision-gates-and-report.md) · **Guide 7 of 8** · [8. Design review →](08-design-review.md)

# 7. Storage and learning

![Storage folders and the learning loop](images/07-learning.svg)

BIS should remember its work in files and a database, not in a chat conversation. This is the planned layout for research storage. It is separate from the folders in this repository.

| Folder | Holds |
|---|---|
| 00 System Configuration | Master instructions, architecture, routing |
| 01 TradingView Intelligence | Watchlists, Pine Script, capability registries |
| 02 MCP Capability Registry | Connector tests, permissions, limitations |
| 03 Raw Research Data | Original files and external evidence |
| 04 Validated Research Data | Normalized, approved observations |
| 05 Quantitative Intelligence | Models, calculations, results |
| 06 Nine Specialist Analysts | Sealed independent reports |
| 07 Three Department Managers | Department reviews |
| 08 CEO Decision Intelligence | Decision records |
| 09 Final Research Reports | Six-page PDFs |
| 10 Historical Performance | Forecast outcomes and calibration records |

| Technology | Job |
|---|---|
| MotherDuck | Proposed permanent database; not yet validated |
| DuckDB | Local SQL and quantitative analysis |
| Parquet | Compact market history |
| Python | Mathematics and statistics |
| Google Drive | Configuration and document backups |

## Six sealed records

![Evidence records](images/17-evidence-records.svg)

Work moves through [six records](source/11-evidence-records.md): Repository A, Repository B, Q1, I1, D1 and Q2.

## How BIS learns

```mermaid
flowchart LR
    A[Archive forecast] --> B[Wait for expiry]
    B --> C[Compare with outcome]
    C --> D[Update calibration record]
    D --> E{Better on<br/>unseen data?}
    E -->|Yes| F[Replace model]
    E -->|No| G[Keep current model]
```

Performance is measured with directional accuracy, balanced accuracy, Brier score, log loss, calibration, forecast coverage and results by market regime.

This is controlled improvement. BIS never rewrites itself automatically.

STAND ASIDE sessions should be archived too. Without them, a record can look accurate only because the difficult days are missing.

---

[← 6. Decision gates and report](06-decision-gates-and-report.md) · **Guide 7 of 8** · [8. Design review →](08-design-review.md)
