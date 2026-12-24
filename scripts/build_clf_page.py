#!/usr/bin/env python3
"""Build the CLF-C02 static page from the SurfSense artifacts + the AIF page shell."""
import html
import json
import re
from pathlib import Path

from hero_art import cloud_svg, hero_svg
from inline_markdown import inline_html
from transcript import transcript_html

HERE = Path(__file__).resolve().parents[1]
AIF = (HERE / "aif-c01" / "index.html").read_text()
SITE = HERE / "clf-c02"
SITE.mkdir(exist_ok=True)

def grab(pattern, src, label):
    m = re.search(pattern, src, re.S)
    assert m, label
    return m.group(0)

style = grab(r"<style>(@font-face.*?)</style>", AIF, "style")
svg_defs = grab(r'<svg width="0".*?</svg>', AIF, "svg defs")
header = grab(r'<header class="site-header">.*?</header>', AIF, "header")
footer = grab(r'<footer class="site-footer">.*?</footer>', AIF, "footer")
toggle_script = grab(r"<script>\n\(\(\) => \{\n  const root.*?</script>", AIF, "toggle script")

toggle_script = toggle_script.replace("surfsense-aif-theme", "surfsense-clf-theme")

EXTRA_CSS = """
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
.domains { padding-bottom: clamp(2.5rem, 5vw, 4rem); }
.review + .domain { margin-top: 0; padding-top: calc(clamp(2.5rem, 5vw, 4rem) * 2); border-top: 0; }
.hero { position: relative; overflow: hidden; }
.hero-art { position: absolute; right: -1rem; top: 0; width: clamp(300px, 36vw, 440px); pointer-events: none; }
.hero-art .hero-nodes circle { fill: currentColor; stroke: none; }
.hero > :not(.hero-art) { position: relative; }
@media (max-width: 860px) { .hero-art { width: 240px; right: -.5rem; opacity: .7; } }
@media print { .hero-art { display: none; } }
.footer-art { width: min(100% - 3rem, 72rem); margin-inline: auto; padding-top: .5rem; }
.footer-art svg { display: block; width: 100%; height: auto; }
.footer-art .hero-nodes circle { fill: currentColor; stroke: none; fill-opacity: .55; }
.review { position: relative; overflow: hidden; }
.band-art { position: absolute; right: 1rem; top: 2.75rem; width: 210px; opacity: .95; pointer-events: none; }
.band-art svg { display: block; width: 100%; height: auto; }
@media (max-width: 860px) { .band-art { width: 104px; opacity: .45; } }
@media print { .footer-art, .band-art { display: none; } }
.podcast-short { margin-top: 1rem; max-width: 34rem; }
.podcast-short summary { font-size: .85rem; }
.transcript { margin-top: .75rem; max-width: 34rem; }
.transcript summary { font-size: .85rem; color: var(--muted); width: fit-content; }
.transcript p { margin: .45rem 0 0; font-size: .9rem; line-height: 1.55; color: var(--muted); }
.transcript strong { color: var(--ink); }
.band-art .hero-nodes circle { fill: currentColor; stroke: none; }
:root { --prose-measure: 48rem; }
:root[data-width="narrow"] { --prose-measure: 34rem; }
@keyframes cloud-drift { from { transform: translate3d(0,0,0); } to { transform: translate3d(22px,-11px,0); } }
@keyframes footer-drift { from { transform: translate3d(0,0,0); } to { transform: translate3d(10px,-4px,0); } }
.hero-art .drift-a { animation: cloud-drift 13s ease-in-out infinite alternate; }
.footer-art svg { animation: footer-drift 22s ease-in-out infinite alternate; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } .hero-art .drift-a, .footer-art svg { animation: none; } }
.domains > .domain:last-child { margin-bottom: clamp(2.5rem, 5vw, 4rem); }
body { min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; overflow-x: clip; }
main { flex: 1; }
.review { width: 100vw; margin-left: calc(50% - 50vw); }
.traps strong { color: var(--ink); }
.traps .trap-sub { display: block; margin-top: .2rem; }
@media print { .review { width: auto; margin-left: 0; } }
.res-intro { color: var(--muted); max-width: var(--prose-measure, 48rem); margin: 0 0 .5rem; }
.res-group h3 { font-size: .78rem; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); margin: 1.75rem 0 .25rem; }
.res-links { margin: 0; padding: 0; list-style: none; border-top: 1px solid var(--border); }
.res-links li { border-bottom: 1px solid var(--border); padding: .6rem 0; }
.res-note { display: block; margin-top: .15rem; font-size: .85rem; color: var(--muted); }
"""
style = style.replace("</style>", EXTRA_CSS + "</style>")

