"""Bespoke hero artwork inspired by the SurfSense mark: brain puffs, a wave, neural nodes.

One deterministic SVG per variant (hub / clf-c02 / aif-c01), line art in
currentColor so it follows the page theme. Drawn, not traced from the logo.
"""

def _wave(y, amp, phase, width=420):
    x0, x1 = 10, width - 10
    peaks = 3
    seg = (x1 - x0) / peaks
    d = f"M{x0},{y + amp * phase:.0f}"
    for i in range(peaks):
        cx = x0 + seg * (i + 0.5)
        d += f" C{cx:.0f},{y - amp:.0f} {cx + seg * 0.25:.0f},{y + amp:.0f} {x0 + seg * (i + 1):.0f},{y + amp * phase:.0f}"
    return d

def _puffs():
    # Scalloped brain top: two lobes with a centre gap, echoing the mark.
    left = "M38,118 C20,96 30,66 58,62 C58,38 84,24 104,36 C116,18 144,18 156,38 C176,28 198,44 196,68 C214,76 218,98 204,114"
    right = "M382,118 C400,96 390,66 362,62 C362,38 336,24 316,36 C304,18 276,18 264,38 C244,28 222,44 224,68 C206,76 202,98 216,114"
    return f'<path d="{left}"/><path d="{right}"/>'

def _nodes(seed, count):
    # Deterministic constellation in the lower-left, edges to nearest neighbours.
    pts = []
    x, y = 56.0, 196.0
    for i in range(count):
        pts.append((round(x), round(y)))
        x += 34 + (seed * (i + 3) * 7) % 22
        y += 14 - (seed * (i + 5) * 5) % 26
        if x > 210:
            x, y = 56 + (i % 3) * 26, y + 30
    edges = []
    for i, (ax, ay) in enumerate(pts):
        near = sorted(((ax - bx) ** 2 + (ay - by) ** 2, j) for j, (bx, by) in enumerate(pts) if j != i)[:2]
        for _, j in near:
            if j > i:
                edges.append(f'<line x1="{ax}" y1="{ay}" x2="{pts[j][0]}" y2="{pts[j][1]}"/>')
    wave_arc = '<path d="M52,262 C120,292 220,292 292,258" fill="none"/>'
    dots = "".join(f'<circle cx="{px}" cy="{py}" r="4.5"/>' for px, py in pts)
    return f'<g class="hero-nodes">{wave_arc}{"".join(edges)}{dots}</g>'

def hero_svg(variant: str) -> str:
    cfg = {
        "hub":    dict(waves=[(168, 16, 0.4, 0.34), (196, 12, -0.3, 0.22)], nodes=7, seed=3, curl_op=0.3),
        "clf-c02": dict(waves=[(166, 20, 0.5, 0.38), (198, 14, -0.4, 0.24), (226, 10, 0.3, 0.16)], nodes=9, seed=5, curl_op=0.34),
        "aif-c01": dict(waves=[(164, 22, -0.5, 0.36), (194, 16, 0.4, 0.26), (222, 12, -0.3, 0.18)], nodes=11, seed=8, curl_op=0.3),
    }[variant]
    waves = "".join(
        f'<path d="{_wave(y, amp, phase)}" fill="none" stroke-width="{3 if i == 0 else 2}" stroke-opacity="{op}"/>'
        for i, (y, amp, phase, op) in enumerate(cfg["waves"])
    )
    curl = (f'<path d="M318,120 C356,128 372,164 356,196 C344,220 314,228 296,210 C282,196 286,172 304,166" '
            f'fill="none" stroke-width="2.5" stroke-opacity="{cfg["curl_op"]}"/>')
    swoosh = ('<path d="M18,142 C110,96 210,88 296,116 C250,132 150,150 18,142 Z" fill="currentColor" fill-opacity="0.10"/>')
    return (
        '<svg class="hero-art" viewBox="0 0 420 300" fill="none" stroke="currentColor" '
        'stroke-linecap="round" aria-hidden="true" focusable="false">'
        f'<g stroke-width="2.5" stroke-opacity="0.30">{_puffs()}</g>'
        f'{swoosh}{waves}{curl}{_nodes(cfg["seed"], cfg["nodes"])}'
        "</svg>"
    )
