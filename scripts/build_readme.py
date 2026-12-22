#!/usr/bin/env python3
"""Render README.md from resources.json (single source for page + README links)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
RES = json.loads((HERE / "resources.json").read_text())
BASE = "https://chindris-mihai-alexandru.github.io/aws-certification-cheatsheets"

def exam_block(key, title, blurb, extra=""):
    data = RES[key]
    lines = [f"## {title}", "", f"[SurfSense cheatsheet]({BASE}/{key}/){extra}", "", data["intro"], ""]
    for g in data["groups"]:
        lines += [f"### {g['title']}", ""]
        for l in g["links"]:
            note = f" ({l['note']})" if l.get("note") else ""
            lines.append(f"- [{l['label']}]({l['url']}){note}")
        lines.append("")
    return "\n".join(lines)

readme = f"""<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/surfsense-mark-dark.png">
  <img src="assets/surfsense-mark-light.png" alt="SurfSense" width="80" align="right">
</picture>
<a href="https://notebook.google.com/notebook/9db723f5-c789-40bf-ab89-7e15e17b16fb"><img src="assets/google-g.png" alt="Google Notebook" width="80" align="right"></a>

# AWS Exam Cheat Sheets

**AWS Certification revision pages**

One revision page per AWS exam, built with SurfSense from the official exam guides. Each sheet covers the exam domains with their weights, the key services, the traps examiners love, and drills for weak spots. Below each sheet you will also find the exact courses, plans, and practice tools I used to prepare, in case you want to follow the same path or borrow the bits that fit how you learn.

{exam_block("aif-c01", "AWS Certified AI Practitioner (AIF-C01)", "", extra=" and a [Google Notebook](https://notebook.google.com/notebook/9db723f5-c789-40bf-ab89-7e15e17b16fb)")}{exam_block("clf-c02", "AWS Certified Cloud Practitioner (CLF-C02)", "")}

New sheets are added here as each exam is covered.

License: MIT, see LICENSE. Build instructions for maintainers live in scripts/README.md.

Made with [SurfSense](https://www.surfsense.com).
"""
(HERE / "README.md").write_text(readme)
print("README.md bytes:", len(readme))