# ---------- parse cheat sheet ----------
md = (HERE / "clf-c02" / "source" / "cheatsheet.md").read_text()
sections = {}
current = None
item = None
for line in md.splitlines():
    h = re.match(r"## (.+)", line)
    if h:
        current = h.group(1).strip()
        sections[current] = []
        item = None
        continue
    if current is None or line.strip() in ("", "---"):
        continue
    top = re.match(r"- \*\*(.+?)\*\*:? ?(.*)", line)
    sub = re.match(r"\s+- \*\*(.+?)\*\*:? ?(.*)", line)
    sub2 = re.match(r"\s+- ([A-Z][^:*]+?): (.*)", line)
    pick = re.match(r"\s+\*(.+)\*", line)
    if top:
        item = {"name": top.group(1).strip(), "text": top.group(2).strip(), "pick": "", "subs": []}
        sections[current].append(item)
    elif sub and item is not None:
        item["subs"].append({"name": sub.group(1).strip(), "text": sub.group(2).strip(), "pick": ""})
    elif sub2 and item is not None:
        item["subs"].append({"name": sub2.group(1).strip(), "text": sub2.group(2).strip(), "pick": ""})
    elif pick and item is not None:
        target = item["subs"][-1] if item["subs"] and item["subs"][-1]["pick"] == "" and item["subs"][-1]["text"] else item
        if target["text"] and target is not item:
            target["pick"] = pick.group(1).strip()
        else:
            item["pick"] = pick.group(1).strip()

def esc(s):
    return html.escape(s, quote=False)

def term_li(name, text, pick):
    chunks = []
    if text:
        chunks.append(inline_html(text))
    if pick:
        chunks.append(f'<em>{inline_html(pick)}</em>' if not pick.startswith(("Pick", "Drill", "Trap")) else inline_html(pick))
    body = " ".join(chunks)
    return f'<li><span class="term">{esc(name)}</span><span class="def">{body}</span></li>'

def domain_terms(section_title):
    out = []
    for it in sections[section_title]:
        if it["subs"]:
            for s in it["subs"]:
                out.append(term_li(s["name"], s["text"], s["pick"]))
        else:
            out.append(term_li(it["name"], it["text"], it["pick"]))
    return "\n".join(out)

def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")

DOMAINS = [
    ("01", "Cloud Concepts", "24%", "Cloud Concepts (24%)"),
    ("02", "Security and Compliance", "30%", "Security and Compliance (30%)"),
    ("03", "Cloud Technology and Services", "34%", "Cloud Technology and Services (34%)"),
    ("04", "Billing, Pricing, and Support", "12%", "Billing, Pricing, and Support (12%)"),
]

toc_rows = "".join(
    f'<li><a href="#{slug(label)}"><span class="toc-num">{num}</span>'
    f'<span class="toc-label">{label}</span><span class="toc-weight">{weight}</span></a></li>'
    for num, label, weight, _ in DOMAINS
)
toc_rows += (
    '<li><a href="#exam-traps"><span class="toc-num">05</span><span class="toc-label">Exam traps</span><span class="toc-weight">Confusable pairs</span></a></li>'
    '<li><a href="#weak-topic-drills"><span class="toc-num">06</span><span class="toc-label">Weak-topic drills</span><span class="toc-weight">My gaps</span></a></li>'
    '<li><a href="#flashcards"><span class="toc-num">07</span><span class="toc-label">Flashcards</span><span class="toc-weight">20 cards</span></a></li>'
    '<li><a href="#practice-quiz"><span class="toc-num">08</span><span class="toc-label">Practice quiz</span><span class="toc-weight">10 questions</span></a></li>'
    '<li><a href="#podcast"><span class="toc-num">09</span><span class="toc-label">Podcast</span><span class="toc-weight">6 min</span></a></li>'
    '<li><a href="#resources-used-to-prep"><span class="toc-num">10</span><span class="toc-label">Resources used to prep</span><span class="toc-weight">Prep links</span></a></li>'
)

domains_html = ""
for num, label, weight, key in DOMAINS:
    domains_html += f"""
    <section class="domain" aria-labelledby="{slug(label)}">
      <div class="domain-head">
        <span class="domain-num">{num}</span>
        <h2 id="{slug(label)}">{label}</h2>
        <span class="weight">{weight}</span>
      </div>
      <ul class="terms">
{domain_terms(key)}
      </ul>
    </section>"""

