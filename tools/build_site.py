#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Static Civic Workspace Hub Generator for New America.
Builds a fast, zero-dependency, accessible Light & Dark mode static site in _site/
directly from tools/bills_data.py, tools/state_bills_data.py, research/, schemas/, and pdfs/.
"""

import argparse
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from bills_data import BILLS
from state_bills_data import STATE_BILLS

REPO_URL = "https://github.com/theguysaccount/new-america"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def md_inline(text: str) -> str:
    s = esc(text)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    return s


def simple_md_to_html(md_text: str) -> tuple[str, list[tuple[str, str]]]:
    """Converts structured markdown (headings, paragraphs, lists, tables, blockquotes) to clean HTML + TOC."""
    lines = md_text.splitlines()
    out = []
    toc = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue
        if stripped == "---":
            out.append("<hr>")
            i += 1
            continue
        if stripped.startswith("# "):
            i += 1  # Page H1 handled by layout header
            continue
        if stripped.startswith("## "):
            title = stripped[3:].strip()
            slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            toc.append((slug, title))
            out.append(f'<h2 id="{slug}">{md_inline(title)}</h2>')
            i += 1
            continue
        if stripped.startswith("### "):
            title = stripped[4:].strip()
            slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            out.append(f'<h3 id="{slug}">{md_inline(title)}</h3>')
            i += 1
            continue
        if stripped.startswith("> "):
            bq = []
            while i < n and lines[i].strip().startswith("> "):
                bq.append(md_inline(lines[i].strip()[2:]))
                i += 1
            out.append(f'<blockquote class="callout">{"<br>".join(bq)}</blockquote>')
            continue
        if stripped.startswith("|") and i + 1 < n and lines[i + 1].strip().startswith("|---"):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th_html = "".join(f"<th>{md_inline(h)}</th>" for h in headers)
            tr_html = "".join(
                "<tr>" + "".join(f"<td>{md_inline(c)}</td>" for c in r) + "</tr>"
                for r in rows
            )
            out.append(f'<div class="table-wrap"><table><thead><tr>{th_html}</tr></thead><tbody>{tr_html}</tbody></table></div>')
            continue
        if stripped.startswith("- ") or stripped.startswith("* "):
            items = []
            while i < n and (lines[i].strip().startswith("- ") or lines[i].strip().startswith("* ")):
                items.append(f"<li>{md_inline(lines[i].strip()[2:])}</li>")
                i += 1
            out.append(f'<ul>{"".join(items)}</ul>')
            continue
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                item_lines = [re.sub(r"^\d+\.\s+", "", lines[i].strip())]
                i += 1
                while i < n and lines[i].startswith("   ") and lines[i].strip():
                    item_lines.append(lines[i].strip())
                    i += 1
                items.append(f'<li>{md_inline(" ".join(item_lines))}</li>')
            out.append(f'<ol>{"".join(items)}</ol>')
            continue

        para = []
        while i < n:
            st = lines[i].strip()
            if not st:
                break
            if para and (
                st == "---"
                or st.startswith(("# ", "## ", "### ", "> "))
                or re.match(r"^[-*]\s+", st)
                or re.match(r"^\d+\.\s+", st)
                or (st.startswith("|") and i + 1 < n and lines[i + 1].strip().startswith("|---"))
            ):
                break
            para.append(st)
            i += 1
        out.append(f'<p>{md_inline(" ".join(para))}</p>')

    return "\n".join(out), toc


SHARED_CSS = """
:root {
  --bg: #faf9f6;
  --surface: #ffffff;
  --surface-subtle: #f3f4f6;
  --border: #e2e5ec;
  --border-strong: #cbd2df;
  --text: #111827;
  --text-muted: #4b5563;
  --text-soft: #6b7280;
  --accent: #1e3a5f;
  --accent-hover: #162c49;
  --accent-soft: #eef3f9;
  --accent-ink: #ffffff;
  --badge-fed-bg: #eef3f9;
  --badge-fed-ink: #1e3a5f;
  --badge-state-bg: #ecfdf5;
  --badge-state-ink: #065f46;
  --pro-border: #1e3a5f;
  --con-border: #64748b;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04);
  --shadow-md: 0 8px 24px rgba(15, 23, 42, 0.07);
  --font-serif: "Georgia", "Iowan Old Style", "Times New Roman", serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", Arial, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

[data-theme="dark"] {
  --bg: #0b111c;
  --surface: #121a29;
  --surface-subtle: #182235;
  --border: #233047;
  --border-strong: #324360;
  --text: #eef2f8;
  --text-muted: #b0bccf;
  --text-soft: #8594ad;
  --accent: #7fb2f0;
  --accent-hover: #9bc5f6;
  --accent-soft: #172740;
  --accent-ink: #091322;
  --badge-fed-bg: #172740;
  --badge-fed-ink: #9bc5f6;
  --badge-state-bg: #112d25;
  --badge-state-ink: #6ee7b7;
  --pro-border: #7fb2f0;
  --con-border: #94a3b8;
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.25);
  --shadow-md: 0 12px 32px rgba(0, 0, 0, 0.42);
}

* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-sans);
  font-size: 15px;
  line-height: 1.62;
  -webkit-font-smoothing: antialiased;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }

.container { max-width: 1120px; margin: 0 auto; padding: 0 24px; }
.container-narrow { max-width: 860px; margin: 0 auto; padding: 0 24px; }

/* Navigation */
.topbar {
  position: sticky; top: 0; z-index: 40;
  background: color-mix(in srgb, var(--bg) 88%, transparent);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
}
.topbar-inner {
  max-width: 1120px; margin: 0 auto; padding: 12px 24px;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
}
.brand {
  display: flex; align-items: center; gap: 10px;
  color: var(--text); font-weight: 700; letter-spacing: -0.01em; font-size: 16px;
  text-decoration: none;
}
.brand:hover { text-decoration: none; }
.brand-mark {
  width: 26px; height: 26px; border-radius: 6px;
  background: var(--accent); color: var(--accent-ink);
  display: inline-flex; align-items: center; justify-content: center;
  font-family: var(--font-serif); font-weight: 700; font-size: 14px;
}
.brand-tag {
  font-size: 11px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase;
  color: var(--text-soft); border: 1px solid var(--border); padding: 2px 7px; border-radius: 999px;
}
.nav-links { display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }
.nav-links a {
  color: var(--text-muted); font-size: 13.5px; font-weight: 500;
  padding: 6px 11px; border-radius: 8px; transition: background 0.15s, color 0.15s;
}
.nav-links a:hover, .nav-links a.active {
  color: var(--text); background: var(--surface-subtle); text-decoration: none;
}
.theme-btn {
  border: 1px solid var(--border); background: var(--surface); color: var(--text-muted);
  border-radius: 999px; padding: 5px 12px; font-size: 12.5px; font-weight: 600;
  cursor: pointer; display: inline-flex; align-items: center; gap: 6px;
  transition: border-color 0.15s, color 0.15s;
}
.theme-btn:hover { border-color: var(--border-strong); color: var(--text); }

/* Hero */
.hero { padding: 56px 0 36px; border-bottom: 1px solid var(--border); }
.eyebrow {
  font-size: 12px; font-weight: 700; letter-spacing: 0.13em; text-transform: uppercase;
  color: var(--accent); margin-bottom: 12px;
}
.hero h1 {
  font-family: var(--font-serif); font-size: clamp(30px, 4.4vw, 44px);
  line-height: 1.14; letter-spacing: -0.02em; margin: 0 0 16px; max-width: 820px;
}
.hero-sub {
  font-size: 16.5px; line-height: 1.6; color: var(--text-muted); max-width: 720px; margin: 0 0 24px;
}
.hero-actions { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }

/* Buttons */
.btn {
  display: inline-flex; align-items: center; gap: 7px;
  padding: 9px 16px; border-radius: 8px; font-size: 13.5px; font-weight: 600;
  border: 1px solid var(--border-strong); background: var(--surface); color: var(--text);
  cursor: pointer; text-decoration: none; transition: all 0.15s;
}
.btn:hover { border-color: var(--accent); color: var(--accent); text-decoration: none; }
.btn-primary { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
.btn-primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); color: var(--accent-ink); }
.btn-sm { padding: 6px 11px; font-size: 12.5px; border-radius: 6px; }

/* Toolbar & Segmented Controls */
.section-block { padding: 40px 0; }
.toolbar {
  display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: space-between;
  margin-bottom: 24px;
}
.segmented {
  display: inline-flex; background: var(--surface-subtle); padding: 3px;
  border-radius: 10px; border: 1px solid var(--border);
}
.seg-btn {
  border: none; background: transparent; color: var(--text-muted);
  padding: 6px 14px; border-radius: 7px; font-size: 13px; font-weight: 600;
  cursor: pointer; transition: all 0.15s;
}
.seg-btn.active {
  background: var(--surface); color: var(--text); box-shadow: var(--shadow-sm);
}
.search-input {
  width: min(390px, 100%); padding: 8px 14px; border-radius: 9px;
  border: 1px solid var(--border-strong); background: var(--surface); color: var(--text);
  font-size: 13.5px; outline: none; transition: border-color 0.15s;
}
.search-input:focus { border-color: var(--accent); }

