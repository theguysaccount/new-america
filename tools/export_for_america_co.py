#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exports canonical New America legislative data, Open Books JSON schemas, PDFs,
and bespoke 1200x630 Open Graph artwork into /Users/jackjay/.gemini/antigravity/scratch/america-co.
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

NEW_AMERICA = Path("/Users/jackjay/.gemini/antigravity/scratch/new-america")
AMERICA_CO = Path("/Users/jackjay/.gemini/antigravity/scratch/america-co")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

sys.path.insert(0, str(NEW_AMERICA / "tools"))
from bills_data import BILLS
from state_bills_data import STATE_BILLS

BLUEPRINTS = {
    "01-congressional-financial-conflict-prevention-act": {
        "anchor_id": "bill-a",
        "fork_id": None,
        "schemas": ["open-books-congressional-holdings.schema.json"],
        "pages": 7,
        "flow": [
            ("Bottleneck", "Post-hoc PDF disclosures & waivable STOCK Act fines leave Members and senior staff trading individual stocks."),
            ("Statutory Hook", "5 U.S.C. Ch. 131 (§§ 13101, 13103 GS-15 120% tier) + 26 U.S.C. § 1043 rollover parity."),
            ("Mechanism", "Immediate trading ban + 180/90-day divestment or blind trust for Members, senior staff, spouses & dependents."),
            ("Guardrails", "Tax-neutral § 1043 rollover, broad ETF/Treasury safe harbor, pre-existing small business & recusal-gated spousal equity."),
            ("Open Books Output", "Monthly public-domain JSON/CSV holdings & trades API (mirrorable by ACP Open Books) + non-waivable 10%/100% penalties."),
        ],
    },
    "02-patient-price-clarity-and-site-neutral-outpatient-care-act": {
        "anchor_id": "bill-b",
        "fork_id": "state-3",
        "schemas": ["open-books-drug-list-vs-net.schema.json", "open-books-hospital-medicare-spending.schema.json"],
        "pages": 6,
        "flow": [
            ("Bottleneck", "Off-campus hospital clinics bill higher Medicare facility fees, drug rebates hide net prices, and per-hospital outlays lack a public ledger."),
            ("Statutory Hook", "Social Security Act § 1833(t) (42 U.S.C. § 1395l(t)) & PHS Act § 2718(e) (42 U.S.C. § 300gg-18(e))."),
            ("Mechanism", "4-year site-neutral phase-in, unique off-campus NPIs, codified hospital pricing, and quarterly drug list-vs-net price disclosure."),
            ("Guardrails", "Rural/safety-net exemptions + 25%-savings Emergency Standby Fund; 3-year CMS schema freeze; strict HIPAA aggregation."),
            ("Open Books Output", "Quarterly per-hospital Medicare outlays & drug net-price public APIs + debt-collection bar on unposted shoppable prices."),
        ],
    },
    "03-honest-upfront-pricing-act": {
        "anchor_id": "bill-c",
        "fork_id": "state-1",
        "schemas": [],
        "pages": 6,
        "flow": [
            ("Bottleneck", "Mandatory rental housing fees and checkout drip fees distort comparison shopping while government taxes blend into private surcharges."),
            ("Statutory Hook", "FTC Act §§ 5 & 18 (15 U.S.C. §§ 45, 57a) + Federal floor preserving stronger State tenant laws."),
            ("Mechanism", "True Monthly All-In Housing Cost upfront, 1-page Lease Fee Summary, all-in retail pricing & standalone pre-checkout tax line."),
            ("Guardrails", "Protects genuine optional unbundling, DOT/FCC safe harbor, and 60-day cure period for small businesses & landlords (<10 units)."),
            ("Enforcement", "FTC civil penalties & consumer redress + concurrent State Attorney General enforcement."),
        ],
    },
    "04-fair-access-to-diagnostic-and-repair-data-act": {
        "anchor_id": "bill-d",
        "fork_id": "state-2",
        "schemas": [],
        "pages": 6,
        "flow": [
            ("Bottleneck", "Software locks and parts pairing stall farm harvests, force dealer towing, and drive millions of tons of preventable electronic waste."),
            ("Statutory Hook", "FTC Act § 5 (15 U.S.C. § 45) & Magnuson-Moss § 102(c) (15 U.S.C. § 2302(c)) as a nationwide Federal floor."),
            ("Mechanism", "FRAND access to parts, free digital manuals, on-farm/wireless diagnostics, and a ban on anti-competitive parts-pairing locks."),
            ("Guardrails", "Protects source code, NIST-audited secure gateways, Clean Air Act emissions; NO special OEM liability shield; stronger State laws stand."),
            ("Enforcement", "FTC + State AG enforcement guided by a joint FTC–NIST–USDA–DOT Technical Advisory Committee."),
        ],
    },
    "05-clean-infrastructure-permitting-capacity-and-accountability-act": {
        "anchor_id": "bill-e",
        "fork_id": None,
        "schemas": [],
        "pages": 6,
        "flow": [
            ("Bottleneck", "2023 statutory NEPA deadlines already exist, but under-staffed offices & fragmented baseline data still slow clean grid and water builds."),
            ("Statutory Hook", "Builds on 2023 Fiscal Responsibility Act (42 U.S.C. § 4336a(g)); preserves APA § 706(2) vacatur; moderates 28 U.S.C. § 2401(a)."),
            ("Mechanism", "Clean-only priority queues (grid, clean energy, water, broadband, transit) + fee-funded scientific staffing & shared GIS baselines."),
            ("Guardrails", "Excludes fossil fuels & extractive mining; 20% Tribal/frontline grants; preserves Clean Air/Water/ESA & full judicial vacatur."),
            ("Accountability", "Balanced 2-year judicial filing window (vs. 6-yr default, with tolling) + 3-year GAO performance & compliance audit."),
        ],
    },
    "01-state-honest-rental-housing-and-tax-visibility-act": {
        "anchor_id": "state-1",
        "fork_id": "bill-c",
        "schemas": [],
        "pages": 4,
        "flow": [
            ("Bottleneck", "State renters face hidden monthly junk fees and repeat screening charges without waiting on federal legislation."),
            ("Statutory Hook", "State UDAP Consumer Protection Statute & State Residential Landlord–Tenant Code."),
            ("Mechanism", "True Monthly All-In Housing Cost upfront, 1-page Lease Fee Summary, 30-day portable screening reports & standalone State/Local tax line."),
            ("Guardrails", "Preserves optional unbundling (parking/storage), 60-day small-landlord (<10 units) cure period, and stronger municipal rules."),
            ("Enforcement", "State Attorney General UDAP enforcement with immediate local adoption readiness."),
        ],
    },
    "02-state-farmers-and-e-waste-right-to-repair-act": {
        "anchor_id": "state-2",
        "fork_id": "bill-d",
        "schemas": [],
        "pages": 4,
        "flow": [
            ("Bottleneck", "Farmers and consumers lose time and devices to dealer-locked diagnostics and software parts pairing."),
            ("Statutory Hook", "State Consumer Protection / UDAP Act (modeled on Colorado HB23-1011 & Oregon SB 1596)."),
            ("Mechanism", "On-farm diagnostic parity, free digital repair docs, and a direct prohibition on anti-competitive parts-pairing locks."),
            ("Guardrails", "Carves out FDA medical devices & public-safety radios; protects source code/emissions; grants NO special manufacturer liability shield."),
            ("Enforcement", "State Attorney General civil enforcement, designed to stand cleanly above any future Federal floor."),
        ],
    },
    "03-state-employee-site-neutral-and-open-books-health-act": {
        "anchor_id": "state-3",
        "fork_id": "bill-b",
        "schemas": ["open-books-drug-list-vs-net.schema.json", "open-books-hospital-medicare-spending.schema.json"],
        "pages": 4,
        "flow": [
            ("Bottleneck", "States pay inflated hospital outpatient facility fees and hidden PBM spreads out of public-employee and Medicaid budgets."),
            ("Statutory Hook", "State Employee Health Plan Procurement Statute & State APCD (NASHP model; avoids ERISA preemption)."),
            ("Mechanism", "Site-neutral State Employee Health Plan outpatient rates, 100% pass-through PBM drug net-price reporting, and unique off-campus NPIs."),
            ("Guardrails", "Exempts rural/Critical Access hospitals and reinvests 25% of State plan savings directly into Rural ER Standby Grants."),
            ("Open Books Output", "Quarterly public-domain State Open Books hospital spending & drug net-price JSON/CSV feeds + facility-fee balance-billing bar."),
        ],
    },
}