# traps
trap_items = []
for it in sections["Exam Traps (Easy-to-Confuse Pairs)"]:
    lead = esc(it["name"]) + (f": {inline_html(it['text'])}" if it["text"] else "")
    subs = "".join(
        f'<span class="trap-sub">{esc(s["name"])}: {inline_html(s["text"])}</span>' for s in it["subs"]
    )
    pick = f'<span class="trap-sub"><em>{inline_html(it["pick"])}</em></span>' if it["pick"] else ""
    trap_items.append(f"<li><strong>{lead}</strong>{subs}{pick}</li>")
traps_html = "\n".join(trap_items)

# drills as a domain section
drills_html = f"""
    <section class="domain" aria-labelledby="weak-topic-drills">
      <div class="domain-head">
        <span class="domain-num">06</span>
        <h2 id="weak-topic-drills">Weak-topic drills</h2>
        <span class="weight">From Skill Builder gaps</span>
      </div>
      <ul class="terms">
{domain_terms("My Weak Topics (Drill Areas)")}
      </ul>
    </section>"""

# flashcards
fc_md = (HERE / "clf-c02" / "source" / "flashcards.md").read_text()
fc = re.findall(r"\*\*(\d+)\. (.*?)\*\*\n\n(.*?)(?=\n\n\*\*\d+\.|\Z)", fc_md, re.S)
fc = [(n, q.strip(), a.strip().replace("\n", " ")) for n, q, a in fc]
# correction: Beanstalk does manage the platform underneath
fc = [(n, q, a.replace("It does not manage the underlying OS or network configuration.",
                       "The platform underneath is managed for you.")) for n, q, a in fc]
cards_html = "\n".join(
    f'<li><p class="card-q">{n}. {inline_html(q)}</p>'
    f'<details><summary>Answer</summary><p>{inline_html(a)}</p></details></li>'
    for n, q, a in fc
)

# quiz
qz_md = (HERE / "clf-c02" / "source" / "quiz.md").read_text()
quiz = re.findall(r"\*\*(\d+)\. ([^\n]*)\*\*\n\n((?:- [^\n]*\n)+)\n_Answer: ([^\n]*?)_(?:\n|\Z)", qz_md)
quiz_items = []
for n, q, opts, ans in quiz:
    opts = [o[2:].strip() for o in opts.strip().splitlines()]
    if n == "7":  # correction: MGN, not Migration Hub, migrates servers
        ans = "AWS Application Migration Service (MGN)"
    opts_html = "".join(f"<li>{esc(o)}</li>" for o in opts)
    quiz_items.append(
        f'<li><p class="quiz-q">{n}. {inline_html(q.strip())}</p>'
        f'<ul class="options">{opts_html}</ul>'
        f'<details><summary>Answer</summary><p>{inline_html(ans.strip())}</p></details></li>'
    )
quiz_html = "\n".join(quiz_items)

toc_rows = toc_rows.replace("20 cards", f"{len(fc)} cards").replace("10 questions", f"{len(quiz)} questions")

RES = json.loads((HERE / "resources.json").read_text())["clf-c02"]
def res_group(g):
    items = "".join(
        f'<li><a href="{esc(l["url"])}" target="_blank" rel="noreferrer noopener">{esc(l["label"])}</a>'
        + (f'<span class="res-note">{esc(l["note"])}</span>' if l.get("note") else "") + "</li>"
        for l in g["links"]
    )
    return f'<div class="res-group"><h3>{esc(g["title"])}</h3><ul class="res-links">{items}</ul></div>'

resources_html = f"""
    <section class="domain" aria-labelledby="resources-used-to-prep">
      <div class="domain-head">
        <span class="domain-num">10</span>
        <h2 id="resources-used-to-prep">Resources used to prep</h2>
        <span class="weight">Prep links</span>
      </div>
      <p class="res-intro">{esc(RES["intro"])}</p>
      {''.join(res_group(g) for g in RES["groups"])}
    </section>"""

def _transcript(name):
    path = SITE / "source" / name
    return transcript_html(path.read_text()) if path.exists() else ""


long_transcript = _transcript("podcast-long.md")
short_block = ""
if (SITE / "clf-c02-podcast-short.mp3").exists():
    short_block = f"""<details class="podcast-short"><summary>Short version (about 3 minutes)</summary>
      <audio controls preload="metadata" src="clf-c02-podcast-short.mp3">
        Your browser does not support audio playback. <a href="clf-c02-podcast-short.mp3">Download the MP3</a>.
      </audio>
      {_transcript("podcast-short.md")}
      </details>
"""