/* Bill Grid */
.bill-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 18px; }
.bill-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
  padding: 20px 22px; display: flex; flex-direction: column; justify-content: space-between;
  box-shadow: var(--shadow-sm); transition: border-color 0.16s, transform 0.16s;
}
.bill-card:hover { border-color: var(--border-strong); transform: translateY(-1px); }
.card-meta { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-bottom: 10px; }
.badge {
  font-size: 11px; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase;
  padding: 3px 8px; border-radius: 6px;
}
.badge-fed { background: var(--badge-fed-bg); color: var(--badge-fed-ink); }
.badge-state { background: var(--badge-state-bg); color: var(--badge-state-ink); }
.bill-card h3 {
  font-family: var(--font-serif); font-size: 18.5px; line-height: 1.28; margin: 0 0 8px;
}
.bill-card h3 a { color: var(--text); }
.bill-card h3 a:hover { color: var(--accent); text-decoration: none; }
.card-cat { font-size: 12.5px; font-weight: 600; color: var(--accent); margin-bottom: 8px; }
.card-desc {
  font-size: 13.5px; color: var(--text-muted); margin: 0 0 14px; line-height: 1.54;
  display: -webkit-box; -webkit-line-clamp: 4; -webkit-box-orient: vertical; overflow: hidden;
}
.card-anchor {
  font-family: var(--font-mono); font-size: 11.5px; color: var(--text-soft);
  padding: 6px 9px; background: var(--surface-subtle); border-radius: 6px; margin-bottom: 16px;
}
.card-actions { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }

/* Participation Strip */
.strip-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 14px; }
.strip-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 18px;
}
.strip-card h4 { margin: 0 0 6px; font-size: 15px; }
.strip-card p { margin: 0 0 12px; font-size: 13px; color: var(--text-muted); }

/* Bill Detail Reader */
.bill-header { padding: 34px 0 24px; border-bottom: 1px solid var(--border); }
.breadcrumb { font-size: 13px; color: var(--text-soft); margin-bottom: 12px; }
.bill-header h1 { font-family: var(--font-serif); font-size: clamp(24px, 3.4vw, 34px); line-height: 1.18; margin: 0 0 10px; }
.bill-long { font-family: var(--font-serif); font-style: italic; color: var(--text-muted); font-size: 15px; margin: 0 0 18px; max-width: 780px; }

.view-panel { display: none; padding: 28px 0 56px; }
.view-panel.active { display: block; }

.tradeoff-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 12px; }
@media (max-width: 740px) { .tradeoff-grid { grid-template-columns: 1fr; } }
.tradeoff-card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px; padding: 18px 20px;
}
.tradeoff-card.pro { border-top: 3px solid var(--pro-border); }
.tradeoff-card.con { border-top: 3px solid var(--con-border); }
.tradeoff-card h4 {
  font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; margin: 0 0 8px; color: var(--text);
}
.tradeoff-card p { margin: 0; font-size: 14px; color: var(--text-muted); }

/* GPO Web Statutory View */
.statute-sheet {
  background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
  padding: 32px 36px; font-family: var(--font-serif); font-size: 15.5px; line-height: 1.78;
}
@media (max-width: 640px) { .statute-sheet { padding: 20px; } }
.statute-title {
  text-align: center; font-weight: 700; letter-spacing: 0.05em; font-size: 14.5px;
  margin: 26px 0 14px; padding-top: 16px; border-top: 1px solid var(--border);
}
.statute-sec { margin-bottom: 22px; }
.statute-sec-bar {
  display: flex; align-items: baseline; justify-content: space-between; gap: 12px;
  margin-bottom: 6px;
}
.statute-sec-head { font-weight: 700; font-size: 15.5px; }
.amend-link {
  font-family: var(--font-sans); font-size: 11.5px; font-weight: 600;
  color: var(--text-soft); border: 1px solid var(--border); border-radius: 6px;
  padding: 2px 8px; background: var(--surface-subtle); cursor: pointer; white-space: nowrap;
}
.amend-link:hover { border-color: var(--accent); color: var(--accent); }
.s-p0 { margin: 0 0 10px; }
.s-p1 { margin: 0 0 8px; padding-left: 18px; }
.s-p2 { margin: 0 0 8px; padding-left: 42px; }
.s-p3 { margin: 0 0 8px; padding-left: 66px; }
.enacting-line { font-style: italic; margin-bottom: 18px; color: var(--text-muted); }

/* Tables & Prose */
.prose h2 {
  font-family: var(--font-serif); font-size: 22px; margin: 32px 0 12px;
  padding-bottom: 6px; border-bottom: 1px solid var(--border);
}
.prose h3 { font-size: 16.5px; margin: 22px 0 8px; }
.prose p, .prose li { color: var(--text-muted); }
.prose strong { color: var(--text); }
.prose code {
  font-family: var(--font-mono); font-size: 12.5px; background: var(--surface-subtle);
  padding: 2px 5px; border-radius: 4px;
}
.callout {
  margin: 16px 0; padding: 14px 18px; border-left: 3px solid var(--accent);
  background: var(--surface); border-radius: 0 8px 8px 0; font-size: 14px; color: var(--text-muted);
}
.table-wrap { overflow-x: auto; margin: 14px 0 22px; }
table { width: 100%; border-collapse: collapse; font-size: 13.8px; background: var(--surface); border: 1px solid var(--border); border-radius: 8px; overflow: hidden; }
th, td { text-align: left; padding: 10px 13px; border-bottom: 1px solid var(--border); vertical-align: top; }
th { background: var(--surface-subtle); font-size: 11.5px; letter-spacing: 0.06em; text-transform: uppercase; color: var(--text-muted); }

