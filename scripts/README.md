# Page generators (maintainer notes)

The published pages are generated from committed sources. End users never need this file; it exists so the site stays rebuildable.

Run from the repo root, in any order (each script is independent and idempotent):

    python3 scripts/build_hub.py            # index.html from the AIF-C01 shell
    python3 scripts/build_clf_page.py       # clf-c02/index.html from clf-c02/source/*.md + resources.json
    python3 scripts/build_aif_resources.py  # updates aif-c01/index.html deck, footer, resources, hero mark
    python3 scripts/build_readme.py         # README.md from resources.json

Section order is canonical on every exam page, and the builders enforce it:
exam domains in official-guide order, then Exam traps, Weak-topic drills
(where the exam has them), Flashcards, Practice quiz, Podcast, and
Resources used to prep last. Sections are numbered sequentially in that
order, in the table of contents and in the section heads. A new exam page
follows the same sequence; the CLF builder's page template and the AIF
builder's resources relocation are the enforcement points.

Inputs:

- `resources.json`: prep links shared by both exam pages and the README (single source).
- `clf-c02/source/*.md`: exported SurfSense artifact markdown for the CLF-C02 page.
- `aif-c01/index.html`: maintained static page; the AIF script updates only its shared parts.
- `assets/`: SurfSense mark PNGs used by the README and the hero watermark.
- `clf-c02/clf-c02-weak-spot-drills.mp3`: full-length podcast audio (regenerated in SurfSense, then copied here).
- `clf-c02/clf-c02-podcast-short.mp3`: short podcast version, included by the CLF builder only when the file exists.
- `clf-c02/source/podcast-*.md`, `aif-c01/source/podcast-*.md`: podcast scripts, rendered as transcripts by the shared `scripts/transcript.py`.
- `assets/og.png`: link-unfurl image; regenerate with `scripts/build_og_image.py` then `rsvg-convert -w 1200 -h 630 assets/og.svg -o assets/og.png`.
