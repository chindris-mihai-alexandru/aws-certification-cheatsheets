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

from hero_art import cloud_svg, footer_svg, hero_svg
from inline_markdown import inline_html
from transcript import transcript_html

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
RES_CSS = """
.res-intro { color: var(--muted); max-width: var(--prose-measure, 48rem); margin: 0 0 .5rem; }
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
        <span class="domain-num">10</span>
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
# No footer credit line: the header wordmark is the brand presence and the
# cloud strip alone closes the footer. Drop the note row, its CSS, and noindex
# (the site is meant to be findable and shareable).
page = re.sub(r'\s*<div class="wrap footer-inner">.*?</div>', "", page, flags=re.S)
page = re.sub(r"\.(footer-inner|footer-note|wordmark--small)\s*\{[^}]*\}\n?", "", page)
page = re.sub(r'[^\n]*<meta name="robots"[^>]*>\n?', "", page)
page = re.sub(r"(\.site-footer \{[^}]*padding: )2rem 0 2\.5rem", r"\g<1>1rem 0 2rem", page)
page = re.sub(r"(\.footer-art \{[^}]*padding-top: )1\.25rem", r"\g<1>.5rem", page, count=1)
# Inherited stylesheet has a stray brace after the print block that leaves
# scroll-behavior:auto global, overriding the smooth rule. Remove it; the
# reduced-motion guard lives in ANIM_CSS below.
page = re.sub(r"\n  html \{ scroll-behavior: auto; \}\n  \* \{ transition-duration: \.01ms !important; \}\n\}", "", page)
page = re.sub(r"(\.(?:podcast-note|res-intro) \{[^}]*max-width: )(?:52|44|48)rem", r"\g<1>var(--prose-measure, 48rem)", page)
page = re.sub(r"(details p \{[^}]*max-width: )(?:52|44)rem", r"\g<1>var(--prose-measure, 48rem)", page)
page = re.sub(r"(\.deck \{[^}]*max-width: )44rem", r"\g<1>var(--prose-measure, 48rem)", page)
page = re.sub(r"(body \{ min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column);(\s*\})", r"\1; overflow-x: clip;\2", page, count=1)
if "html { scroll-behavior: smooth; overflow-x" not in page:
    # 100vw on the full-bleed band includes classic scrollbars; clip the axis
    # at the root so no page can scroll sideways, without a scroll container.
    page = page.replace("html { scroll-behavior: smooth;", "html { scroll-behavior: smooth; overflow-x: clip;", 1)
if ".wrap + .review" not in page:
    page = page.replace(
        ".review { position: relative; overflow: hidden; }",
        ".review { position: relative; overflow: hidden; }\n.wrap + .review { margin-top: 0; }",
        1,
    )
if ".wrap:has(+ .review)" not in page:
    page = page.replace(
        ".domains > .domain:last-child { margin-bottom: clamp(2.5rem, 5vw, 4rem); }",
        ".domains > .domain:last-child { margin-bottom: clamp(2.5rem, 5vw, 4rem); }\n"
        ".wrap:has(+ .review) .domains > .domain:last-child { margin-bottom: 0; }",
        1,
    )
# One brand credit per page region: the header wordmark is the identity, the
# footer note is the credit. The duplicate footer logo span is dropped.
page = re.sub(r'\s*<span class="footer-brand"[^>]*>.*?</span>', "", page, flags=re.S)
page = re.sub(r"[^\n]*\.footer-brand[^\n]*\n", "", page)

OG_IMAGE = "https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/assets/og.png"
if "og:image" not in page:
    page = page.replace(
        '<meta property="og:site_name" content="SurfSense">',
        f'<meta property="og:site_name" content="SurfSense">\n<meta property="og:image" content="{OG_IMAGE}">',
        1,
    )
page = page.replace(
    '<meta name="twitter:card" content="summary">',
    '<meta name="twitter:card" content="summary_large_image">',
)
if "twitter:image" not in page:
    page = re.sub(
        r'(<meta name="twitter:description"[^>]*>)',
        rf'\1\n<meta name="twitter:image" content="{OG_IMAGE}">',
        page,
        count=1,
    )

STICKY_CSS = """
body { min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; overflow-x: clip; }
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

