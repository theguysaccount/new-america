# Open Books Open-Data Integration Guide

Transparency laws only empower citizens when public records are released in **machine-readable, open-license schemas** rather than scanned PDFs behind login gates.

To connect statutory drafting directly to verifiable public oversight—including independent civic portals such as **ACP’s Open Books site** and open Treasury/healthcare trackers—New America publishes canonical **JSON Schema (Draft 2020-12)** specifications alongside the bills that mandate them.

---

## Published Schemas (`schemas/`)

| Schema File | Statutory Authority | Cadence | What It Publishes |
|---|---|---|---|
| [`open-books-congressional-holdings.schema.json`](../schemas/open-books-congressional-holdings.schema.json) | Model Bill A, Sec. 6 | Monthly (within 15 days of month-end) | Holdings, blind-trust certifications, divestment/permitted trades, § 1043 rollovers, and non-waivable penalties for Members of Congress, covered senior congressional staff (`5 U.S.C. § 13103` GS-15 120% tier + Chiefs of Staff / Staff Directors / Legislative Directors), spouses, and dependents. |
| [`open-books-drug-list-vs-net.schema.json`](../schemas/open-books-drug-list-vs-net.schema.json) | Model Bill B, Sec. 202 & State Model 3, Sec. 3 | Quarterly | Side-by-side prescription drug Wholesale Acquisition Cost (WAC list price) vs. actual net price paid after manufacturer rebates, PBM spread pricing, and DIR concessions across Medicare Part B/D, commercial plans, and cash. |
| [`open-books-hospital-medicare-spending.schema.json`](../schemas/open-books-hospital-medicare-spending.schema.json) | Model Bill B, Sec. 203 & State Model 3, Sec. 4 | Quarterly | Per-hospital Medicare (or State Employee Health Plan / Medicaid) outlays by CMS CCN & health system, top DRG/APC benchmarks vs. medians, off-campus facility-fee share, transparency compliance, and nonprofit charity-care vs. tax-exemption comparisons. |

---

## Ingestion Principles for Civic Mirrors

All feeds mandated by these bills are designed around four non-negotiable open-data principles:

1. **Zero Gatekeeping:** Public-domain (`CC0 1.0`), no API keys, no paid tiers, no CAPTCHAs, and deterministic stable URLs.
2. **Schema Stability:** Under Model Bill B (`Sec. 201(b)`), federal regulators may not break machine-readable schemas more than once every 3 years—protecting both hospitals and independent civic mirrors from annual breakage.
3. **Strict Patient Privacy:** Healthcare net-price and hospital-spending records aggregate at the facility/plan/NDC level and contain zero individually identifiable patient health information (HIPAA compliant).
4. **Automated CI Validation:** Every schema in `schemas/` is continuously validated by `.github/workflows/legislative-ci.yml`.