def build_og_image():
    html_str = """<!doctype html>
<html><head><meta charset="utf-8"><style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1200px; height: 630px; overflow: hidden;
  background: #0c192b; color: #f6f3eb;
  font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Arial, sans-serif;
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 54px 66px 48px;
  border-top: 10px solid #bd3038;
  position: relative;
}
.grid-bg {
  position: absolute; inset: 0; opacity: 0.07;
  background-image: linear-gradient(#f6f3eb 1px, transparent 1px), linear-gradient(90deg, #f6f3eb 1px, transparent 1px);
  background-size: 48px 48px;
}
.content { position: relative; z-index: 2; }
.top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 34px; }
.brand { font-size: 30px; font-weight: 800; letter-spacing: -0.04em; }
.brand span { color: #e2535b; }
.pill {
  font-size: 14px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase;
  border: 1.5px solid #526a8b; color: #c7d6eb; padding: 8px 16px; border-radius: 4px;
}
.kicker { font-size: 15px; font-weight: 700; letter-spacing: 0.16em; text-transform: uppercase; color: #efb8ae; margin-bottom: 16px; }
h1 {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 62px; line-height: 1.07; letter-spacing: -0.025em; font-weight: 700;
  max-width: 980px; margin-bottom: 22px;
}
.sub { font-size: 22px; line-height: 1.45; color: #c8d5e8; max-width: 920px; }
.strip {
  position: relative; z-index: 2;
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px;
  border-top: 1px solid #2d4363; padding-top: 24px;
}
.stat strong { display: block; font-size: 28px; color: #f6f3eb; letter-spacing: -0.03em; }
.stat span { display: block; font-size: 13px; color: #9db2ce; margin-top: 4px; letter-spacing: 0.02em; }
</style></head>
<body>
  <div class="grid-bg"></div>
  <div class="content">
    <div class="top">
      <div class="brand">America<span>.co</span>/bills</div>
      <div class="pill">CC0 1.0 Public Domain</div>
    </div>
    <div class="kicker">New America • Open-Source Legislation Visualizer</div>
    <h1>Read the bills. Inspect the trade-offs. Fork for your state.</h1>
    <p class="sub">Interactive statutory blueprints, line-numbered GPO PDFs, Open Books JSON schemas, and zero-Git citizen amendments.</p>
  </div>
  <div class="strip">
    <div class="stat"><strong>5 Federal</strong><span>Line-numbered model drafts</span></div>
    <div class="stat"><strong>3 State Forks</strong><span>Ready for statehouses</span></div>
    <div class="stat"><strong>3 Schemas</strong><span>Open Books JSON specs</span></div>
    <div class="stat"><strong>Both Sides</strong><span>Proponent &amp; critic memos</span></div>
  </div>
</body></html>"""

    tmp_html = NEW_AMERICA / "build/og-bills.html"
    tmp_png = NEW_AMERICA / "build/og-bills.png"
    out_jpg = AMERICA_CO / "site/images/social/bills.jpg"
    tmp_html.parent.mkdir(parents=True, exist_ok=True)
    out_jpg.parent.mkdir(parents=True, exist_ok=True)
    tmp_html.write_text(html_str, encoding="utf-8")

    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu",
        "--window-size=1200,630", "--hide-scrollbars",
        f"--screenshot={tmp_png}", tmp_html.resolve().as_uri()
    ], check=True, capture_output=True)

    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "90", str(tmp_png), "--out", str(out_jpg)], check=True, capture_output=True)
    print(f"Rendered bespoke OG card -> {out_jpg} ({out_jpg.stat().st_size} bytes)")


