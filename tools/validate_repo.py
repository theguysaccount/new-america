#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Automated CI validation suite for the New America open-source legislative workspace.
Verifies:
  1. Structural & neutrality integrity of every Federal and State bill (anchors, severability,
     non-empty Proponent AND Critic trade-off analyses).
  2. Valid JSON Schema Draft 2020-12 structure for all Open Books schemas.
  3. Zero drift between tools/*_data.py and committed Markdown files in bills/ and states/.
  4. Presence of every referenced PDF artifact.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from bills_data import BILLS
from state_bills_data import STATE_BILLS
from build_bills import build_markdown


def fail(msg: str):
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check_bill_set(bills: list, md_dir: Path, pdf_dir: Path, is_state: bool):
    for bill in bills:
        code = bill["code"]
        for field in ("slug", "md_slug", "short_title", "category", "statutory_anchor", "long_title", "sections", "memo"):
            if not bill.get(field):
                fail(f"{code}: missing required field '{field}'")

        memo = bill["memo"]
        for mfield in ("lineage", "summary_rows", "guardrails", "proponents", "critics"):
            if not memo.get(mfield):
                fail(f"{code}: missing required balanced memo field '{mfield}'")

        if len(memo["proponents"]) < 80 or len(memo["critics"]) < 80:
            fail(f"{code}: both proponent and critic sections must contain substantive analysis (>=80 chars)")

        full_text = " ".join(
            txt for sec in bill["sections"] for _, txt in sec.get("blocks", [])
        ).lower()
        if "severab" not in full_text:
            fail(f"{code}: missing severability clause")

        # Verify Markdown matches single source of truth
        md_path = md_dir / f"{bill['md_slug']}.md"
        if not md_path.exists():
            fail(f"{code}: missing Markdown file {md_path.relative_to(ROOT)}")
        expected_md = build_markdown(bill, is_state=is_state)
        actual_md = md_path.read_text(encoding="utf-8")
        if actual_md != expected_md:
            fail(f"{code}: Markdown drift detected in {md_path.relative_to(ROOT)} — run python3 tools/build_bills.py")

        # Verify PDF exists and is non-empty
        pdf_path = pdf_dir / f"{bill['slug']}.pdf"
        if not pdf_path.exists() or pdf_path.stat().st_size < 10_000:
            fail(f"{code}: missing or invalid PDF {pdf_path.relative_to(ROOT)}")

    print(f"OK: validated {len(bills)} {'state' if is_state else 'federal'} bills (structure, balance, Markdown sync, PDFs)")


def check_schemas():
    schema_dir = ROOT / "schemas"
    schemas = sorted(schema_dir.glob("*.schema.json"))
    if len(schemas) < 3:
        fail("Expected at least 3 Open Books JSON Schemas in schemas/")
    for sp in schemas:
        data = json.loads(sp.read_text(encoding="utf-8"))
        for key in ("$schema", "$id", "title", "type", "required", "properties"):
            if key not in data:
                fail(f"{sp.name}: missing JSON Schema key '{key}'")
        if "2020-12" not in data["$schema"]:
            fail(f"{sp.name}: expected JSON Schema Draft 2020-12")
    print(f"OK: validated {len(schemas)} Open Books JSON Schemas")


def check_static_site():
    site_dir = ROOT / "_site"
    if not site_dir.exists():
        print("INFO: _site/ not built yet; skipping static site check")
        return
    required_pages = [
        site_dir / "index.html",
        site_dir / "research" / "index.html",
        site_dir / "open-books" / "index.html",
        site_dir / "governance" / "index.html",
    ]
    for p in required_pages:
        if not p.exists() or p.stat().st_size < 1000:
            fail(f"Missing or empty built page: {p.relative_to(ROOT)}")
    for bill in BILLS + STATE_BILLS:
        bp = site_dir / "bill" / bill["md_slug"] / "index.html"
        if not bp.exists():
            fail(f"Missing bill page: {bp.relative_to(ROOT)}")
    print("OK: validated built static civic hub (_site/)")


def main():
    check_bill_set(BILLS, ROOT / "bills", ROOT / "pdfs", is_state=False)
    check_bill_set(STATE_BILLS, ROOT / "states", ROOT / "pdfs" / "states", is_state=True)
    check_schemas()
    check_static_site()
    print("ALL LEGISLATIVE & OPEN-BOOKS CHECKS PASSED")


if __name__ == "__main__":
    main()
