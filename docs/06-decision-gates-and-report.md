[← 5. Analysts, managers and CEO](05-analysts-managers-ceo.md) · **Guide 6 of 8** · [7. Storage and learning →](07-storage-and-learning.md)

# 6. Decision gates and report

![Eight decision gates](images/06-gates.svg)

**Source files:** [Decision gates](source/08-decision-gates.md) · [Reports](source/09-reports.md)

BIS can return **STAND ASIDE** even when several analysts favour a direction.

| Gate | Question | Example of a failure |
|---:|---|---|
| 1. Data Integrity | Are instruments, metrics and units correct? | A price stored as open interest |
| 2. Freshness | Is data current or correctly labelled? | Friday's close shown as Saturday's price |
| 3. Mathematical | Are calculations and inputs verified? | A feature that cannot be recomputed |
| 4. Independence | Is evidence free of duplication and contamination? | One analyst saw another's report |
| 5. Contradiction | Are conflicts resolved or disclosed? | Two spot prices disagree without explanation |
| 6. Probability | Is the forecast method validated and calibrated? | No calibrated model exists |
| 7. Technical | Are entry, invalidation and target defined? | No invalidation level |
| 8. Report Consistency | Do conclusions match the evidence? | The report omits missing data |

The specification says a "critical" gate failure stops the decision, but does not name the critical gates. The walkthrough treats **all eight as critical**. Under that reading, BIS cannot release BUY or SELL until a calibrated model exists.

## The five-page report

| Page | Title | Contents |
|---:|---|---|
| 1 | CEO Executive Intelligence | Market overview, reference price, session identity, data coverage, regime |
| 2 | Global Macro & Capital | Analysts 1-3 and Manager A |
| 3 | Crypto & Derivatives | Analysts 4-6 and Manager B |
| 4 | Quantitative & Technical | Analysts 7-9 and Manager C |
| 5 | CEO Final Decision | Decision, entry, invalidation, targets, scenarios and evidence |

Page 5 gives conditional levels: what must happen before a setup is valid, and what would prove it wrong. Probability appears only when it has been validated.

**Outside the scope of BIS:** FTMO account calculations, position sizing, leverage and automated trade execution.

---

[← 5. Analysts, managers and CEO](05-analysts-managers-ceo.md) · **Guide 6 of 8** · [7. Storage and learning →](07-storage-and-learning.md)
