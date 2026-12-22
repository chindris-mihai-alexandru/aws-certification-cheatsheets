#!/usr/bin/env python3
"""Inject the resources section, deck, and footer note into the AIF-C01 page.

The AIF page is a static file (no generator of its own); this script is its
update path for the shared parts: hero deck, footer note, TOC row, and the
"Resources used to prep" section from resources.json. Idempotent: re-running
replaces the marked blocks.
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
PAGE = HERE / "aif-c01" / "index.html"
RES = json.loads((HERE / "resources.json").read_text())["aif-c01"]

DECK = (
    'The five domains the exam tests, the services and ideas each one covers, and the '
    'traps worth watching for. Built from the '
    '<a href="https://d1.awsstatic.com/training-and-certification/docs-ai-practitioner/'
    'AWS-Certified-AI-Practitioner_Exam-Guide.pdf" target="_blank" rel="noreferrer noopener">'
    'official AIF-C01 exam guide</a>.'
)
FOOTER_NOTE = (
    'Made with <a href="https://www.surfsense.com" target="_blank" '
    'rel="noreferrer noopener">SurfSense</a>.'
)
RES_CSS = """
.res-intro { color: var(--muted); max-width: 52rem; margin: 0 0 .5rem; }
.res-group h3 { font-size: .78rem; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); margin: 1.75rem 0 .25rem; }
.res-links { margin: 0; padding: 0; list-style: none; border-top: 1px solid var(--border); }
.res-links li { border-bottom: 1px solid var(--border); padding: .6rem 0; }
.res-note { display: block; margin-top: .15rem; font-size: .85rem; color: var(--muted); }
"""

def esc(s):
    return html.escape(s, quote=False)

def res_group(g):
    items = "".join(
        f'<li><a href="{esc(l["url"])}" target="_blank" rel="noreferrer noopener">{esc(l["label"])}</a>'
        + (f'<span class="res-note">{esc(l["note"])}</span>' if l.get("note") else "") + "</li>"
        for l in g["links"]
    )
    return f'<div class="res-group"><h3>{esc(g["title"])}</h3><ul class="res-links">{items}</ul></div>'

SECTION = f"""<!-- resources:aif-c01:start -->
    <section class="domain" aria-labelledby="resources-used-to-prep">
      <div class="domain-head">
        <span class="domain-num">06</span>
        <h2 id="resources-used-to-prep">Resources used to prep</h2>
        <span class="weight">Prep links</span>
      </div>
      <p class="res-intro">{esc(RES["intro"])}</p>
      {''.join(res_group(g) for g in RES["groups"])}
    </section>
<!-- resources:aif-c01:end -->"""

page = PAGE.read_text()

page, n = re.subn(r'<p class="deck">.*?</p>', f'<p class="deck">{DECK}</p>', page, count=1, flags=re.S)
assert n == 1, "deck not found"
page, n = re.subn(r'<p class="footer-note">.*?</p>', f'<p class="footer-note">{FOOTER_NOTE}</p>', page, count=1, flags=re.S)
assert n == 1, "footer note not found"

STICKY_CSS = """
body { min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; }
main { flex: 1; }
"""
# A previous run inserted RES_CSS into the noscript style (the first </style>);
# strip it from there, then insert into the main stylesheet (after @font-face).
if ".res-intro" in page.split("@font-face")[0]:
    page = re.sub(r"\n\.res-intro \{.*?\n\.res-note \{.*?\}\n", "\n", page, count=1, flags=re.S)
def _main_style_end(src):
    return src.find("</style>", src.find("@font-face"))
if ".res-links" not in page:
    j = _main_style_end(page)
    page = page[:j] + RES_CSS + STICKY_CSS + page[j:]
elif "100dvh" not in page:
    j = _main_style_end(page)
    page = page[:j] + STICKY_CSS + page[j:]

HERO_CSS = """
.hero { position: relative; overflow: hidden; }
.hero-mark { position: absolute; right: -1.5rem; top: 50%; transform: translateY(-50%); width: clamp(200px, 28vw, 340px); opacity: .13; pointer-events: none; }
.hero-mark img { display: block; width: 100%; }
.hero-mark .mark-dark { display: none; }
:root[data-theme="dark"] .hero-mark .mark-light { display: none; }
:root[data-theme="dark"] .hero-mark .mark-dark { display: block; }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) .hero-mark .mark-light { display: none; }
  :root:not([data-theme="light"]) .hero-mark .mark-dark { display: block; }
}
@media (max-width: 860px) { .hero-mark { opacity: .08; width: 170px; right: -2rem; } }
@media print { .hero-mark { display: none; } }
"""
HERO_MARKUP = ('<span class="hero-mark" aria-hidden="true">'
               '<img class="mark-light" src="../assets/surfsense-mark-light.png" alt="">'
               '<img class="mark-dark" src="../assets/surfsense-mark-dark.png" alt=""></span>')
if "hero-mark" not in page:
    j = _main_style_end(page)
    page = page[:j] + HERO_CSS + page[j:]
    page = page.replace('<section class="hero">', '<section class="hero">\n    ' + HERO_MARKUP, 1)

TOC_ROW = ('<li><a href="#resources-used-to-prep"><span class="toc-num">06</span>'
           '<span class="toc-label">Resources used to prep</span>'
           '<span class="toc-weight">Prep links</span></a></li>')
if page.count('href="#resources-used-to-prep"') == 0:
    traps_num = '<span class="toc-num">06</span><span class="toc-label">Exam traps</span>'
    if traps_num in page:
        page = page.replace(traps_num, '<span class="toc-num">07</span><span class="toc-label">Exam traps</span>', 1)
    m = re.search(r'(<li><a href="#exam-traps">.*?</li>)', page, re.S)
    assert m, "exam-traps TOC row not found"
    page = page.replace(m.group(1), TOC_ROW + "\n      " + m.group(1), 1)

if "<!-- resources:aif-c01:start -->" in page:
    page, n = re.subn(r"<!-- resources:aif-c01:start -->.*?<!-- resources:aif-c01:end -->", SECTION, page, flags=re.S)
    assert n == 1, "resources markers malformed"
else:
    page, n = re.subn(r'(</section>\s*)(</div>\s*</div>\s*<section class="review")', r"\1" + SECTION + r"\2", page, count=1)
    assert n == 1, "insertion point before the traps band not found"

PAGE.write_text(page)
print("aif page updated:", PAGE, "bytes:", len(page))