/* JSON Schema Viewer */
pre.schema-box {
  background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  padding: 16px 18px; overflow-x: auto; font-family: var(--font-mono); font-size: 12px;
  line-height: 1.55; max-height: 420px; color: var(--text);
  white-space: pre-wrap; word-break: break-word;
}

/* Amendment Modal Drawer */
.modal-backdrop {
  position: fixed; inset: 0; background: rgba(9, 14, 26, 0.56); z-index: 80;
  display: none; align-items: center; justify-content: center; padding: 20px;
}
.modal-backdrop.open { display: flex; }
.modal {
  background: var(--surface); border: 1px solid var(--border-strong); border-radius: 14px;
  width: min(580px, 100%); max-height: 90vh; overflow-y: auto; padding: 24px;
  box-shadow: var(--shadow-md);
}
.modal-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
.modal-head h3 { margin: 0; font-family: var(--font-serif); font-size: 20px; }
.field { margin-bottom: 14px; }
.field label { display: block; font-size: 12.5px; font-weight: 600; margin-bottom: 5px; color: var(--text); }
.field input, .field textarea {
  width: 100%; padding: 9px 11px; border-radius: 8px; border: 1px solid var(--border-strong);
  background: var(--bg); color: var(--text); font-family: var(--font-sans); font-size: 13.5px;
}
.field textarea { min-height: 86px; resize: vertical; }

footer {
  border-top: 1px solid var(--border); padding: 28px 0 40px; margin-top: 40px;
  font-size: 13px; color: var(--text-soft);
}
.footer-row { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; }
"""

THEME_JS = """
(function() {
  const params = new URLSearchParams(window.location.search);
  const forced = params.get('theme');
  const saved = localStorage.getItem('na-theme');
  const preferDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  const theme = (forced === 'dark' || forced === 'light') ? forced : (saved || (preferDark ? 'dark' : 'light'));
  document.documentElement.setAttribute('data-theme', theme);
  window.toggleTheme = function() {
    const cur = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', cur);
    localStorage.setItem('na-theme', cur);
    const lbl = document.getElementById('theme-label');
    if (lbl) lbl.textContent = cur === 'dark' ? 'Light' : 'Dark';
  };
  document.addEventListener('DOMContentLoaded', function() {
    const cur = document.documentElement.getAttribute('data-theme');
    const lbl = document.getElementById('theme-label');
    if (lbl) lbl.textContent = cur === 'dark' ? 'Light' : 'Dark';
  });
})();
"""


def page_shell(title: str, active_nav: str, base_url: str, body_html: str, extra_js: str = "") -> str:
    b = base_url.rstrip("/")

    def nav_cls(key: str) -> str:
        return ' class="active"' if active_nav == key else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} — New America</title>
<meta name="description" content="Open-source collaborative legislative workspace (CC0 1.0): Federal and State model bills, GPO PDFs, Open Books schemas, and participatory governance research.">
<link rel="stylesheet" href="{b}/assets/style.css">
<script src="{b}/assets/theme.js"></script>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="{b}/">
      <span class="brand-mark">N</span>
      <span>New America</span>
      <span class="brand-tag">CC0 Public Domain</span>
    </a>
    <nav class="nav-links" aria-label="Primary">
      <a href="{b}/"{nav_cls("home")}>Bills &amp; Forks</a>
      <a href="{b}/open-books/"{nav_cls("openbooks")}>Open Books Schemas</a>
      <a href="{b}/research/"{nav_cls("research")}>Research</a>
      <a href="{b}/governance/"{nav_cls("governance")}>Governance</a>
      <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub ↗</a>
      <button type="button" class="theme-btn" onclick="toggleTheme()" aria-label="Toggle color theme">
        <span id="theme-label">Dark</span>
      </button>
    </nav>
  </div>
</header>

<main>
{body_html}
</main>

<footer>
  <div class="container">
    <div class="footer-row">
      <span><strong>New America</strong> — Open-Source Collaborative Legislative Workspace (CC0 1.0 Public Domain). Model discussion drafts; not official introduced legislation.</span>
      <span>
        <a href="{REPO_URL}" target="_blank" rel="noopener">GitHub Repo</a> &middot;
        <a href="{REPO_URL}/discussions" target="_blank" rel="noopener">Discussions</a> &middot;
        <a href="{REPO_URL}/issues/new/choose" target="_blank" rel="noopener">Propose Amendment</a>
      </span>
    </div>
  </div>
</footer>
{f'<script>{extra_js}</script>' if extra_js else ''}
</body>
</html>
"""


