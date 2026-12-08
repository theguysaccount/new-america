# New America — Open-Source Collaborative Legislative Workspace

> **Legislation-as-Code • Public Domain (`CC0 1.0`) • Everyone Has a Voice**

**New America** is an open-source collaborative workspace for drafting, redlining, stress-testing, and publishing statutory-grade Federal and State discussion drafts—paired with transparent trade-off memoranda and open research on participatory civic governance.

Every bill in this repository lives in two synchronized formats generated from a single source of truth (`tools/bills_data.py`):
1. **Git-diffable Markdown (`bills/`)** so any citizen, farmer, renter, lawyer, clinician, or policy researcher can inspect line-by-line history and submit amendments via Pull Requests or Issues.
2. **Congressional GPO-style Line-Numbered PDFs (`pdfs/`)** ready to print, distribute at town halls, or hand directly to state and federal legislative offices—each paired with a 1-page balanced **Non-Statutory Explanatory Memorandum**.

---

## Complete Packet & Model Discussion Drafts (Unranked)

* **[Download Complete 32-Page Packet (PDF)](pdfs/00-Complete-Model-Legislation-Packet.pdf)** — Cover, Table of Contents, all five finalized bills, and all five Explanatory Memoranda.

| Code | Bill Title | Core Statutory Focus | Read & Redline | GPO PDF |
|---|---|---|---|---|
| **Model Bill A** | **Congressional Financial Conflict Prevention Act** | Individual stock/derivative ban covering **Members & senior congressional staff** (`5 U.S.C. § 13103` GS-15 120% threshold + Chiefs of Staff / Staff Directors / Legislative Directors), tax-neutral § 1043 parity, non-waivable penalties, and **monthly open-data holdings/trades publication** for Open Books civic mirrors (including ACP’s Open Books site). | [Markdown](bills/01-congressional-financial-conflict-prevention-act.md) | [PDF (7 pp.)](pdfs/01-Congressional-Financial-Conflict-Prevention-Act.pdf) |
| **Model Bill B** | **Patient Price Clarity and Site-Neutral Outpatient Care Act** | Phased 4-year off-campus Medicare site-neutrality (`42 U.S.C. § 1395l(t)`) with 25%-savings Rural & Safety-Net Standby Fund, codified hospital price disclosure (`42 U.S.C. § 300gg-18(e)`), **prescription drug list price (WAC) vs. net price actually paid**, and a quarterly **Open Books Medicare Spending per Hospital** public ledger. | [Markdown](bills/02-patient-price-clarity-and-site-neutral-outpatient-care-act.md) | [PDF (6 pp.)](pdfs/02-Patient-Price-Clarity-and-Site-Neutral-Outpatient-Care-Act.pdf) |
| **Model Bill C** | **Honest Upfront Pricing Act** | Leads with **residential rental housing fees** (*True Monthly All-In Housing Cost* + Lease Fee Summary), bans drip pricing across retail/lodging/ticketing/telecom (`15 U.S.C. §§ 45, 57a`), mandates a **separate pre-checkout "Government Taxes & Assessments" visibility line**, preserves genuine optional unbundling, and grants a 60-day cure period to small businesses & small landlords (<10 units). | [Markdown](bills/03-honest-upfront-pricing-act.md) | [PDF (6 pp.)](pdfs/03-Honest-Upfront-Pricing-Act.pdf) |
| **Model Bill D** | **Fair Access to Diagnostic and Repair Data Act** | Leads with **farmers’ agricultural machinery uptime** and **electronic waste reduction** alongside motor vehicles (`15 U.S.C. §§ 45, 2302(c)`), FRAND diagnostic/parts access via NIST-audited secure gateways, **no special manufacturer liability shield** (existing tort law preserved), and operates strictly as a **Federal floor letting stronger state repair laws stand**. | [Markdown](bills/04-fair-access-to-diagnostic-and-repair-data-act.md) | [PDF (6 pp.)](pdfs/04-Fair-Access-to-Diagnostic-and-Repair-Data-Act.pdf) |
| **Model Bill E** | **Clean Infrastructure Permitting Capacity and Accountability Act** | Credits the **2023 Fiscal Responsibility Act** (`42 U.S.C. § 4336a(g)`) rather than restating existing 1-yr/2-yr clocks; narrows acceleration strictly to **clean energy, electric grid, clean water, broadband, and public transit (explicitly excluding fossil fuels and extractive mining)**; funds agency scientists + 20% Tribal/community grants; sets a **2-year** judicial review window (vs. 6-yr default); and **preserves full APA § 706(2) judicial vacatur power**. | [Markdown](bills/05-clean-infrastructure-permitting-capacity-and-accountability-act.md) | [PDF (6 pp.)](pdfs/05-Clean-Infrastructure-Permitting-Capacity-and-Accountability-Act.pdf) |

---

## Research: Autonomous Political Entities & Participatory Democracy

* **[Autonomous Political Entities & Participatory Civic Infrastructure](research/autonomous-political-entities.md)** — A source-grounded, balanced research synthesis examining DAOs, Network States, Audrey Tang & Glen Weyl’s *Plurality*, Taiwan’s **vTaiwan / Polis** bridging algorithms, Barcelona’s **Decidim**, **Open Law DC**, Stanford’s **Deliberative Polling**, and AI consensus mediation (**Habermas Machine**)—alongside empirical risks including token plutocracy, Sybil manipulation, algorithmic bias, and enclave fragmentation.

---

## How This Workspace Gives Everyone a Voice

Rather than functioning as a closed think tank or a token-weighted DAO, **New America** combines **Git-based Legislation-as-Code** with bridging-consensus governance (detailed in [GOVERNANCE.md](GOVERNANCE.md)):

1. **Zero-Gate Participation:** Anyone can open a structured [New Bill Proposal](.github/ISSUE_TEMPLATE/propose-new-bill.yml), propose a line-level [Amendment](.github/ISSUE_TEMPLATE/amend-existing-bill.yml), or run an adversarial [Trade-Off & Risk Review](.github/ISSUE_TEMPLATE/flag-tradeoff-or-risk.yml) with zero coding required.
2. **Mandatory Trade-Off Steel-Manning:** Every Pull Request requires verifying existing statutory law and documenting the strongest credible objections alongside the benefits—preventing echo-chamber drift and lobbying stealth.
3. **Bridging Over Brigading:** Proposals advance on unique substantive arguments and cross-stakeholder durability rather than raw reaction counts or financial influence.
4. **Forkable by States & Cities:** Any state legislature, city council, or ballot coalition can fork a bill into a local statute without copyright barriers (`CC0 1.0`).
5. **Open Books Telemetry Loop:** Transparency sections across the portfolio mandate open public-domain CSV/JSON feeds compatible with independent civic trackers (such as ACP’s Open Books site), connecting open-source lawmaking directly to verifiable public oversight.

---

## Regenerating Markdown & PDFs Locally

```bash
# 1. Compile the native macOS PDFKit helper (macOS)
swiftc -O tools/pdf_tool.swift -o tools/pdf_tool

# 2. Build all Markdown bills, GPO-style PDFs, and the combined 32-page packet
python3 tools/build_bills.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full amendment workflow and [GOVERNANCE.md](GOVERNANCE.md) for our decision-making charter.

## License

* **Legislative texts, explanatory memoranda, and research (`bills/`, `pdfs/`, `research/`):** [CC0 1.0 Universal (Public Domain)](LICENSE).
* **Build and PDF generation scripts (`tools/build_bills.py`, `tools/pdf_tool.swift`):** [MIT License](LICENSE).
