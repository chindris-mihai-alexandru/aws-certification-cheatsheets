#!/usr/bin/env python3
"""Build the hub root page for aws-certification-cheatsheets from the AIF shell."""
import re
from pathlib import Path

from hero_art import hero_svg

HERE = Path(__file__).resolve().parents[1]
SRC = (HERE / "aif-c01" / "index.html").read_text()

def grab(pattern, label):
    m = re.search(pattern, SRC, re.S)
    assert m, label
    return m.group(0)

style = grab(r"<style>(@font-face.*?)</style>", "style")
svg_defs = grab(r'<svg width="0".*?</svg>', "svg defs")
header = grab(r'<header class="site-header">.*?</header>', "header")
footer = grab(r'<footer class="site-footer">.*?</footer>', "footer")
toggle_script = grab(r"<script>\n\(\(\) => \{\n  const root.*?</script>", "toggle script")

STICKY_CSS = """
body { min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; overflow-x: clip; }
main { flex: 1; }
"""
style = style.replace("</style>", STICKY_CSS + "</style>", 1)
ART_CSS = """
.hero { position: relative; overflow: hidden; }
.hero-art { position: absolute; right: -1rem; top: 0; width: clamp(300px, 36vw, 440px); pointer-events: none; }
.hero-art .hero-nodes circle { fill: currentColor; stroke: none; }
.hero > :not(.hero-art) { position: relative; }
@media (max-width: 860px) { .hero-art { width: 240px; right: -.5rem; opacity: .7; } }
@media print { .hero-art { display: none; } }
"""
if ".hero-art" not in style:
    style = style.replace("</style>", ART_CSS + "</style>", 1)
ANIM_CSS = """
:root { --prose-measure: 48rem; }
:root[data-width="narrow"] { --prose-measure: 34rem; }
@keyframes cloud-drift { from { transform: translate3d(0,0,0); } to { transform: translate3d(22px,-11px,0); } }
@keyframes footer-drift { from { transform: translate3d(0,0,0); } to { transform: translate3d(10px,-4px,0); } }
.hero-art .drift-a { animation: cloud-drift 13s ease-in-out infinite alternate; }
.footer-art svg { animation: footer-drift 22s ease-in-out infinite alternate; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } .hero-art .drift-a, .footer-art svg { animation: none; } }
"""
if "@keyframes cloud-drift " not in style:
    style = style.replace("</style>", ANIM_CSS + "</style>", 1)
toggle_script = toggle_script.replace("surfsense-aif-theme", "surfsense-hub-theme")

HUB_HERO = """  <section class="hero">
    {hero}
    <p class="eyebrow">AWS Certification</p>
    <h1>AWS Exam Cheat Sheets</h1>
    <p class="deck">One revision page for each AWS exam, built with SurfSense from the official exam guides. Each sheet covers the official domains and weights, key services, potential exam traps, and practice drills.</p>
    <ul class="facts">
      <li>AI Practitioner (AIF-C01)</li>
      <li>Cloud Practitioner (CLF-C02)</li>
      <li>More exams to follow</li>
    </ul>
    <p class="eyebrow toc-eyebrow">Exams</p>
    <ul class="toc">
      <li><a href="aif-c01/"><span class="toc-num">01</span><span class="toc-label">AWS Certified AI Practitioner</span><span class="toc-weight">AIF-C01</span></a></li>
      <li><a href="clf-c02/"><span class="toc-num">02</span><span class="toc-label">AWS Certified Cloud Practitioner</span><span class="toc-weight">CLF-C02</span></a></li>
    </ul>
    <p class="check">New sheets are added here as each exam is covered.</p>
  </section>""".replace("{hero}", hero_svg("hub"))

# Served for any missing address, at any depth, so its links are absolute.
NOT_FOUND_HERO = """  <section class="hero">
    {hero}
    <p class="eyebrow">404</p>
    <h1>Page not found</h1>
    <p class="deck">This address does not exist on the site. It may be an old link: the cheat sheets live on the exam pages below.</p>
    <p class="eyebrow toc-eyebrow">Where to go</p>
    <ul class="toc">
      <li><a href="/aws-certification-cheatsheets/"><span class="toc-num">01</span><span class="toc-label">All AWS exam cheat sheets</span><span class="toc-weight">Hub</span></a></li>
      <li><a href="/aws-certification-cheatsheets/clf-c02/"><span class="toc-num">02</span><span class="toc-label">Cloud Practitioner</span><span class="toc-weight">CLF-C02</span></a></li>
      <li><a href="/aws-certification-cheatsheets/aif-c01/"><span class="toc-num">03</span><span class="toc-label">AI Practitioner</span><span class="toc-weight">AIF-C01</span></a></li>
    </ul>
  </section>""".replace("{hero}", hero_svg("hub"))

PAGE = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f7f6f2" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#111113" media="(prefers-color-scheme: dark)">
<title>AWS Exam Cheat Sheets</title>
<meta name="description" content="Revision cheat sheets for AWS certification exams, made in SurfSense from the official exam guides.">
<meta property="og:title" content="AWS Exam Cheat Sheets">
<meta property="og:description" content="Revision cheat sheets for AWS certification exams, made in SurfSense from the official exam guides.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/">
<meta property="og:site_name" content="SurfSense">
<meta property="og:image" content="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="AWS Exam Cheat Sheets">
<meta name="twitter:description" content="Revision cheat sheets for AWS certification exams, made in SurfSense from the official exam guides.">
<meta name="twitter:image" content="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/assets/og.png">
<link rel="canonical" href="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<script>
(() => {{
  try {{
    const theme = localStorage.getItem("surfsense-hub-theme");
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
{HUB_HERO}
</div>
</main>
{footer}
{toggle_script}
</body>
</html>
"""

(HERE / "index.html").write_text(PAGE)
print("hub bytes:", len(PAGE))

NOT_FOUND = (
    PAGE.replace("<title>AWS Exam Cheat Sheets</title>", "<title>Page not found · AWS Exam Cheat Sheets</title>")
    .replace(HUB_HERO, NOT_FOUND_HERO)
    .replace('<link rel="canonical" href="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/">', "")
    .replace('href="favicon.svg"', 'href="/aws-certification-cheatsheets/favicon.svg"')
)
assert NOT_FOUND_HERO in NOT_FOUND, "404 hero not swapped"
(HERE / "404.html").write_text(NOT_FOUND)
print("404 bytes:", len(NOT_FOUND))
