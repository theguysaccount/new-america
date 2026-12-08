# Contributing to New America

Everyone has a voice in building better public policy—whether you are a farmer dealing with locked tractor diagnostics, a renter hit by surprise monthly fees, a nurse, a legal scholar, a small-business owner, a local official, or a software engineer.

---

## Ways to Contribute (No Coding Required)

1. **Propose a New Bill**: Open a [New Bill Proposal Issue](.github/ISSUE_TEMPLATE/propose-new-bill.yml) describing the real-world failure, who it affects, and the simplest structural fix.
2. **Suggest a Section-Level Amendment**: Open an [Amendment Issue](.github/ISSUE_TEMPLATE/amend-existing-bill.yml) referencing the bill code and exact line/section number from the PDF or Markdown file.
3. **Red-Team a Draft (Adversarial Review)**: Think a section has a loophole, hurts rural towns, burdens small businesses, or duplicates existing federal law? Open a [Flag Trade-Off or Risk Issue](.github/ISSUE_TEMPLATE/flag-tradeoff-or-risk.yml). Honest critique makes every bill dramatically stronger.
4. **Adapt a Bill for Your State or City**: Fork the repo and adapt any federal bill into a state-legislature or city-council draft.

---

## Submitting a Direct Amendment via Pull Request

All five model bills are generated from a single source of truth (`tools/bills_data.py`) so that the Git-diffable Markdown files (`bills/*.md`) and the GPO-style line-numbered PDFs (`pdfs/*.pdf`) stay 100% synchronized.

### Local Build Workflow (macOS)

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/theguysaccount/new-america.git
   cd new-america
   ```
2. Edit the bill text and/or Explanatory Memorandum in `tools/bills_data.py`.
3. Compile the native PDFKit helper (first time only):
   ```bash
   swiftc -O tools/pdf_tool.swift -o tools/pdf_tool
   ```
4. Regenerate all Markdown files and GPO-formatted PDFs:
   ```bash
   python3 tools/build_bills.py
   ```
5. Visually verify your updated PDF pages (especially ensuring the Non-Statutory Explanatory Memorandum stays cleanly on 1 page) and open a Pull Request completing every section of `.github/PULL_REQUEST_TEMPLATE.md`.

### PR Review Checklist
- [ ] Verified all U.S. Code / Public Law citations against current enacted law (do not restate provisions already in effect without crediting them).
- [ ] Updated both the statutory text and the balanced Non-Statutory Explanatory Memorandum (`proponents` and `critics`).
- [ ] Disclosed any organizational or industry affiliation if applicable.
- [ ] Ran `python3 tools/build_bills.py` so `bills/*.md` and `pdfs/*.pdf` are in sync.