def build_index(base_url: str) -> str:
    b = base_url.rstrip("/")
    all_bills = [(bill, False) for bill in BILLS] + [(bill, True) for bill in STATE_BILLS]

    cards = []
    for bill, is_state in all_bills:
        level = "state" if is_state else "federal"
        badge_cls = "badge-state" if is_state else "badge-fed"
        pdf_href = f"{b}/pdfs/states/{bill['slug']}.pdf" if is_state else f"{b}/pdfs/{bill['slug']}.pdf"
        bill_href = f"{b}/bill/{bill['md_slug']}/"
        search_blob = " ".join([
            bill["short_title"], bill["category"], bill["statutory_anchor"],
            bill["long_title"], bill["memo"]["lineage"],
            " ".join(sec.get("heading", "") for sec in bill["sections"]),
            " ".join(txt for sec in bill["sections"] for _, txt in sec.get("blocks", [])),
        ]).lower()
        cards.append(f"""
        <article class="bill-card" data-level="{level}" data-search="{esc(search_blob)}">
          <div>
            <div class="card-meta">
              <span class="badge {badge_cls}">{esc(bill['code'])}</span>
              <span style="font-size:12px;color:var(--text-soft)">{'State Legislature Fork' if is_state else 'Federal Discussion Draft'}</span>
            </div>
            <div class="card-cat">{esc(bill['category'])}</div>
            <h3><a href="{bill_href}">{esc(bill['short_title'])}</a></h3>
            <p class="card-desc">{esc(bill['long_title'])}</p>
            <div class="card-anchor">{esc(bill['statutory_anchor'])}</div>
          </div>
          <div class="card-actions">
            <a class="btn btn-primary btn-sm" href="{bill_href}">Read &amp; Propose Edit</a>
            <a class="btn btn-sm" href="{pdf_href}" target="_blank" rel="noopener">GPO PDF</a>
          </div>
        </article>
        """)

    body = f"""
    <section class="hero">
      <div class="container">
        <div class="eyebrow">Open-Source Legislation-as-Code • Everyone Has a Voice</div>
        <h1>A collaborative civic workspace for drafting, redlining, and stress-testing American law.</h1>
        <p class="hero-sub">
          Inspect five unranked Federal discussion drafts and three state-legislature-ready model forks—each
          paired with verified statutory citations, downloadable GPO-formatted PDFs, Open Books JSON schemas,
          and balanced summaries of both proponent arguments and critic objections.
        </p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="{b}/pdfs/00-Complete-Model-Legislation-Packet.pdf" target="_blank" rel="noopener">Federal Packet PDF (32 pp.)</a>
          <a class="btn" href="{b}/pdfs/states/00-Complete-State-Model-Legislation-Packet.pdf" target="_blank" rel="noopener">State Model Packet PDF</a>
          <a class="btn" href="{REPO_URL}/issues/new?template=propose-new-bill.yml" target="_blank" rel="noopener">Propose a New Bill</a>
          <a class="btn" href="{REPO_URL}/discussions" target="_blank" rel="noopener">Join Deliberations</a>
        </div>
      </div>
    </section>

    <section class="section-block">
      <div class="container">
        <div class="toolbar">
          <div class="segmented" role="tablist" aria-label="Filter bills by jurisdiction">
            <button type="button" class="seg-btn active" onclick="filterBills('all', this)">All Bills ({len(all_bills)})</button>
            <button type="button" class="seg-btn" onclick="filterBills('federal', this)">Federal ({len(BILLS)})</button>
            <button type="button" class="seg-btn" onclick="filterBills('state', this)">State Forks ({len(STATE_BILLS)})</button>
          </div>
          <input type="search" id="bill-search" class="search-input" placeholder="Search bills, U.S. Code, housing, farmers, Open Books…" oninput="applyFilters()">
        </div>

        <div class="bill-grid" id="bill-grid">
          {''.join(cards)}
        </div>
      </div>
    </section>

    <section class="section-block" style="padding-top:12px;">
      <div class="container">
        <div class="eyebrow">Participate Without Knowing Git</div>
        <div class="strip-grid">
          <div class="strip-card">
            <h4>1. Propose an Amendment</h4>
            <p>Open any bill, click <em>Amend §</em> next to any section, and submit a pre-formatted amendment or copy a legislator letter.</p>
            <a class="btn btn-sm" href="{REPO_URL}/issues/new?template=amend-existing-bill.yml" target="_blank" rel="noopener">Open Amendment Form</a>
          </div>
          <div class="strip-card">
            <h4>2. Red-Team a Trade-Off</h4>
            <p>Spot a loophole, legal conflict, or burden on rural communities or small businesses? Flag it directly for open revision.</p>
            <a class="btn btn-sm" href="{REPO_URL}/issues/new?template=flag-tradeoff-or-risk.yml" target="_blank" rel="noopener">Flag Risk or Loophole</a>
          </div>
          <div class="strip-card">
            <h4>3. Mirror Open Books Feeds</h4>
            <p>Inspect Draft 2020-12 JSON schemas for monthly congressional trades, drug net prices, and per-hospital Medicare outlays.</p>
            <a class="btn btn-sm" href="{b}/open-books/">Explore Schemas</a>
          </div>
          <div class="strip-card">
            <h4>4. Read the Research</h4>
            <p>Balanced synthesis on autonomous political entities, vTaiwan/Polis bridging democracy, DAOs, and participatory governance.</p>
            <a class="btn btn-sm" href="{b}/research/">Read Whitepaper</a>
          </div>
        </div>
      </div>
    </section>
    """

    js = """
    let activeLevel = 'all';
    function filterBills(lvl, btn) {
      activeLevel = lvl;
      document.querySelectorAll('.seg-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
      applyFilters();
    }
    function applyFilters() {
      const q = (document.getElementById('bill-search').value || '').trim().toLowerCase();
      document.querySelectorAll('.bill-card').forEach(card => {
        const matchLvl = activeLevel === 'all' || card.dataset.level === activeLevel;
        const matchQ = !q || card.dataset.search.includes(q);
        card.style.display = (matchLvl && matchQ) ? '' : 'none';
      });
    }
    """
    return page_shell("Open-Source Legislative Workspace", "home", base_url, body, js)


