#!/usr/bin/env python3
"""Build the hub root page for aws-certification-cheatsheets from the AIF shell."""
import re
from pathlib import Path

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

note = ('Made with <a href="https://www.surfsense.com" target="_blank" '
        'rel="noreferrer noopener">SurfSense</a>.')
footer = re.sub(r'<p class="footer-note">.*?</p>', f'<p class="footer-note">{note}</p>', footer, flags=re.S)
STICKY_CSS = """
body { min-height: 100vh; min-height: 100dvh; display: flex; flex-direction: column; }
main { flex: 1; }
"""
style = style.replace("</style>", STICKY_CSS + "</style>", 1)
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
style = style.replace("</style>", HERO_CSS + "</style>", 1)
toggle_script = toggle_script.replace("surfsense-aif-theme", "surfsense-hub-theme")

PAGE = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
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
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="AWS Exam Cheat Sheets">
<meta name="twitter:description" content="Revision cheat sheets for AWS certification exams, made in SurfSense from the official exam guides.">
<link rel="canonical" href="https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets/">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<script>
(() => {{
  try {{
    const theme = localStorage.getItem("surfsense-hub-theme");
    if (theme === "light" || theme === "dark") document.documentElement.dataset.theme = theme;
  }} catch {{}}
}})();
</script>
<noscript><style>.theme-toggle, #print-button {{ display: none; }}</style></noscript>
{style}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{svg_defs}
{header}
<main id="main">
<div class="wrap">
  <section class="hero">
    <span class="hero-mark" aria-hidden="true"><img class="mark-light" src="assets/surfsense-mark-light.png" alt=""><img class="mark-dark" src="assets/surfsense-mark-dark.png" alt=""></span>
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
  </section>
</div>
</main>
{footer}
{toggle_script}
</body>
</html>
"""

(HERE / "index.html").write_text(PAGE)
print("hub bytes:", len(PAGE))