def main():
    # 1. Copy all 10 finalized PDFs into site/downloads/bills/
    dl_dir = AMERICA_CO / "site/downloads/bills"
    dl_dir.mkdir(parents=True, exist_ok=True)
    copied = 0
    for pdf in sorted((NEW_AMERICA / "pdfs").glob("*.pdf")):
        shutil.copy2(pdf, dl_dir / pdf.name)
        copied += 1
    for pdf in sorted((NEW_AMERICA / "pdfs/states").glob("*.pdf")):
        dest_name = f"state-{pdf.name}" if pdf.name.startswith("00-") else pdf.name
        shutil.copy2(pdf, dl_dir / dest_name)
        copied += 1
    print(f"Copied {copied} PDFs -> {dl_dir}")

    # 2. Load all 3 Open Books JSON Schemas
    schemas_map = {}
    for sp in sorted((NEW_AMERICA / "schemas").glob("*.schema.json")):
        schemas_map[sp.name] = json.loads(sp.read_text(encoding="utf-8"))

    # 3. Assemble unified JSON payload
    items = []
    for bill, is_state in [(b, False) for b in BILLS] + [(b, True) for b in STATE_BILLS]:
        meta = BLUEPRINTS[bill["md_slug"]]
        pdf_file = f"{bill['slug']}.pdf"
        items.append({
            "id": meta["anchor_id"],
            "level": "state" if is_state else "federal",
            "code": bill["code"],
            "slug": bill["slug"],
            "md_slug": bill["md_slug"],
            "short_title": bill["short_title"],
            "category": bill["category"],
            "statutory_anchor": bill["statutory_anchor"],
            "long_title": bill["long_title"],
            "chamber_line": bill["chamber_line"],
            "pages": meta["pages"],
            "pdf_url": f"/downloads/bills/{pdf_file}",
            "github_md_url": f"https://github.com/theguysaccount/new-america/blob/main/{'states' if is_state else 'bills'}/{bill['md_slug']}.md",
            "fork_id": meta["fork_id"],
            "schemas": meta["schemas"],
            "flow": [{"step": s, "detail": d} for s, d in meta["flow"]],
            "sections": bill["sections"],
            "memo": bill["memo"],
        })

    payload = {
        "generated_at": "2026-12-08",
        "repo_url": "https://github.com/theguysaccount/new-america",
        "github_pages_url": "https://theguysaccount.github.io/new-america/",
        "federal_packet_pdf": "/downloads/bills/00-Complete-Model-Legislation-Packet.pdf",
        "state_packet_pdf": "/downloads/bills/state-00-Complete-State-Model-Legislation-Packet.pdf",
        "bills": items,
        "schemas": schemas_map,
    }
    out_json = AMERICA_CO / "site/data/new-america-bills.json"
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Exported {len(items)} bills + {len(schemas_map)} schemas -> {out_json} ({out_json.stat().st_size} bytes)")

    # 4. Generate bespoke 1200x630 OG artwork
    build_og_image()


if __name__ == "__main__":
    main()