def build_bill_page(bill: dict, is_state: bool, base_url: str) -> str:
    b = base_url.rstrip("/")
    m = bill["memo"]
    pdf_href = f"{b}/pdfs/states/{bill['slug']}.pdf" if is_state else f"{b}/pdfs/{bill['slug']}.pdf"
    md_gh_href = f"{REPO_URL}/blob/main/{'states' if is_state else 'bills'}/{bill['md_slug']}.md"
    badge_cls = "badge-state" if is_state else "badge-fed"
    enacting = (
        "Be it enacted by the Legislature of the State of [State],"
        if is_state
        else "Be it enacted by the Senate and House of Representatives of the United States of America in Congress assembled,"
    )

    summary_rows = "".join(
        f"<tr><td style='font-weight:700;white-space:nowrap'>{esc(s)}</td><td>{esc(d)}</td></tr>"
        for s, d in m["summary_rows"]
    )
    guardrails = "".join(f"<li>{esc(g)}</li>" for g in m["guardrails"])

    statute_blocks = [f'<p class="enacting-line">{esc(enacting)}</p>']
    for sec in bill["sections"]:
        if sec["type"] == "title":
            statute_blocks.append(f'<div class="statute-title">{esc(sec["num"])}</div>')
            continue
        sec_ref = f"{sec['num']} {sec['heading']}"
        first_cls, first_txt = sec["blocks"][0]
        body_parts = []
        if first_cls == "p0":
            body_parts.append(f'<p class="s-p0">{esc(first_txt)}</p>')
            rest = sec["blocks"][1:]
        else:
            rest = sec["blocks"]
        for cls, txt in rest:
            body_parts.append(f'<p class="s-{cls}">{esc(txt)}</p>')

        statute_blocks.append(f"""
        <div class="statute-sec">
          <div class="statute-sec-bar">
            <div class="statute-sec-head">{esc(sec_ref)}</div>
            <button type="button" class="amend-link" onclick='openAmendModal({json.dumps(sec_ref)})'>Amend §</button>
          </div>
          {''.join(body_parts)}
        </div>
        """)

    body = f"""
    <section class="bill-header">
      <div class="container-narrow">
        <div class="breadcrumb"><a href="{b}/">← All Bills &amp; State Forks</a></div>
        <div style="display:flex;gap:8px;align-items:center;margin-bottom:10px;flex-wrap:wrap;">
          <span class="badge {badge_cls}">{esc(bill['code'])}</span>
          <span style="font-size:12.5px;color:var(--text-soft)">{esc(bill['category'])}</span>
        </div>
        <h1>{esc(bill['short_title'])}</h1>
        <p class="bill-long">{esc(bill['long_title'])}</p>
        <div class="card-anchor" style="margin-bottom:18px;">Statutory Anchor: {esc(bill['statutory_anchor'])}</div>
        <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;">
          <div class="segmented" role="tablist">
            <button type="button" class="seg-btn active" onclick="switchView('memo', this)">Plain-English &amp; Trade-Offs</button>
            <button type="button" class="seg-btn" onclick="switchView('statute', this)">Full Statutory Text</button>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <a class="btn btn-primary btn-sm" href="{pdf_href}" target="_blank" rel="noopener">Download GPO PDF</a>
            <a class="btn btn-sm" href="{md_gh_href}" target="_blank" rel="noopener">View on GitHub</a>
            <button type="button" class="btn btn-sm" onclick="openAmendModal('General Bill Feedback')">Propose Amendment</button>
          </div>
        </div>
      </div>
    </section>

    <div class="container-narrow">
      <section id="view-memo" class="view-panel active prose">
        <h2>1. Statutory Lineage &amp; Context</h2>
        <p>{esc(m['lineage'])}</p>

        <h2>2. Section-by-Section Summary</h2>
        <div class="table-wrap">
          <table>
            <thead><tr><th>Section</th><th>Operative Provision</th></tr></thead>
            <tbody>{summary_rows}</tbody>
          </table>
        </div>

        <h2>3. First-Principles Design Guardrails</h2>
        <ul>{guardrails}</ul>

        <h2>4. Balanced Policy Trade-Offs &amp; Stakeholder Perspectives</h2>
        <div class="tradeoff-grid">
          <div class="tradeoff-card pro">
            <h4>Case Advanced by Proponents</h4>
            <p>{esc(m['proponents'])}</p>
          </div>
          <div class="tradeoff-card con">
            <h4>Objections &amp; Risks Raised by Critics</h4>
            <p>{esc(m['critics'])}</p>
          </div>
        </div>
      </section>

      <section id="view-statute" class="view-panel">
        <div class="statute-sheet">
          {''.join(statute_blocks)}
        </div>
      </section>
    </div>

    <div class="modal-backdrop" id="amend-modal" role="dialog" aria-modal="true" aria-labelledby="amend-title">
      <div class="modal">
        <div class="modal-head">
          <h3 id="amend-title">Propose a Civic Amendment</h3>
          <button type="button" class="btn btn-sm" onclick="closeAmendModal()">Close</button>
        </div>
        <p style="font-size:13px;color:var(--text-muted);margin-top:0;">
          No Git knowledge required. Draft your change below to open a pre-filled public GitHub Amendment Issue or copy a clean memo for your elected representative.
        </p>
        <div class="field">
          <label for="am-sec">Target Section</label>
          <input id="am-sec" type="text" readonly>
        </div>
        <div class="field">
          <label for="am-change">Proposed Change &amp; Rationale</label>
          <textarea id="am-change" placeholder="Describe the exact text change, guardrail, or clarification you recommend..."></textarea>
        </div>
        <div class="field">
          <label for="am-tradeoff">Possible Trade-Offs or Counterarguments</label>
          <textarea id="am-tradeoff" placeholder="Who might reasonably object to this edit, and how should it be balanced?"></textarea>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end;">
          <button type="button" class="btn btn-sm" onclick="copyMemoText()" id="copy-btn">Copy Legislator Memo</button>
          <button type="button" class="btn btn-primary btn-sm" onclick="launchGithubIssue()">Open Pre-Filled GitHub Issue ↗</button>
        </div>
      </div>
    </div>
    """

    js = f"""
    const BILL_LABEL = {json.dumps(bill['code'] + ' — ' + bill['short_title'])};
    const REPO = {json.dumps(REPO_URL)};
    function switchView(name, btn) {{
      document.querySelectorAll('.view-panel').forEach(p => p.classList.remove('active'));
      document.getElementById('view-' + name).classList.add('active');
      document.querySelectorAll('.seg-btn').forEach(b => b.classList.remove('active'));
      if (btn) btn.classList.add('active');
    }}
    function openAmendModal(secName) {{
      document.getElementById('am-sec').value = secName;
      document.getElementById('amend-modal').classList.add('open');
    }}
    function closeAmendModal() {{
      document.getElementById('amend-modal').classList.remove('open');
    }}
    function composeBody() {{
      const sec = document.getElementById('am-sec').value;
      const chg = document.getElementById('am-change').value.trim() || '(Describe proposed change)';
      const trd = document.getElementById('am-tradeoff').value.trim() || '(Note key trade-offs)';
      return `Target Bill: ${{BILL_LABEL}}\\nSection: ${{sec}}\\n\\nProposed Change & Rationale:\\n${{chg}}\\n\\nPossible Trade-Offs / Counterarguments:\\n${{trd}}`;
    }}
    function launchGithubIssue() {{
      const sec = document.getElementById('am-sec').value;
      const title = `[Amendment]: ${{BILL_LABEL}} (${{sec}})`;
      const url = `${{REPO}}/issues/new?labels=stage:draft,amendment&title=${{encodeURIComponent(title)}}&body=${{encodeURIComponent(composeBody())}}`;
      window.open(url, '_blank', 'noopener');
    }}
    function copyMemoText() {{
      navigator.clipboard.writeText(composeBody()).then(() => {{
        const btn = document.getElementById('copy-btn');
        btn.textContent = 'Copied ✓';
        setTimeout(() => btn.textContent = 'Copy Legislator Memo', 2000);
      }});
    }}
    """
    return page_shell(bill["short_title"], "home", base_url, body, js)


