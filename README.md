# New America — Open-Source Collaborative Legislative Workspace

> **Legislation-as-Code • Public Domain (`CC0 1.0`) • Everyone Has a Voice**  
> **Live Interactive Visualizer on America.co:** https://america.co/bills  
> **Standalone GitHub Pages Mirror:** https://theguysaccount.github.io/new-america/

**New America** is an open-source collaborative workspace for drafting, redlining, stress-testing, and publishing statutory-grade Federal and State discussion drafts—paired with machine-readable Open Books data schemas, balanced trade-off memoranda, automated CI validation, and open research on participatory civic governance.

Every bill lives in three synchronized surfaces generated from a single source of truth (`tools/bills_data.py` & `tools/state_bills_data.py`):
1. **No-Git Civic Web Hub (`https://theguysaccount.github.io/new-america/`):** Plain-English summaries, balanced trade-offs, live full-text statutory search, and a section-level Citizen Amendment Composer.
2. **Git-Diffable Markdown (`bills/` & `states/`):** Line-by-line version history for Pull Requests, Issues, and state-level forks.
3. **Congressional GPO-Style & State-Style Line-Numbered PDFs (`pdfs/` & `pdfs/states/`):** Print-ready bills paired with 1-page Non-Statutory Explanatory Memoranda.

---

## Federal Model Discussion Drafts (Unranked)

* **[Download Complete Federal Packet PDF (32 pp.)](pdfs/00-Complete-Model-Legislation-Packet.pdf)**

| Code | Bill Title | Core Statutory Focus | Read & Redline | GPO PDF |
|---|---|---|---|---|
| **Model Bill A** | **Congressional Financial Conflict Prevention Act** | Stock/derivative ban covering **Members & senior congressional staff** (`5 U.S.C. § 13103` GS-15 120% threshold + Chiefs of Staff / Staff Directors / Legislative Directors), tax-neutral `§ 1043` parity, non-waivable penalties, and **monthly Open Books API publication** (mirrorable by ACP’s Open Books site). | [Markdown](bills/01-congressional-financial-conflict-prevention-act.md) | [PDF (7 pp.)](pdfs/01-Congressional-Financial-Conflict-Prevention-Act.pdf) |
| **Model Bill B** | **Patient Price Clarity and Site-Neutral Outpatient Care Act** | Phased 4-year off-campus Medicare site-neutrality (`42 U.S.C. § 1395l(t)`) with 25%-savings Rural & Safety-Net Standby Fund, codified hospital price disclosure (`42 U.S.C. § 300gg-18(e)`), **prescription drug list price (WAC) vs. net price actually paid**, and a quarterly **Open Books Medicare Spending per Hospital** ledger. | [Markdown](bills/02-patient-price-clarity-and-site-neutral-outpatient-care-act.md) | [PDF (6 pp.)](pdfs/02-Patient-Price-Clarity-and-Site-Neutral-Outpatient-Care-Act.pdf) |
| **Model Bill C** | **Honest Upfront Pricing Act** | Leads with **residential rental housing fees** (*True Monthly All-In Housing Cost* + Lease Fee Summary), bans drip pricing (`15 U.S.C. §§ 45, 57a`), mandates a **separate pre-checkout "Government Taxes & Assessments" visibility line**, preserves genuine optional unbundling, and grants a 60-day cure period to small businesses & small landlords (<10 units). | [Markdown](bills/03-honest-upfront-pricing-act.md) | [PDF (6 pp.)](pdfs/03-Honest-Upfront-Pricing-Act.pdf) |
| **Model Bill D** | **Fair Access to Diagnostic and Repair Data Act** | Leads with **farmers’ agricultural machinery uptime** and **electronic waste reduction** alongside motor vehicles (`15 U.S.C. §§ 45, 2302(c)`), FRAND diagnostic/parts access via NIST-audited secure gateways, **no special manufacturer liability shield**, and operates strictly as a **Federal floor letting stronger state repair laws stand**. | [Markdown](bills/04-fair-access-to-diagnostic-and-repair-data-act.md) | [PDF (6 pp.)](pdfs/04-Fair-Access-to-Diagnostic-and-Repair-Data-Act.pdf) |
| **Model Bill E** | **Clean Infrastructure Permitting Capacity and Accountability Act** | Credits the **2023 Fiscal Responsibility Act** (`42 U.S.C. § 4336a(g)`) rather than restating existing 1-yr/2-yr clocks; narrows acceleration strictly to **clean energy, electric grid, clean water, broadband, and public transit (explicitly excluding fossil fuels and extractive mining)**; funds agency scientists + 20% Tribal/community grants; sets a **2-year** judicial review window; and **preserves full APA `§ 706(2)` vacatur power**. | [Markdown](bills/05-clean-infrastructure-permitting-capacity-and-accountability-act.md) | [PDF (6 pp.)](pdfs/05-Clean-Infrastructure-Permitting-Capacity-and-Accountability-Act.pdf) |