ART_CSS = """
.hero { position: relative; overflow: hidden; }
.hero-art { position: absolute; right: -1rem; top: 0; width: clamp(300px, 36vw, 440px); pointer-events: none; }
.hero-art .hero-nodes circle { fill: currentColor; stroke: none; }
.hero > :not(.hero-art) { position: relative; }
@media (max-width: 860px) { .hero-art { width: 240px; right: -.5rem; opacity: .7; } }
@media print { .hero-art { display: none; } }
"""
# Replace any previous PNG watermark (markup + CSS lines) with the SVG component.
page = re.sub(r'<span class="hero-mark".*?</span>', "", page, flags=re.S)
page = re.sub(r"[^\n]*\.hero-mark[^\n]*\n", "", page)
page = re.sub(r"[^\n]*\.mark-(?:light|dark)[^\n]*\n", "", page)
if "hero-art" not in page:
    j = _main_style_end(page)
    page = page[:j] + ART_CSS + page[j:]
    page = page.replace('<section class="hero">', '<section class="hero">\n    ' + hero_svg("aif-c01"), 1)
else:
    page = re.sub(r'<svg class="hero-art".*?</svg>', lambda m: hero_svg("aif-c01"), page, count=1, flags=re.S)

FOOTER_BAND_CSS = """
.footer-art { width: min(100% - 3rem, 72rem); margin-inline: auto; padding-top: .5rem; }
.footer-art svg { display: block; width: 100%; height: auto; }
.footer-art .hero-nodes circle { fill: currentColor; stroke: none; fill-opacity: .55; }
.review { position: relative; overflow: hidden; }
.wrap + .review { margin-top: 0; } /* band follows a padded wrap: its padding already spaces both sides equally */
.wrap:has(+ .review) .domains > .domain:last-child { margin-bottom: 0; }
.band-art { position: absolute; right: 1rem; top: 2.75rem; width: 210px; opacity: .95; pointer-events: none; }
.band-art svg { display: block; width: 100%; height: auto; }
.band-art .hero-nodes circle { fill: currentColor; stroke: none; }
@media (max-width: 860px) { .band-art { width: 104px; opacity: .45; } }
@media print { .footer-art, .band-art { display: none; } }
"""
if ".footer-art" not in page:
    j = _main_style_end(page)
    page = page[:j] + FOOTER_BAND_CSS + page[j:]
else:
    page = re.sub(r"(\.band-art \{[^}]*top: )[^;]+;", r"\g<1>2.75rem;", page, count=1)
    page = page.replace(".hero-art .hero-nodes { stroke-opacity: .28; }\n", "")
    page = re.sub(r"(\.band-art \{[^}]*width: )(?:150|170)px", r"\g<1>210px", page, count=1)
    page = re.sub(r"(\.band-art \{[^}]*opacity: )(?:\.7|\.8);", r"\g<1>.95;", page, count=1)
    if ".band-art .hero-nodes circle" not in page:
        page = page.replace(".band-art svg { display: block; width: 100%; height: auto; }",
                            ".band-art svg { display: block; width: 100%; height: auto; }\n.band-art .hero-nodes circle { fill: currentColor; stroke: none; }", 1)

ANIM_CSS = """
:root { --prose-measure: 48rem; } /* cloud-drift-measure */
:root[data-width="narrow"] { --prose-measure: 34rem; } /* cloud-drift-measure-narrow */
@media (max-width: 860px) { .hero-art { right: -.5rem; } } /* cloud-drift-mobile */
@keyframes cloud-drift { from { transform: translate3d(0,0,0); } to { transform: translate3d(22px,-11px,0); } }
@keyframes footer-drift { from { transform: translate3d(0,0,0); } to { transform: translate3d(10px,-4px,0); } }
.hero-art .drift-a { animation: cloud-drift 13s ease-in-out infinite alternate; }
.footer-art svg { animation: footer-drift 22s ease-in-out infinite alternate; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } .hero-art .drift-a, .footer-art svg { animation: none; } }
"""
_markers = ("cloud-drift", "footer-drift", "node-twinkle", ".drift-a", ".drift-b", "circle.tw")
page = "\n".join(ln for ln in page.split("\n") if not any(m in ln for m in _markers))
j = _main_style_end(page)
page = page[:j].rstrip("\n") + "\n" + ANIM_CSS.strip("\n") + "\n" + page[j:]
if ".domain:last-child" not in page:
    j = _main_style_end(page)
    page = page[:j] + "\n.domains { padding-bottom: clamp(2.5rem, 5vw, 4rem); }\n.domains > .domain:last-child { margin-bottom: clamp(2.5rem, 5vw, 4rem); }\n" + page[j:]
