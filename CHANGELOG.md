# Changelog

## V1.0: 25 December 2026

Architecture release. BIS is not production software, and no trading accuracy has been established.

### Added

- Seven master modules in three owner-controlled stages
- Repository A and Repository B, kept separate
- Six sealed records: Repository A, Repository B, Q1, I1, D1 and Q2
- 15 data validation gates and 46 further checks
- Registry of 87 research and 20 executive formulas
- Six-page report design, with a finished sample using made-up data
- Strict and flexible policies for G06

### Changed

- The report has six pages. The earlier design had five.
- The data firewall has 15 gates. The earlier design had nine checks.
- The eight decision gates have new names, G01 to G08.
- Analysts use the codes A01 to C09.
- Price and order-book limits are now 60 and 30 seconds.
- Z-score uses the sample standard deviation, and ATR uses Wilder smoothing, as BIS-03 defines them.

### Still pending

- End-to-end integration testing
- Permanent database
- Extended Pine Script repainting tests
- Proof of independent agent execution
- Historical forecasting and calibration

## Design milestones before V1.0

See the [development history](docs/development-history.md).