def build_open_books_page(base_url: str) -> str:
    b = base_url.rstrip("/")
    schema_files = [
        ("open-books-congressional-holdings.schema.json", "Model Bill A, Sec. 6", "Monthly Congressional & Senior Staff Holdings"),
        ("open-books-drug-list-vs-net.schema.json", "Model Bill B, Sec. 202 & State Model 3", "Quarterly Drug List-Price vs. Net-Price Paid"),
        ("open-books-hospital-medicare-spending.schema.json", "Model Bill B, Sec. 203 & State Model 3", "Quarterly Per-Hospital Medicare Spending"),
    ]
    blocks = []
    for fname, auth, label in schema_files:
        raw = (ROOT / "schemas" / fname).read_text(encoding="utf-8")
        blocks.append(f"""
        <div style="margin-bottom:28px;">
          <div style="display:flex;justify-content:space-between;align-items:baseline;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
            <div>
              <span class="badge badge-fed">{esc(auth)}</span>
              <h2 style="margin:6px 0 0;border:none;padding:0;">{esc(label)}</h2>
            </div>
            <a class="btn btn-sm" href="{b}/schemas/{fname}" target="_blank" rel="noopener">Raw JSON Schema ↗</a>
          </div>
          <pre class="schema-box">{esc(raw)}</pre>
        </div>
        """)

    body = f"""
    <section class="bill-header">
      <div class="container-narrow">
        <div class="eyebrow">Open Books Machine-Readable Specifications • JSON Schema Draft 2020-12</div>
        <h1>Open Books Civic Data Schemas</h1>
        <p class="hero-sub" style="margin-bottom:0;">
          Every transparency provision in New America is paired with a concrete, public-domain (CC0 1.0)
          JSON Schema so federal and state portals—and independent civic mirrors like ACP’s Open Books site—can
          publish verified monthly and quarterly records with zero logins, zero fees, and zero scanned-PDF friction.
        </p>
      </div>
    </section>
    <section class="section-block">
      <div class="container-narrow prose">
        {''.join(blocks)}
      </div>
    </section>
    """
    return page_shell("Open Books Data Schemas", "openbooks", base_url, body)