if ".hero > :not(.hero-art)" not in page:
    j = _main_style_end(page)
    page = page[:j] + "\n.hero > :not(.hero-art) { position: relative; }\n" + page[j:]
if 'class="footer-art"' in page:
    page = re.sub(r'<div class="footer-art"[^>]*>.*?</div>',
                  lambda m: '<div class="footer-art" aria-hidden="true">' + footer_svg() + "</div>",
                  page, count=1, flags=re.S)
else:
    page = page.replace('<footer class="site-footer">',
                        '<footer class="site-footer">\n  <div class="footer-art" aria-hidden="true">' + footer_svg() + "</div>", 1)
if 'class="band-art"' in page:
    page = re.sub(r'<span class="band-art"[^>]*>.*?</span>',
                  lambda m: '<span class="band-art" aria-hidden="true">' + cloud_svg() + "</span>",
                  page, count=1, flags=re.S)
else:
    page = page.replace('<section class="review" aria-labelledby="exam-traps">',
                        '<section class="review" aria-labelledby="exam-traps">\n  <span class="band-art" aria-hidden="true">' + cloud_svg() + "</span>", 1)

TOC_ROW = ('<li><a href="#resources-used-to-prep"><span class="toc-num">10</span>'
           '<span class="toc-label">Resources used to prep</span>'
           '<span class="toc-weight">Prep links</span></a></li>')
if page.count('href="#resources-used-to-prep"') == 0:
    m = re.search(r'(<li><a href="#exam-traps">.*?</li>)', page, re.S)
    assert m, "exam-traps TOC row not found"
    page = page.replace(m.group(1), TOC_ROW + "\n      " + m.group(1), 1)

if "<!-- resources:aif-c01:start -->" in page:
    page, n = re.subn(r"<!-- resources:aif-c01:start -->.*?<!-- resources:aif-c01:end -->", SECTION, page, flags=re.S)
    assert n == 1, "resources markers malformed"
else:
    page, n = re.subn(r'(</section>\s*)(</div>\s*</div>\s*<section class="review")', r"\1" + SECTION + r"\2", page, count=1)
    assert n == 1, "insertion point before the traps band not found"

ARTIFACTS_CSS = """
.cards, .quizlist { margin: 0; padding: 0; list-style: none; border-top: 1px solid var(--border); }
.cards li, .quizlist li { padding: 1rem 0; border-bottom: 1px solid var(--border); }
.card-q, .quiz-q { margin: 0; font-weight: 600; font-size: .95rem; line-height: 1.45; }
.cards p, .quizlist p { margin: .5rem 0 0; }
details { margin-top: .5rem; }
summary { cursor: pointer; font-size: .8rem; color: var(--muted); width: fit-content; }
summary:hover { color: var(--ink); }
details p { color: var(--muted); font-size: .9rem; line-height: 1.55; max-width: var(--prose-measure, 48rem); }
.options { margin: .5rem 0 0; padding: 0; list-style: none; color: var(--muted); font-size: .92rem; }
.options li { padding: .15rem 0; border: 0; }
.options li::before { content: "– "; color: var(--border-strong); }
audio { width: 100%; max-width: 34rem; margin-top: 1rem; display: block; }
.podcast-note { color: var(--muted); font-size: .9rem; max-width: var(--prose-measure, 48rem); }
@media print { details:not([open]) > :not(summary) { display: block; } }
"""

