#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
New America Legislative Build Pipeline
Reads tools/bills_data.py (Federal) and tools/state_bills_data.py (State Model Forks) and generates:
  1. Git-diffable Markdown bills (bills/*.md, states/*.md)
  2. GPO-style / State-style line-numbered PDFs + 1-page Non-Statutory Explanatory Memoranda
     (pdfs/*.pdf, pdfs/states/*.pdf)
  3. Complete combined Packet PDFs with Cover & Table of Contents
     (pdfs/00-Complete-Model-Legislation-Packet.pdf, pdfs/states/00-Complete-State-Model-Legislation-Packet.pdf)

Pass --markdown-only to regenerate only Markdown files (used by Linux CI checks).
"""

import argparse
import html
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from bills_data import BILLS
from state_bills_data import STATE_BILLS

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
BILLS_MD_DIR = ROOT / "bills"
STATES_MD_DIR = ROOT / "states"
OUT_PDF_DIR = ROOT / "pdfs"
OUT_STATE_PDF_DIR = OUT_PDF_DIR / "states"
BUILD_DIR = ROOT / "build"
HTML_DIR = BUILD_DIR / "html"
TMP_PDF_DIR = BUILD_DIR / "tmp_pdfs"
QA_DIR = BUILD_DIR / "qa_pngs"
PDF_TOOL = TOOLS_DIR / "pdf_tool"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def build_markdown(bill: dict, is_state: bool = False) -> str:
    m = bill["memo"]
    pdf_rel = f"../pdfs/states/{bill['slug']}.pdf" if is_state else f"../pdfs/{bill['slug']}.pdf"
    enacting = (
        "*Be it enacted by the Legislature of the State of [State],*"
        if is_state
        else "*Be it enacted by the Senate and House of Representatives of the United States of America in Congress assembled,*"
    )
    lines = [
        f"# {bill['short_title']}",
        "",
        f"> **{bill['code']}** • **Category:** {bill['category']}  ",
        f"> **Statutory Anchor:** `{bill['statutory_anchor']}`  ",
        f"> **Download Formatted PDF:** [`{pdf_rel.replace('../', '')}`]({pdf_rel})",
        "",
        "---",
        "",
        "## Long Title",
        "",
        f"*{bill['long_title']}*",
        "",
        "---",
        "",
        "## Statutory Discussion Draft",
        "",
        enacting,
        "",
    ]

    for sec in bill["sections"]:
        if sec["type"] == "title":
            lines.append(f"### {sec['num']}")
            lines.append("")
            continue

        first_cls, first_txt = sec["blocks"][0]
        if first_cls == "p0":
            lines.append(f"**{sec['num']} {sec['heading']}** {first_txt}")
            lines.append("")
            rest = sec["blocks"][1:]
        else:
            lines.append(f"#### {sec['num']} {sec['heading']}")
            lines.append("")
            rest = sec["blocks"]

        for cls, txt in rest:
            if cls == "p1":
                lines.append(txt)
            elif cls == "p2":
                lines.append(f"&nbsp;&nbsp;&nbsp;&nbsp;{txt}")
            elif cls == "p3":
                lines.append(f"&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{txt}")
            else:
                lines.append(txt)
            lines.append("")

    lines.extend([
        "---",
        "",
        "## Non-Statutory Explanatory Memorandum",
        "",
        "### 1. Statutory Lineage & Legislative Context",
        "",
        m["lineage"],
        "",
        "### 2. Section-by-Section Summary",
        "",
        "| Section | Operative Provision |",
        "|---|---|",
    ])
    for sec_col, desc in m["summary_rows"]:
        lines.append(f"| **{sec_col}** | {desc} |")

    lines.extend([
        "",
        "### 3. First-Principles Design Guardrails",
        "",
    ])
    for g in m["guardrails"]:
        lines.append(f"- {g}")

    lines.extend([
        "",
        "### 4. Balanced Policy Trade-Offs & Stakeholder Perspectives",
        "",
        "**Case Advanced by Proponents**  ",
        m["proponents"],
        "",
        "**Objections & Risks Raised by Critics**  ",
        m["critics"],
        "",
        "---",
        "",
        "*Model Discussion Draft (CC0 1.0 Public Domain). Propose an amendment via Pull Request or flag a trade-off via GitHub Issues — see [CONTRIBUTING.md](../CONTRIBUTING.md).*",
        "",
    ])
    return "\n".join(lines)


def build_bill_html(bill: dict, is_state: bool = False) -> str:
    blocks_html = []
    for sec in bill["sections"]:
        if sec["type"] == "title":
            blocks_html.append(
                f'<div class="block title-heading" data-keep-with-next="1">{esc(sec["num"])}</div>'
            )
            continue

        sec_num = esc(sec["num"])
        sec_head = esc(sec["heading"])
        first_cls, first_txt = sec["blocks"][0]

        if first_cls == "p0":
            blocks_html.append(
                f'<div class="block sec-inline" data-kind="sec">'
                f'<span class="sec-num">{sec_num}</span> '
                f'<span class="sec-head">{sec_head}</span> '
                f'{esc(first_txt)}</div>'
            )
            rest = sec["blocks"][1:]
        else:
            blocks_html.append(
                f'<div class="block sec-heading" data-keep-with-next="1">'
                f'<span class="sec-num">{sec_num}</span> '
                f'<span class="sec-head">{sec_head}</span></div>'
            )
            rest = sec["blocks"]

        for cls, txt in rest:
            blocks_html.append(f'<div class="block {cls}">{esc(txt)}</div>')

    blocks_joined = "\n".join(blocks_html)

    top_heading = "STATE LEGISLATURE MODEL ACT" if is_state else "119TH CONGRESS"
    top_sub = f"MODEL STATE STATUTE • {bill['code']} • NEW AMERICA" if is_state else f"2D SESSION • {bill['code']} • NEW AMERICA"
    chamber_hdr = (
        "IN THE LEGISLATURE OF THE STATE OF [STATE]"
        if is_state
        else "IN THE SENATE AND HOUSE OF REPRESENTATIVES OF THE UNITED STATES"
    )
    chamber_sub = (
        "New America Open-Source State Model Discussion Draft — December 2026 (Adaptable for Any State Legislature)"
        if is_state
        else "New America Open-Source Model Discussion Draft — December 2026 (Not Official Introduced Legislation)"
    )
    act_banner = "AN ACT" if is_state else "A BILL"
    enacting = (
        "Be it enacted by the Legislature of the State of [State],"
        if is_state
        else "Be it enacted by the Senate and House of Representatives of the United States of America in Congress assembled,"
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{esc(bill['short_title'])}</title>
<style>
  @page {{
    size: 8.5in 11in;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  html, body {{
    margin: 0;
    padding: 0;
    background: #fff;
    color: #111318;
    font-family: "Georgia", "Times New Roman", serif;
    font-size: 11pt;
    line-height: 21pt;
  }}
  #staging {{
    position: absolute;
    left: -9999px;
    top: 0;
    width: 6.15in;
    visibility: hidden;
  }}
  .gpo-page {{
    position: relative;
    width: 8.5in;
    height: 11in;
    padding: 0.72in 0.85in 0.78in 1.5in;
    page-break-after: always;
    break-after: page;
    overflow: hidden;
  }}
  .gpo-page:last-child {{
    page-break-after: auto;
    break-after: auto;
  }}
  .line-gutter {{
    position: absolute;
    left: 0.58in;
    top: 0;
    width: 0.62in;
    height: 11in;
    border-right: 0.6pt solid #d4d7de;
    pointer-events: none;
  }}
  .ln {{
    position: absolute;
    right: 0.14in;
    font-family: "Helvetica Neue", Arial, sans-serif;
    font-size: 7.8pt;
    line-height: 21pt;
    color: #7c8496;
    font-variant-numeric: tabular-nums;
    text-align: right;
  }}
  .masthead {{
    margin-bottom: 14pt;
    padding-bottom: 8pt;
  }}
  .masthead-top {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 12pt;
    line-height: 1.3;
  }}
  .congress-block {{
    font-family: "Georgia", serif;
    font-size: 9pt;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #222;
  }}
  .congress-block .session {{
    display: block;
    font-size: 8.1pt;
    color: #4b5563;
    margin-top: 2pt;
  }}
  .draft-pill {{
    font-family: "Helvetica Neue", Arial, sans-serif;
    font-size: 7.4pt;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #1e3a5f;
    border: 0.8pt solid #1e3a5f;
    padding: 3pt 8pt;
    border-radius: 2pt;
  }}
  .bill-number {{
    text-align: center;
    font-size: 19pt;
    font-weight: 700;
    letter-spacing: 0.13em;
    margin: 4pt 0 10pt 0;
    line-height: 1.2;
  }}
  .long-title {{
    text-align: center;
    font-size: 10.1pt;
    line-height: 15.2pt;
    margin: 0 auto 12pt auto;
    max-width: 5.78in;
    color: #181a1f;
  }}
  .double-rule {{
    border-top: 1.8pt solid #111318;
    border-bottom: 0.6pt solid #111318;
    height: 4.5pt;
    margin: 8pt 0 10pt 0;
  }}
  .chamber-header {{
    text-align: center;
    font-size: 9.1pt;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    line-height: 14pt;
    margin-bottom: 4pt;
  }}
  .chamber-sub {{
    text-align: center;
    font-size: 8.5pt;
    font-style: italic;
    color: #374151;
    line-height: 14pt;
    margin-bottom: 10pt;
  }}
  .thin-rule {{
    border-top: 0.75pt solid #111318;
    width: 2.2in;
    margin: 0 auto 10pt auto;
  }}
  .act-banner {{
    text-align: center;
    font-size: 11.5pt;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    line-height: 16pt;
    margin-bottom: 10pt;
  }}
  .running-header {{
    position: absolute;
    top: 0.34in;
    left: 1.5in;
    right: 0.85in;
    display: grid;
    grid-template-columns: 1fr auto 1fr;
    align-items: baseline;
    gap: 8pt;
    font-family: "Helvetica Neue", Arial, sans-serif;
    font-size: 7.5pt;
    color: #4b5563;
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 4pt;
    line-height: 1.2;
  }}
  .running-header .rh-page {{
    font-family: "Georgia", serif;
    font-size: 10pt;
    font-weight: 700;
    color: #111318;
    text-align: center;
  }}
  .running-header .rh-title {{
    font-style: italic;
    font-family: "Georgia", serif;
    font-size: 8.1pt;
    color: #334155;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }}
  .running-header .rh-code {{
    text-align: right;
    white-space: nowrap;
  }}
  .running-footer {{
    position: absolute;
    bottom: 0.34in;
    left: 1.5in;
    right: 0.85in;
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: "Helvetica Neue", Arial, sans-serif;
    font-size: 7.4pt;
    color: #64748b;
    border-top: 0.5pt solid #e2e8f0;
    padding-top: 5pt;
    line-height: 1.2;
  }}
  .bill-content {{
    width: 6.15in;
  }}
  .block {{
    margin: 0 0 6pt 0;
    text-align: justify;
    hyphens: auto;
    line-height: 21pt;
  }}
  .enacting {{
    font-style: italic;
    text-indent: 0.3in;
    margin-bottom: 10pt;
  }}
  .title-heading {{
    text-align: center;
    font-weight: 700;
    font-size: 10.2pt;
    letter-spacing: 0.04em;
    margin: 14pt 0 8pt 0;
    line-height: 21pt;
    color: #0f172a;
    hyphens: none;
  }}
  .sec-heading {{
    text-indent: 0.28in;
    margin-top: 8pt;
    text-align: left;
    hyphens: none;
  }}
  .sec-inline {{
    text-indent: 0.28in;
    margin-top: 8pt;
  }}
  .sec-num, .sec-head {{
    font-weight: 700;
    letter-spacing: 0.015em;
  }}
  .p0 {{ text-indent: 0.28in; }}
  .p1 {{ padding-left: 0.22in; text-indent: 0.22in; }}
  .p2 {{ padding-left: 0.52in; text-indent: 0.22in; }}
  .p3 {{ padding-left: 0.82in; text-indent: 0.22in; }}
  .end-mark {{
    text-align: center;
    font-size: 9pt;
    letter-spacing: 0.25em;
    color: #475569;
    margin-top: 14pt;
    line-height: 21pt;
  }}
</style>
</head>
<body>

<div id="pages"></div>

<div id="staging">
  <div class="block enacting">{esc(enacting)}</div>
  {blocks_joined}
  <div class="block end-mark">Æ</div>
</div>

<template id="masthead-tpl">
  <div class="masthead">
    <div class="masthead-top">
      <div class="congress-block">
        {esc(top_heading)}
        <span class="session">{esc(top_sub)}</span>
      </div>
      <div class="draft-pill">Open-Source Discussion Draft</div>
    </div>
    <div class="bill-number">{esc(bill['chamber_line'])}</div>
    <div class="long-title">{esc(bill['long_title'])}</div>
    <div class="double-rule"></div>
    <div class="chamber-header">{esc(chamber_hdr)}</div>
    <div class="chamber-sub">{esc(chamber_sub)}</div>
    <div class="thin-rule"></div>
    <div class="act-banner">{esc(act_banner)}</div>
  </div>
</template>

<script>
(function() {{
  const SHORT_TITLE = {bill['short_title']!r};
  const CODE = {bill['code']!r};
  const pagesRoot = document.getElementById('pages');
  const staging = document.getElementById('staging');
  const mastheadTpl = document.getElementById('masthead-tpl');

  const PAGE_H = 11 * 96;
  const PAD_TOP = 0.72 * 96;
  const PAD_BOT = 0.78 * 96;
  const CONTENT_MAX_H = PAGE_H - PAD_TOP - PAD_BOT;

  function createPage(pageNum) {{
    const page = document.createElement('section');
    page.className = 'gpo-page';

    const gutter = document.createElement('div');
    gutter.className = 'line-gutter';
    page.appendChild(gutter);

    if (pageNum > 1) {{
      const rh = document.createElement('div');
      rh.className = 'running-header';
      rh.innerHTML = `<span class="rh-title">${{SHORT_TITLE}}</span><span class="rh-page">${{pageNum}}</span><span class="rh-code">${{CODE}} • DISCUSSION DRAFT</span>`;
      page.appendChild(rh);
    }} else {{
      page.appendChild(mastheadTpl.content.cloneNode(true));
    }}

    const content = document.createElement('div');
    content.className = 'bill-content';
    page.appendChild(content);

    const rf = document.createElement('div');
    rf.className = 'running-footer';
    rf.innerHTML = `<span>New America Open-Source Discussion Draft (CC0 1.0) — Not Official Introduced Legislation</span><span class="rf-page">Statutory Text • Page ${{pageNum}}</span>`;
    page.appendChild(rf);

    pagesRoot.appendChild(page);
    return {{ page, content, gutter }};
  }}

  function availableHeight(pageObj) {{
    const masthead = pageObj.page.querySelector('.masthead');
    const mastH = masthead ? (masthead.getBoundingClientRect().height + 18) : 0;
    return CONTENT_MAX_H - mastH - 8;
  }}

  const queue = Array.from(staging.children);
  staging.innerHTML = '';

  let pageNum = 1;
  let cur = createPage(pageNum);
  let maxH = availableHeight(cur);

  while (queue.length > 0) {{
    const el = queue.shift();
    cur.content.appendChild(el);

    if (cur.content.scrollHeight > maxH) {{
      cur.content.removeChild(el);

      const pushedBack = [el];
      while (cur.content.lastElementChild && cur.content.lastElementChild.dataset.keepWithNext === '1') {{
        pushedBack.unshift(cur.content.lastElementChild);
        cur.content.removeChild(cur.content.lastElementChild);
      }}

      if (cur.content.children.length === 0) {{
        cur.content.appendChild(pushedBack.shift());
      }}

      for (let i = pushedBack.length - 1; i >= 0; i--) {{
        queue.unshift(pushedBack[i]);
      }}
      pageNum += 1;
      cur = createPage(pageNum);
      maxH = availableHeight(cur);
    }}
  }}

  const allPages = Array.from(pagesRoot.querySelectorAll('.gpo-page'));
  const totalPages = allPages.length;

  allPages.forEach((page, idx) => {{
    const rfPage = page.querySelector('.rf-page');
    if (rfPage) {{
      rfPage.textContent = `Statutory Text • Page ${{idx + 1}} of ${{totalPages}}`;
    }}

    const pageRect = page.getBoundingClientRect();
    const content = page.querySelector('.bill-content');
    const gutter = page.querySelector('.line-gutter');

    const walker = document.createTreeWalker(content, NodeFilter.SHOW_TEXT, null);
    const lineTops = [];
    let node;
    while ((node = walker.nextNode())) {{
      if (!node.nodeValue || !node.nodeValue.trim()) continue;
      if (node.parentElement && node.parentElement.classList.contains('end-mark')) continue;
      const range = document.createRange();
      range.selectNodeContents(node);
      const rects = range.getClientRects();
      for (const r of rects) {{
        if (r.width < 1 || r.height < 1) continue;
        const relTop = r.top - pageRect.top;
        const existing = lineTops.find(y => Math.abs(y - relTop) < 6);
        if (existing === undefined) {{
          lineTops.push(relTop);
        }}
      }}
    }}

    lineTops.sort((a, b) => a - b);
    lineTops.forEach((topPx, i) => {{
      const span = document.createElement('span');
      span.className = 'ln';
      span.style.top = (topPx - 3.5) + 'px';
      span.textContent = String(i + 1);
      gutter.appendChild(span);
    }});
  }});

  staging.remove();
}})();
</script>
</body>
</html>
"""


def build_memo_html(bill: dict) -> str:
    m = bill["memo"]
    rows_html = "\n".join(
        f"<tr><td class='sec-col'>{esc(sec)}</td><td>{esc(desc)}</td></tr>"
        for sec, desc in m["summary_rows"]
    )
    guardrails_html = "\n".join(f"<li>{esc(g)}</li>" for g in m["guardrails"])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{esc(bill['short_title'])} — Explanatory Memorandum</title>
<style>
  @page {{
    size: 8.5in 11in;
    margin: 0;
  }}
  * {{
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  html, body {{
    margin: 0;
    padding: 0;
    background: #fff;
    color: #111827;
    font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, Arial, sans-serif;
    font-size: 8.7pt;
    line-height: 1.42;
  }}
  .memo-page {{
    width: 8.5in;
    height: 11in;
    padding: 0.56in 0.76in 0.52in 0.76in;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    overflow: hidden;
  }}
  .header-band {{
    border-top: 3pt solid #1e3a5f;
    border-bottom: 0.8pt solid #cbd5e1;
    padding: 7pt 0 8pt 0;
    margin-bottom: 10pt;
  }}
  .eyebrow {{
    font-size: 7.3pt;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #1e3a5f;
    margin-bottom: 3pt;
  }}
  h1 {{
    font-family: "Georgia", serif;
    font-size: 15pt;
    font-weight: 700;
    margin: 0 0 4pt 0;
    color: #0f172a;
    line-height: 1.18;
  }}
  .meta-line {{
    font-size: 7.9pt;
    color: #475569;
  }}
  .meta-line strong {{
    color: #1e293b;
  }}
  h2 {{
    font-size: 7.8pt;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #1e3a5f;
    border-bottom: 0.6pt solid #e2e8f0;
    padding-bottom: 2.5pt;
    margin: 9pt 0 5.5pt 0;
  }}
  p {{
    margin: 0 0 5.5pt 0;
    color: #1f2937;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 3pt 0 7pt 0;
    font-size: 8.3pt;
  }}
  th, td {{
    text-align: left;
    padding: 4.6pt 6.5pt;
    border-bottom: 0.6pt solid #e2e8f0;
    vertical-align: top;
  }}
  th {{
    background: #f8fafc;
    color: #334155;
    font-size: 7.2pt;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    border-top: 0.8pt solid #cbd5e1;
  }}
  .sec-col {{
    width: 17%;
    font-weight: 700;
    color: #0f172a;
    white-space: nowrap;
  }}
  ul.guardrails {{
    margin: 3pt 0 7pt 0;
    padding-left: 15pt;
  }}
  ul.guardrails li {{
    margin-bottom: 3.8pt;
    color: #1f2937;
  }}
  .tradeoff-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10pt;
    margin-top: 5pt;
  }}
  .card {{
    border: 0.7pt solid #cbd5e1;
    border-radius: 4pt;
    padding: 7.5pt 9pt;
    background: #f8fafc;
  }}
  .card.pro {{ border-top: 2.5pt solid #1e3a5f; }}
  .card.con {{ border-top: 2.5pt solid #64748b; }}
  .card-title {{
    font-size: 7.5pt;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #0f172a;
    margin-bottom: 3.5pt;
  }}
  .card p {{
    font-size: 8.05pt;
    line-height: 1.4;
    margin: 0;
    color: #334155;
  }}
  .footer-note {{
    padding-top: 6pt;
    border-top: 0.6pt solid #e2e8f0;
    font-size: 7.3pt;
    color: #64748b;
    display: flex;
    justify-content: space-between;
  }}
</style>
</head>
<body>
<div class="memo-page">
  <div>
    <div class="header-band">
      <div class="eyebrow">Non-Statutory Explanatory Memorandum • {esc(bill['code'])} • New America</div>
      <h1>{esc(bill['short_title'])}</h1>
      <div class="meta-line">
        <strong>Domain:</strong> {esc(bill['category'])} &nbsp;|&nbsp;
        <strong>Statutory Anchor:</strong> {esc(bill['statutory_anchor'])}
      </div>
    </div>

    <h2>1. Statutory Lineage &amp; Legislative Context</h2>
    <p>{esc(m['lineage'])}</p>

    <h2>2. Section-by-Section Summary</h2>
    <table>
      <thead>
        <tr><th>Section</th><th>Operative Provision</th></tr>
      </thead>
      <tbody>
        {rows_html}
      </tbody>
    </table>

    <h2>3. First-Principles Design Guardrails</h2>
    <ul class="guardrails">
      {guardrails_html}
    </ul>

    <h2>4. Balanced Policy Trade-Offs &amp; Stakeholder Perspectives</h2>
    <div class="tradeoff-grid">
      <div class="card pro">
        <div class="card-title">Case Advanced by Proponents</div>
        <p>{esc(m['proponents'])}</p>
      </div>
      <div class="card con">
        <div class="card-title">Objections &amp; Risks Raised by Critics</div>
        <p>{esc(m['critics'])}</p>
      </div>
    </div>
  </div>

  <div class="footer-note">
    <span>Non-Statutory Policy Companion (github.com/theguysaccount/new-america) — Not Part of Statutory Text</span>
    <span>Explanatory Memorandum • {esc(bill['code'])}</span>
  </div>
</div>
</body>
</html>
"""


def build_packet_cover_html(toc_entries: list, is_state: bool = False) -> str:
    rows = []
    for entry in toc_entries:
        rows.append(
            f"""<tr>
              <td class="code-col">{esc(entry['code'])}</td>
              <td>
                <div class="bill-t">{esc(entry['short_title'])}</div>
                <div class="bill-sub">{esc(entry['category'])} &mdash; <em>{esc(entry['statutory_anchor'])}</em></div>
              </td>
              <td class="pg-col">p. {entry['start_page']}</td>
            </tr>"""
        )
    rows_html = "\n".join(rows)

    kicker = (
        "New America • Open-Source Civic Workspace • State Legislature Forks"
        if is_state
        else "New America • Open-Source Civic Workspace • 119th Congress, 2d Session"
    )
    heading = (
        "New America:<br>State Model Legislation Packet"
        if is_state
        else "New America:<br>Model Federal Legislation Packet"
    )
    subtitle = (
        "Three unranked, state-legislature-ready model statutes—covering rental housing fee clarity "
        "&amp; tax visibility, farmers’ &amp; e-waste right to repair, and State Employee Health Plan "
        "site-neutrality &amp; Open Books healthcare spending—designed for rapid enactment in any State."
        if is_state
        else "Five unranked, open-source Federal discussion drafts—covering congressional &amp; senior-staff "
        "ethics, hospital &amp; drug net-price transparency, rental housing &amp; tax-visibility pricing, "
        "farmers’ &amp; e-waste right to repair, and clean-infrastructure permitting capacity—each paired "
        "with a balanced Non-Statutory Explanatory Memorandum."
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>New America — Legislation Packet</title>
<style>
  @page {{ size: 8.5in 11in; margin: 0; }}
  * {{ box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  html, body {{
    margin: 0; padding: 0; background: #fff; color: #0f172a;
    font-family: "Helvetica Neue", -apple-system, BlinkMacSystemFont, Arial, sans-serif;
  }}
  .cover {{
    width: 8.5in; height: 11in; padding: 0.85in 0.85in 0.78in 0.85in;
    display: flex; flex-direction: column; justify-content: space-between;
  }}
  .top-rule {{ border-top: 4pt solid #1e3a5f; border-bottom: 1pt solid #94a3b8; height: 8pt; margin-bottom: 22pt; }}
  .kicker {{ font-size: 8.4pt; font-weight: 700; letter-spacing: 0.16em; text-transform: uppercase; color: #1e3a5f; margin-bottom: 10pt; }}
  h1 {{ font-family: "Georgia", serif; font-size: 27pt; line-height: 1.16; font-weight: 700; margin: 0 0 11pt 0; color: #0f172a; }}
  .subtitle {{ font-family: "Georgia", serif; font-size: 11.2pt; line-height: 1.54; color: #334155; max-width: 6.45in; margin: 0 0 20pt 0; }}
  .note-box {{ background: #f8fafc; border-left: 3pt solid #1e3a5f; padding: 9.5pt 13.5pt; margin-bottom: 20pt; font-size: 8.6pt; line-height: 1.48; color: #334155; }}
  .note-box strong {{ color: #0f172a; }}
  .toc-label {{ font-size: 8.1pt; font-weight: 700; letter-spacing: 0.13em; text-transform: uppercase; color: #1e3a5f; margin-bottom: 7pt; }}
  table.toc {{ width: 100%; border-collapse: collapse; border-top: 1.2pt solid #1e3a5f; }}
  table.toc td {{ padding: 8.5pt 6pt; border-bottom: 0.6pt solid #e2e8f0; vertical-align: top; }}
  .code-col {{ width: 17%; font-size: 7.8pt; font-weight: 700; letter-spacing: 0.08em; color: #1e3a5f; padding-top: 10pt; }}
  .bill-t {{ font-family: "Georgia", serif; font-size: 10.4pt; font-weight: 700; color: #0f172a; margin-bottom: 2pt; }}
  .bill-sub {{ font-size: 7.9pt; color: #475569; line-height: 1.36; }}
  .pg-col {{ width: 10%; text-align: right; font-family: "Georgia", serif; font-size: 9.8pt; font-weight: 700; color: #1e3a5f; white-space: nowrap; }}
  .bottom-meta {{ border-top: 0.8pt solid #cbd5e1; padding-top: 9pt; display: flex; justify-content: space-between; gap: 24pt; font-size: 7.6pt; color: #64748b; }}
</style>
</head>
<body>
  <div class="cover">
    <div>
      <div class="top-rule"></div>
      <div class="kicker">{esc(kicker)}</div>
      <h1>{heading}</h1>
      <p class="subtitle">{subtitle}</p>

      <div class="note-box">
        <strong>Open-Source &amp; Participatory Governance Note:</strong> Published in the public domain
        (CC0 1.0) at <strong>github.com/theguysaccount/new-america</strong> so citizens, legal scholars,
        local communities, and state or federal lawmakers can inspect, fork, redline, and propose
        evidence-backed amendments. Every draft embeds explicit trade-off documentation summarizing both
        proponent arguments and critic objections.
      </div>

      <div class="toc-label">Contents (Unranked by Policy Domain)</div>
      <table class="toc">
        <tbody>
          {rows_html}
        </tbody>
      </table>
    </div>

    <div class="bottom-meta">
      <span>Prepared December 2026 • github.com/theguysaccount/new-america (CC0 1.0 Public Domain)</span>
      <span>US Letter • Line-Numbered Statutory Text + Explanatory Memoranda</span>
    </div>
  </div>
</body>
</html>
"""


def chrome_pdf(html_path: Path, pdf_path: Path):
    cmd = [
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=6000",
        f"--print-to-pdf={pdf_path}",
        html_path.resolve().as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"Chrome failed on {html_path}:\n{res.stderr}")


def pdf_page_count(pdf_path: Path) -> int:
    res = subprocess.run([str(PDF_TOOL), "info", str(pdf_path)], capture_output=True, text=True, check=True)
    line = res.stdout.strip().splitlines()[-1]
    return int(line.split(":")[1].strip().split()[0])


def build_group(bills_list: list, md_dir: Path, pdf_dir: Path, packet_name: str, is_state: bool, markdown_only: bool):
    md_dir.mkdir(parents=True, exist_ok=True)
    pdf_dir.mkdir(parents=True, exist_ok=True)

    merged_bill_pdfs = []
    toc_entries = []
    running_page = 2
    prefix = "state-" if is_state else "fed-"

    for bill in bills_list:
        slug = bill["slug"]
        md_path = md_dir / f"{bill['md_slug']}.md"
        md_path.write_text(build_markdown(bill, is_state=is_state), encoding="utf-8")

        if markdown_only:
            print(f"Markdown synced: {md_path.relative_to(ROOT)}")
            continue

        bill_html = HTML_DIR / f"{prefix}{slug}-bill.html"
        memo_html = HTML_DIR / f"{prefix}{slug}-memo.html"
        bill_pdf = TMP_PDF_DIR / f"{prefix}{slug}-bill.pdf"
        memo_pdf = TMP_PDF_DIR / f"{prefix}{slug}-memo.pdf"
        final_pdf = pdf_dir / f"{slug}.pdf"

        bill_html.write_text(build_bill_html(bill, is_state=is_state), encoding="utf-8")
        memo_html.write_text(build_memo_html(bill), encoding="utf-8")

        chrome_pdf(bill_html, bill_pdf)
        chrome_pdf(memo_html, memo_pdf)

        subprocess.run(
            [str(PDF_TOOL), "merge", str(final_pdf), str(bill_pdf), str(memo_pdf)],
            check=True,
        )
        pages = pdf_page_count(final_pdf)
        bill_pages = pdf_page_count(bill_pdf)
        memo_pages = pdf_page_count(memo_pdf)
        print(f"Built {final_pdf.relative_to(ROOT)}: {pages} pages ({bill_pages} statutory + {memo_pages} memo)")

        toc_entries.append({
            "code": bill["code"],
            "short_title": bill["short_title"],
            "category": bill["category"],
            "statutory_anchor": bill["statutory_anchor"],
            "start_page": running_page,
        })
        running_page += pages
        merged_bill_pdfs.append(final_pdf)

    if markdown_only:
        return

    cover_html = HTML_DIR / f"{prefix}packet-cover.html"
    cover_pdf = TMP_PDF_DIR / f"{prefix}packet-cover.pdf"
    packet_pdf = pdf_dir / packet_name

    cover_html.write_text(build_packet_cover_html(toc_entries, is_state=is_state), encoding="utf-8")
    chrome_pdf(cover_html, cover_pdf)

    subprocess.run(
        [str(PDF_TOOL), "merge", str(packet_pdf), str(cover_pdf)] + [str(p) for p in merged_bill_pdfs],
        check=True,
    )
    print(f"Built {packet_pdf.relative_to(ROOT)}: {pdf_page_count(packet_pdf)} total pages")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--markdown-only", action="store_true", help="Regenerate only Markdown bills (CI safe)")
    args = parser.parse_args()

    if not args.markdown_only:
        for d in (HTML_DIR, TMP_PDF_DIR, QA_DIR):
            d.mkdir(parents=True, exist_ok=True)

    build_group(BILLS, BILLS_MD_DIR, OUT_PDF_DIR, "00-Complete-Model-Legislation-Packet.pdf", False, args.markdown_only)
    build_group(STATE_BILLS, STATES_MD_DIR, OUT_STATE_PDF_DIR, "00-Complete-State-Model-Legislation-Packet.pdf", True, args.markdown_only)


if __name__ == "__main__":
    main()
