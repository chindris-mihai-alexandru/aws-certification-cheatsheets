#!/usr/bin/env python3
"""Build assets/og.png (1200x630) for link unfurls, reusing the hero cloud mesh."""
from pathlib import Path

from hero_art import _HERO_BLOBS, _mesh, _trail

HERE = Path(__file__).resolve().parents[1]
# Pages set stroke on the root <svg>; a standalone image must stroke lines itself.
cloud = _mesh(_HERO_BLOBS, 5, 30, clip_y=196, max_dist=62, fill_opacity=0.05).replace(
    "<line ", '<line stroke="#57534c" stroke-linecap="round" '
)
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<rect width="1200" height="630" fill="#f7f6f2"/>
<g transform="translate(540,150) scale(1.4)" color="#57534c">{cloud}{_trail(5)}</g>
<text x="80" y="258" font-family="Instrument Sans, Helvetica, Arial, sans-serif" font-size="66" font-weight="700" fill="#211f1c">AWS Exam</text>
<text x="80" y="332" font-family="Instrument Sans, Helvetica, Arial, sans-serif" font-size="66" font-weight="700" fill="#211f1c">Cheat Sheets</text>
<rect x="82" y="366" width="56" height="3" fill="#211f1c"/>
<text x="80" y="414" font-family="Instrument Sans, Helvetica, Arial, sans-serif" font-size="27" fill="#626262">CLF-C02 · AIF-C01</text>
<text x="80" y="452" font-family="Instrument Sans, Helvetica, Arial, sans-serif" font-size="27" fill="#626262">Domains, traps, drills, podcasts</text>
<text x="80" y="566" font-family="Instrument Sans, Helvetica, Arial, sans-serif" font-size="20" fill="#8a867e">Made with SurfSense</text>
</svg>
"""
(HERE / "assets" / "og.svg").write_text(svg)
print("assets/og.svg written; render PNG with: rsvg-convert -w 1200 -h 630 assets/og.svg -o assets/og.png")