SRC_DIR = HERE / "aif-c01" / "source"
def _domain_section(num, sid, label, weight, inner):
    return (f'<section class="domain" aria-labelledby="{sid}">'
            f'<div class="domain-head"><span class="domain-num">{num}</span>'
            f'<h2 id="{sid}">{label}</h2><span class="weight">{weight}</span></div>{inner}</section>')

artifacts_blocks = []
toc_new = []
fc_path = SRC_DIR / "flashcards.md"
if fc_path.exists():
    fc = re.findall(r"\*\*(\d+)\. (.*?)\*\*\n\n(.*?)(?=\n\n\*\*\d+\.|\Z)", fc_path.read_text(), re.S)
    items = "".join(
        f'<li><p class="card-q">{n}. {inline_html(q.strip())}</p>'
        f'<details><summary>Answer</summary><p>{inline_html(a.strip())}</p></details></li>'
        for n, q, a in fc
    )
    artifacts_blocks.append(_domain_section("07", "flashcards", "Flashcards", f"{len(fc)} cards", f'<ol class="cards">{items}</ol>'))
    toc_new.append((f"{len(fc)} cards", '<li><a href="#flashcards"><span class="toc-num">07</span><span class="toc-label">Flashcards</span><span class="toc-weight">%s</span></a></li>' % f"{len(fc)} cards"))
qz_path = SRC_DIR / "quiz.md"
if qz_path.exists():
    quiz = re.findall(r"\*\*(\d+)\. ([^\n]*)\*\*\n\n((?:- [^\n]*\n)+)\n_Answer: ([^\n]*?)_(?:\n|\Z)", qz_path.read_text())
    items = []
    for n, q, opts, ans in quiz:
        olist = [o[2:].strip() for o in opts.strip().splitlines()]
        ohtml = "".join(f"<li>{esc(o)}</li>" for o in olist)
        items.append(f'<li><p class="quiz-q">{n}. {inline_html(q.strip())}</p><ul class="options">{ohtml}</ul>'
                     f'<details><summary>Answer</summary><p>{inline_html(ans.strip())}</p></details></li>')
    artifacts_blocks.append(_domain_section("08", "practice-quiz", "Practice quiz", f"{len(quiz)} questions", f'<ol class="quizlist">{"".join(items)}</ol>'))
    toc_new.append((f"{len(quiz)} questions", '<li><a href="#practice-quiz"><span class="toc-num">08</span><span class="toc-label">Practice quiz</span><span class="toc-weight">%s</span></a></li>' % f"{len(quiz)} questions"))
mp3_path = HERE / "aif-c01" / "aif-c01-podcast.mp3"
if mp3_path.exists():
    label = "Audio"
    try:
        import subprocess
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                              "-of", "csv=p=0", str(mp3_path)], capture_output=True, text=True, timeout=20).stdout.strip()
        secs = int(float(out))
        label = f"{secs // 60}:{secs % 60:02d}"
    except Exception:
        pass
    inner = ('<p class="podcast-note">A two-host walk-through of the five AIF-C01 domains and the pairs the exam loves to test.</p>'
             '<audio controls preload="metadata" src="aif-c01-podcast.mp3">'
             'Your browser does not support audio playback. <a href="aif-c01-podcast.mp3">Download the MP3</a>.</audio>')
    long_md = HERE / "aif-c01" / "source" / "podcast-long.md"
    if long_md.exists():
        inner += transcript_html(long_md.read_text())
    if (HERE / "aif-c01" / "aif-c01-podcast-short.mp3").exists():
        short_md = HERE / "aif-c01" / "source" / "podcast-short.md"
        short_t = transcript_html(short_md.read_text()) if short_md.exists() else ""
        inner += ('<details class="podcast-short"><summary>Short version (about 3 minutes)</summary>'
                  '<audio controls preload="metadata" src="aif-c01-podcast-short.mp3">'
                  'Your browser does not support audio playback. <a href="aif-c01-podcast-short.mp3">Download the MP3</a>.</audio>'
                  + short_t + '</details>')
    artifacts_blocks.append(_domain_section("09", "podcast", "Podcast", label, inner))
    toc_new.append((label, '<li><a href="#podcast"><span class="toc-num">09</span><span class="toc-label">Podcast</span><span class="toc-weight">%s</span></a></li>' % label))

