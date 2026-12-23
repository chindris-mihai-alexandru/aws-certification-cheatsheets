"""Logo-derived artwork: clouds made of neural-link nodes.

Every motif is a constellation: points sampled inside a union of circles
(the brain-cloud outline) joined to their nearest neighbours, plus a base
arc of linked nodes. Deterministic per variant. Line art in currentColor
so it follows the page theme; placements are hero, traps-band corner, and
footer strip.
"""
import math
import random

def _inside(x, y, blobs, pad=1.0):
    return any((x - bx) ** 2 + (y - by) ** 2 <= (r * pad) ** 2 for bx, by, r in blobs)

def _dedupe(pts, min_dist=11):
    kept = []
    for px, py in pts:
        if all((px - qx) ** 2 + (py - qy) ** 2 >= min_dist ** 2 for qx, qy in kept):
            kept.append((px, py))
    return kept

def _mesh(blobs, seed, step, extra_pts=()):
    rng = random.Random(seed)
    pts = []
    # Boundary points along each circle, kept when on or inside the union.
    for bx, by, r in blobs:
        n = max(6, int(r * 0.5))
        for i in range(n):
            a = 2 * math.pi * i / n + rng.uniform(-0.05, 0.05)
            x, y = bx + r * math.cos(a), by + r * math.sin(a)
            if _inside(x, y, blobs, 1.03):
                pts.append((x, y))
    # Interior jittered grid.
    x0 = min(bx - r for bx, by, r in blobs)
    x1 = max(bx + r for bx, by, r in blobs)
    y0 = min(by - r for bx, by, r in blobs)
    y1 = max(by + r for bx, by, r in blobs)
    gy = y0
    row = 0
    while gy <= y1:
        gx = x0 + (step / 2 if row % 2 else 0)
        while gx <= x1:
            x, y = gx + rng.uniform(-4, 4), gy + rng.uniform(-4, 4)
            if _inside(x, y, blobs, 0.97):
                pts.append((x, y))
            gx += step
        gy += step * 0.86
        row += 1
    pts = _dedupe([(round(x), round(y)) for x, y in pts] + list(extra_pts))
    edges = []
    for i, (ax, ay) in enumerate(pts):
        near = sorted(((ax - bx) ** 2 + (ay - by) ** 2, j) for j, (bx, by) in enumerate(pts) if j != i)[:2]
        for dist, j in near:
            if j > i and dist < 58 ** 2:
                edges.append(f'<line x1="{ax}" y1="{ay}" x2="{pts[j][0]}" y2="{pts[j][1]}"/>')
    dots = "".join(f'<circle cx="{px}" cy="{py}" r="3.4"/>' for px, py in pts)
    return f'<g class="hero-nodes">{"".join(edges)}{dots}</g>'

def _base_arc(x0, x1, y, sag=22):
    pts = []
    for i in range(9):
        t = i / 8
        x = x0 + (x1 - x0) * t
        yy = y + sag * (1 - (2 * t - 1) ** 2)
        pts.append((round(x), round(yy)))
    lines = "".join(f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[i + 1][0]}" y2="{pts[i + 1][1]}"/>' for i in range(len(pts) - 1))
    dots = "".join(f'<circle cx="{px}" cy="{py}" r="3.2"/>' for px, py in pts)
    return f'<g class="hero-nodes">{lines}{dots}</g>'

_BRAIN_BLOBS = [
    (95, 108, 42), (142, 80, 52), (190, 96, 44),
    (238, 96, 44), (286, 80, 52), (332, 108, 42),
    (122, 142, 40), (185, 154, 44), (248, 154, 44), (305, 142, 40),
]

def hero_svg(variant: str) -> str:
    cfg = {
        "hub":     dict(step=32, seed=3, arc=(52, 368, 232)),
        "clf-c02": dict(step=27, seed=5, arc=(52, 368, 238)),
        "aif-c01": dict(step=23, seed=8, arc=(48, 372, 242)),
    }[variant]
    return (
        '<svg class="hero-art" viewBox="0 0 420 300" fill="none" stroke="currentColor" '
        'stroke-linecap="round" aria-hidden="true" focusable="false">'
        + _mesh(_BRAIN_BLOBS, cfg["seed"], cfg["step"])
        + _base_arc(*cfg["arc"])
        + "</svg>"
    )

def cloud_svg() -> str:
    blobs = [(66, 64, 34), (118, 44, 42), (172, 50, 38), (222, 64, 34), (258, 76, 26), (120, 84, 32), (196, 86, 30)]
    return ('<svg viewBox="0 0 340 120" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh(blobs, 11, 21) + "</svg>")

def footer_svg() -> str:
    blobs = [(84, 22, 15), (112, 16, 18), (142, 22, 15),
             (330, 24, 14), (358, 17, 17), (386, 24, 14),
             (600, 22, 15), (630, 16, 18), (660, 22, 15)]
    spares = [(240, 30), (268, 22), (492, 28), (520, 20)]
    return ('<svg viewBox="0 0 720 44" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh(blobs, 7, 17, extra_pts=spares) + "</svg>")