def build_doc_page(md_path: Path, title: str, eyebrow: str, nav_key: str, base_url: str, extra_footer_html: str = "") -> str:
    md_text = md_path.read_text(encoding="utf-8")
    content_html, toc = simple_md_to_html(md_text)
    toc_links = "".join(f'<a href="#{slug}" class="btn btn-sm">{esc(t)}</a>' for slug, t in toc)

    body = f"""
    <section class="bill-header">
      <div class="container-narrow">
        <div class="eyebrow">{esc(eyebrow)}</div>
        <h1>{esc(title)}</h1>
        <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;">{toc_links}</div>
      </div>
    </section>
    <section class="section-block">
      <div class="container-narrow prose">
        {content_html}
        {extra_footer_html}
      </div>
    </section>
    """
    return page_shell(title, nav_key, base_url, body)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="", help="Base URL prefix (e.g. /new-america for GitHub Pages)")
    args = parser.parse_args()
    base_url = args.base_url.rstrip("/")

    site_dir = ROOT / "_site"
    if site_dir.exists():
        shutil.rmtree(site_dir)
    (site_dir / "assets").mkdir(parents=True)
    (site_dir / "research").mkdir(parents=True)
    (site_dir / "open-books").mkdir(parents=True)
    (site_dir / "governance").mkdir(parents=True)

    # Copy downloadable PDFs and Schemas directly into _site
    shutil.copytree(ROOT / "pdfs", site_dir / "pdfs")
    shutil.copytree(ROOT / "schemas", site_dir / "schemas")

    (site_dir / "assets" / "style.css").write_text(SHARED_CSS.strip() + "\n", encoding="utf-8")
    (site_dir / "assets" / "theme.js").write_text(THEME_JS.strip() + "\n", encoding="utf-8")

    # Home
    (site_dir / "index.html").write_text(build_index(base_url), encoding="utf-8")

    # Individual Federal & State Bill Reader Pages
    for bill in BILLS:
        d = site_dir / "bill" / bill["md_slug"]
        d.mkdir(parents=True)
        (d / "index.html").write_text(build_bill_page(bill, False, base_url), encoding="utf-8")
    for bill in STATE_BILLS:
        d = site_dir / "bill" / bill["md_slug"]
        d.mkdir(parents=True)
        (d / "index.html").write_text(build_bill_page(bill, True, base_url), encoding="utf-8")

    # Open Books Schemas Page
    (site_dir / "open-books" / "index.html").write_text(build_open_books_page(base_url), encoding="utf-8")

    # Research Page
    (site_dir / "research" / "index.html").write_text(
        build_doc_page(
            ROOT / "research" / "autonomous-political-entities.md",
            "Autonomous Political Entities & Participatory Civic Infrastructure",
            "Research Synthesis • Balanced Civic-Tech & Political-Economy Review",
            "research",
            base_url,
        ),
        encoding="utf-8",
    )

    # Governance Page + Polis Bridging-Consensus Integration Slot
    polis_slot = f"""
    <h2 id="polis-bridging">5. Polis Bridging-Consensus Integration</h2>
    <div class="callout">
      <strong>Ready for Live Citizen Deliberation:</strong> This workspace is structured to pair directly with
      <a href="https://pol.is" target="_blank" rel="noopener">Polis</a> (the open-source bridging-consensus tool
      pioneered in Taiwan’s vTaiwan consultations). Any chapter or maintainer can spin up a free Polis conversation
      for a bill, embed it directly on the bill’s page, and translate cross-cluster consensus statements into
      Pull Requests—never using synthetic or fabricated poll data.
    </div>
    """
    (site_dir / "governance" / "index.html").write_text(
        build_doc_page(
            ROOT / "GOVERNANCE.md",
            "Governance Charter & Participatory Architecture",
            "New America Charter • Bridging Consensus & Anti-Capture Safeguards",
            "governance",
            base_url,
            extra_footer_html=polis_slot,
        ),
        encoding="utf-8",
    )

    print(f"Built static civic hub in {site_dir} (base_url='{base_url or '/'}')")


if __name__ == "__main__":
    main()