if artifacts_blocks:
    # Canonical section order (scripts/README.md): domains, exam traps,
    # flashcards, practice quiz, podcast, resources last. Resources is
    # generated inside the domains container; move it into this block, last.
    res_m = re.search(r"<!-- resources:aif-c01:start -->.*?<!-- resources:aif-c01:end -->", page, re.S)
    if res_m:
        page = page[:res_m.start()] + page[res_m.end():]
        artifacts_blocks.append(res_m.group(0).strip())
    if ".cards" not in page:
        j = _main_style_end(page)
        page = page[:j] + ARTIFACTS_CSS + page[j:]
    if ".podcast-short" not in page:
        j = _main_style_end(page)
        page = page[:j] + "\n.podcast-short { margin-top: 1rem; max-width: 34rem; }\n.podcast-short summary { font-size: .85rem; }\n" + page[j:]
    if ".transcript" not in page:
        j = _main_style_end(page)
        page = page[:j] + ("\n.transcript { margin-top: .75rem; max-width: 34rem; }"
                           "\n.transcript summary { font-size: .85rem; color: var(--muted); width: fit-content; }"
                           "\n.transcript p { margin: .45rem 0 0; font-size: .9rem; line-height: 1.55; color: var(--muted); }"
                           "\n.transcript strong { color: var(--ink); }"
                           "\n@media print { .transcript:not([open]) > :not(summary) { display: block; } }\n") + page[j:]
    block = ("<!-- artifacts:aif-c01:start -->\n<div class=\"wrap\"><div class=\"domains\">\n"
             + "\n".join(artifacts_blocks) + "\n</div></div>\n<!-- artifacts:aif-c01:end -->")
    if "<!-- artifacts:aif-c01:start -->" in page:
        page, n = re.subn(r"<!-- artifacts:aif-c01:start -->.*?<!-- artifacts:aif-c01:end -->", block, page, flags=re.S)
        assert n == 1, "artifacts markers malformed"
    else:
        page = page.replace("</main>", block + "\n</main>", 1)
    # The TOC lists every section once, numbered, in canonical page order.
    page = page.replace(
        '<span class="toc-num">&mdash;</span><span class="toc-label">Exam traps</span>',
        '<span class="toc-num">06</span><span class="toc-label">Exam traps</span>',
    )
    for label, num in [("Exam traps", "06"), ("Flashcards", "07"), ("Practice quiz", "08"),
                       ("Podcast", "09"), ("Resources used to prep", "10")]:
        page = re.sub(r'(<span class="toc-num">)[^<]*(</span><span class="toc-label">' + re.escape(label) + r'</span>)',
                      rf'\g<1>{num}\g<2>', page)
    res_row = re.search(r'[ \t]*<li><a href="#resources-used-to-prep">.*?</li>\n', page, re.S)
    podcast_row = re.search(r'<li><a href="#podcast">.*?</li>', page, re.S)
    if res_row and podcast_row and res_row.start() < podcast_row.start():
        row = res_row.group(0).strip()
        page = page.replace(res_row.group(0), "", 1)
        page = page.replace(podcast_row.group(0), podcast_row.group(0) + "\n      " + row, 1)
    if 'href="#flashcards"' not in page:
        m = re.search(r'(<li><a href="#exam-traps">.*?</li>)', page, re.S)
        assert m, "exam-traps TOC row not found for artifacts"
        rows = "\n      ".join(row for _, row in toc_new if 'href="#podcast"' not in page)
        page = page.replace(m.group(1), m.group(1) + "\n      " + rows, 1)
    if 'href="#podcast"' not in page:
        m = re.search(r'<li><a href="#practice-quiz">.*?</li>', page, re.S)
        assert m, "practice-quiz TOC row not found for podcast"
        podcast_row = next(row for _, row in toc_new if 'href="#podcast"' in row)
        page = page.replace(m.group(0), m.group(0) + "\n      " + podcast_row, 1)

PAGE.write_text(page)
print("aif page updated:", PAGE, "bytes:", len(page))