PAGE = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f7f6f2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111113" media="(prefers-color-scheme: dark)">
<title>AWS Certified Cloud Practitioner CLF-C02 Cheat Sheet</title>
<meta name="description" content="CLF-C02 cheat sheet: the four exam domains, key AWS services, exam traps, weak-topic drills, flashcards, a practice quiz, and a podcast.">
<meta property="og:title" content="AWS Certified Cloud Practitioner CLF-C02 Cheat Sheet">
<meta property="og:description" content="The four CLF-C02 exam domains, key AWS services, and the traps to watch for.">
<meta property="og:type" content="article">
<meta property="og:url" content="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/clf-c02/">
<meta property="og:site_name" content="SurfSense">
<meta property="og:image" content="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="AWS Certified Cloud Practitioner CLF-C02 Cheat Sheet">
<meta name="twitter:description" content="The four CLF-C02 exam domains, key AWS services, and the traps to watch for.">
<meta name="twitter:image" content="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/assets/og.png">
<link rel="canonical" href="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/clf-c02/">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<script>
(() => {{
  try {{
    const theme = localStorage.getItem("surfsense-clf-theme");
    if (theme === "light" || theme === "dark") document.documentElement.dataset.theme = theme;
    if (localStorage.getItem("surfsense-text-width") === "narrow") document.documentElement.dataset.width = "narrow";
  }} catch {{}}
}})();
</script>
<noscript><style>.theme-toggle, #print-button, #width-toggle {{ display: none; }}</style></noscript>
{style}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{svg_defs}
{header}
<main id="main">
<div class="wrap">
  <section class="hero">
    {hero_svg("clf-c02")}
    <p class="eyebrow"><a href="../">All AWS exams</a></p>
    <p class="eyebrow">AWS Certified Cloud Practitioner · CLF-C02</p>
    <h1>CLF-C02 Cheat Sheet</h1>
    <p class="deck">Built from the <a href="https://aws.amazon.com/certification/certified-cloud-practitioner/" target="_blank" rel="noreferrer noopener">official CLF-C02 exam guide</a>. It covers the four exam domains and their weights, which service to pick for each job, the confusable pairs the exam loves to test, drills for weak topics, flashcards, a practice quiz, and a six-minute podcast.</p>
    <ul class="facts">
      <li>50 scored + 15 unscored questions</li>
      <li>Pass 700 / 1000</li>
      <li>Compensatory scoring</li>
      <li>Official guide, 2026</li>
    </ul>
    <p class="eyebrow toc-eyebrow">On this page</p>
    <ul class="toc">
{toc_rows}
    </ul>
  </section>
  <div class="domains">
{domains_html}
    <section class="review" aria-labelledby="exam-traps">
      <span class="band-art" aria-hidden="true">{cloud_svg()}</span>
      <div class="wrap">
        <p class="eyebrow">Review</p>
        <h2 id="exam-traps">Exam traps</h2>
        <ul class="traps">
{traps_html}
        </ul>
        <p class="check">When two options look right, the deciding word is usually in the question: <em>laptop</em>, <em>encrypted</em>, <em>7 hours</em>, <em>without EC2</em>.</p>
      </div>
    </section>
{drills_html}
    <section class="domain" aria-labelledby="flashcards">
      <div class="domain-head">
        <span class="domain-num">07</span>
        <h2 id="flashcards">Flashcards</h2>
        <span class="weight">{len(fc)} cards</span>
      </div>
      <ol class="cards">
{cards_html}
      </ol>
    </section>
    <section class="domain" aria-labelledby="practice-quiz">
      <div class="domain-head">
        <span class="domain-num">08</span>
        <h2 id="practice-quiz">Practice quiz</h2>
        <span class="weight">{len(quiz)} questions</span>
      </div>
      <ol class="quizlist">
{quiz_html}
      </ol>
    </section>
    <section class="domain" aria-labelledby="podcast">
      <div class="domain-head">
        <span class="domain-num">09</span>
        <h2 id="podcast">Podcast</h2>
        <span class="weight">6 min</span>
      </div>
      <p class="podcast-note">CLF-C02 Weak Spot Drills: a two-host walk-through of the weak topics — EC2 pricing, VPNs, Direct Connect, KMS, Organizations, migration services, shared responsibility, and Marketplace.</p>
      <audio controls preload="metadata" src="clf-c02-weak-spot-drills.mp3">
        Your browser does not support audio playback. <a href="clf-c02-weak-spot-drills.mp3">Download the MP3</a>.
      </audio>
      {long_transcript}
{short_block}    </section>
{resources_html}
  </div>
</div>
</main>
{footer}
{toggle_script}
</body>
</html>
"""

(SITE / "index.html").write_text(PAGE)
# The podcast MP3 already sits in clf-c02/; this script only rewrites index.html.

terms = PAGE.count('class="term"')
print(f"index.html bytes={len(PAGE)} terms={terms} flashcards={len(fc)} quiz={len(quiz)} traps={len(trap_items)}")