---

## State-Legislature Model Forks (`states/`)

State legislatures can enact high-impact reforms without waiting on federal filibusters.

* **[Download Complete State Model Packet PDF](pdfs/states/00-Complete-State-Model-Legislation-Packet.pdf)**

| Code | State Model Act | State Statutory Precedent & Focus | Read & Redline | PDF |
|---|---|---|---|---|
| **State Model 1** | **State Honest Rental Housing and Tax Visibility Act** | Upfront *True Monthly All-In Housing Cost*, 1-page Lease Fee Summary, portable 30-day tenant screening reports, fee-free rent payment, and standalone State & Local Tax Visibility line (State UDAP enforcement). | [Markdown](states/01-state-honest-rental-housing-and-tax-visibility-act.md) | [PDF](pdfs/states/01-State-Honest-Rental-Housing-and-Tax-Visibility-Act.pdf) |
| **State Model 2** | **State Farmers’ and E-Waste Right to Repair Act** | Builds on Colorado **HB23-1011** (agricultural equipment) and Oregon **SB 1596** (anti-parts-pairing ban) — on-farm diagnostics, e-waste reduction, no special OEM liability shield, State AG enforcement. | [Markdown](states/02-state-farmers-and-e-waste-right-to-repair-act.md) | [PDF](pdfs/states/02-State-Farmers-and-E-Waste-Right-to-Repair-Act.pdf) |
| **State Model 3** | **State Employee Site-Neutral and Open Books Health Act** | Uses State purchasing power (NASHP model, avoiding ERISA preemption) to enact site-neutral State Employee Health Plan outpatient rates, 25%-savings rural ER standby grants, 100% pass-through PBM drug net-price transparency, and a State Open Books hospital spending feed. | [Markdown](states/03-state-employee-site-neutral-and-open-books-health-act.md) | [PDF](pdfs/states/03-State-Employee-Site-Neutral-and-Open-Books-Health-Act.pdf) |

---

## Open Books Data Schemas & Research

* **[Open Books Integration Guide](open-books/README.md)** & **JSON Schemas (Draft 2020-12):**
  * [`schemas/open-books-congressional-holdings.schema.json`](schemas/open-books-congressional-holdings.schema.json) *(Model Bill A, Sec. 6 — Monthly Congressional & Senior Staff Ledger)*
  * [`schemas/open-books-drug-list-vs-net.schema.json`](schemas/open-books-drug-list-vs-net.schema.json) *(Model Bill B, Sec. 202 — Quarterly Drug List vs. Net Price Paid)*
  * [`schemas/open-books-hospital-medicare-spending.schema.json`](schemas/open-books-hospital-medicare-spending.schema.json) *(Model Bill B, Sec. 203 — Quarterly Per-Hospital Medicare Outlays)*
* **[Research: Autonomous Political Entities & Participatory Civic Infrastructure](research/autonomous-political-entities.md)** — Balanced review of DAOs, Network States, Audrey Tang & Glen Weyl’s *Plurality*, Taiwan’s **vTaiwan / Polis**, Barcelona’s **Decidim**, **Open Law DC**, Stanford’s **Deliberative Polling**, and the **Habermas Machine**, alongside empirical risks and anti-capture governance safeguards.
* **[Governance Charter](GOVERNANCE.md)** & **[Contributing Guide](CONTRIBUTING.md)** — 5-stage open drafting lifecycle, reasoning-over-brigading rules, and zero-Git participation guides.

---

## Automated CI & Local Build Pipeline

GitHub Actions workflow templates are included in [`ci-templates/legislative-ci.yml`](ci-templates/legislative-ci.yml) (validating statutory anchors, severability, mandatory Proponent + Critic balance, Markdown sync, Open Books JSON schemas, and static-site integrity) and [`ci-templates/deploy-pages.yml`](ci-templates/deploy-pages.yml) (move into `.github/workflows/` with a `workflow`-scoped token to enable automatic PR runs). The live Civic Web Hub at https://theguysaccount.github.io/new-america/ is published via the `gh-pages` branch.

```bash
# Regenerate all Markdown bills, GPO/State PDFs, and Packets (macOS)
swiftc -O tools/pdf_tool.swift -o tools/pdf_tool
python3 tools/build_bills.py

# Build the static Civic Web Hub (_site/) and run full validation
python3 tools/build_site.py
python3 tools/validate_repo.py
```

## License

* **Legislative texts, state forks, explanatory memoranda, schemas, and research:** [CC0 1.0 Universal (Public Domain)](LICENSE).
* **Build, validation, and static-site scripts (`tools/`):** [MIT License](LICENSE).
