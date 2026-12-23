"""Logo-derived artwork: flat-bottomed clouds made of neural-link nodes.

The silhouette is the classic drawn cloud: a flat base with three bumps of
different heights on top. Inside, points sampled across the shape are
linked to their nearest neighbours; dot size and opacity follow depth
into the cloud and local density. One layer, one slow drift (CSS class
drift-a, disabled under prefers-reduced-motion). Deterministic.
"""
import math
import random

def _depth(x, y, blobs):
    best = -1e9
    for bx, by, rx, ry in blobs:
        q = math.hypot((x - bx) / rx, (y - by) / ry)
        best = max(best, (1.0 - q) * min(rx, ry))
    return best

def _fill_path(blobs, clip_y):
    """One flat-bottomed silhouette per cloud run, filled once (no compounding overlaps)."""
    x_lo = min(bx - rx for bx, by, rx, ry in blobs)
    x_hi = max(bx + rx for bx, by, rx, ry in blobs)
    runs, cur, x = [], [], x_lo
    while x <= x_hi:
        tops = [by - ry * math.sqrt(max(0.0, 1.0 - ((x - bx) / rx) ** 2))
                for bx, by, rx, ry in blobs if abs(x - bx) < rx]
        if tops:
            cur.append((round(x, 1), round(min(tops), 1)))
        elif cur:
            runs.append(cur)
            cur = []
        x += 2
    if cur:
        runs.append(cur)
    out = []
    for run in runs:
        pts = " L ".join(f"{px},{py}" for px, py in run)
        out.append(f"M {pts} L {run[-1][0]},{clip_y} L {run[0][0]},{clip_y} Z")
    return "".join(out)

def _mesh(blobs, seed, step, clip_y, max_dist=44, fill_opacity=0.05, r_scale=1.0):
    rng = random.Random(seed)
    pts = []  # (x, y, depth)
    # Boundary points only on the outer silhouette top (per-blob perimeters
    # would leave ring outlines buried inside the union).
    x_lo = min(bx - rx for bx, by, rx, ry in blobs)
    x_hi = max(bx + rx for bx, by, rx, ry in blobs)
    x = x_lo + 4
    while x <= x_hi - 4:
        tops = [by - ry * math.sqrt(max(0.0, 1.0 - ((x - bx) / rx) ** 2))
                for bx, by, rx, ry in blobs if abs(x - bx) < rx]
        if tops and min(tops) <= clip_y:
            pts.append((x + rng.uniform(-2, 2), min(tops) + rng.uniform(-2, 2), 0.0))
        x += step * 0.45
    x0 = min(bx - rx for bx, by, rx, ry in blobs)
    x1 = max(bx + rx for bx, by, rx, ry in blobs)
    y0 = min(by - ry for bx, by, rx, ry in blobs)
    gy = y0
    row = 0
    while gy <= clip_y:
        gx = x0 + (step / 2 if row % 2 else 0)
        while gx <= x1:
            x, y = gx + rng.uniform(-4, 4), gy + rng.uniform(-4, 4)
            d = _depth(x, y, blobs)
            if d > 0 and y <= clip_y and rng.random() < min(1.0, 0.40 + d / 24.0):
                pts.append((x, y, d))
            gx += step
        gy += step * 0.86
        row += 1
    # Flat base line: linked points along the clip edge.
    bx0 = min(bx - rx for bx, by, rx, ry in blobs) + 26
    bx1 = max(bx + rx for bx, by, rx, ry in blobs) - 26
    x = bx0
    while x <= bx1:
        pts.append((x, clip_y + rng.uniform(-1.5, 1.5), 0.0))
        x += step * 1.15
    best = {}
    for x, y, d in pts:
        key = (round(x), round(y))
        if key not in best or d > best[key][2]:
            best[key] = (round(x), round(y), d)
    pts = list(best.values())
    kept = []
    for p in pts:
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 >= 100 for q in kept):
            kept.append(p)
    pts = kept
    parts = []
    if fill_opacity > 0:
        parts.append(f'<path d="{_fill_path(blobs, clip_y)}" fill="currentColor" fill-opacity="{fill_opacity}" stroke="none"/>')
    for i, (ax, ay, _da) in enumerate(pts):
        near = sorted(((ax - bx) ** 2 + (ay - by) ** 2, j) for j, (bx, by, _) in enumerate(pts) if j != i)[:2]
        for dist, j in near:
            if j > i and dist < max_dist ** 2:
                op = max(0.10, 0.52 - math.sqrt(dist) / 130.0)
                parts.append(f'<line x1="{ax}" y1="{ay}" x2="{pts[j][0]}" y2="{pts[j][1]}" stroke-opacity="{op:.2f}"/>')
    top_y = min(by - ry for bx, by, rx, ry in blobs)
    for px, py, d in pts:
        dens = sum(1 for qx, qy, _ in pts if (px - qx) ** 2 + (py - qy) ** 2 <= 34 ** 2)
        t = min(1.0, d / 30.0)
        r = max(1.1 * r_scale, ((3.2 - 1.7 * t) * (1.18 - 0.09 * min(dens, 6)) + rng.uniform(-0.35, 0.35)) * r_scale)
        shade = 1.0 - 0.22 * max(0.0, min(1.0, (py - top_y) / max(1.0, clip_y - top_y)))
        op = min(0.9, (0.30 + 0.48 * t) * (0.82 + 0.05 * min(dens, 6))) * shade
        parts.append(f'<circle cx="{px}" cy="{py}" r="{r:.1f}" fill-opacity="{op:.2f}"/>')
    return f'<g class="hero-nodes">{"".join(parts)}</g>'

_HERO_BLOBS = [
    (210, 162, 185, 32),
    (115, 132, 32, 32), (190, 112, 46, 46), (268, 124, 38, 38), (322, 142, 24, 24),
]

def _trail(seed, x0=330, y0=150):
    # Sparse unconnected nodes trailing down-right: the cloud dissolving with wind.
    rng = random.Random(seed + 99)
    parts = []
    for i in range(14):
        x = round(x0 + i * 7 + rng.uniform(-4, 4))
        y = round(y0 + i * 3 + rng.uniform(-6, 6))
        op = max(0.04, 0.26 - i * 0.018)
        parts.append(f'<circle cx="{x}" cy="{y}" r="{max(1.0, 2.0 - i * 0.09):.1f}" fill-opacity="{op:.2f}"/>')
    return f'<g class="hero-nodes">{"".join(parts)}</g>'

def hero_svg(variant: str) -> str:
    step = {"hub": 34, "clf-c02": 30, "aif-c01": 28}[variant]
    seed = {"hub": 3, "clf-c02": 5, "aif-c01": 8}[variant]
    return (
        '<svg class="hero-art" viewBox="-30 -15 505 235" fill="none" stroke="currentColor" '
        'stroke-linecap="round" aria-hidden="true" focusable="false">'
        f'<g class="drift-a">{_mesh(_HERO_BLOBS, seed, step, clip_y=196, max_dist=62, fill_opacity=0.05)}{_trail(seed)}</g>'
        "</svg>"
    )

def cloud_svg() -> str:
    blobs = [(170, 82, 115, 22), (92, 68, 26, 26), (146, 52, 34, 34), (222, 64, 28, 28), (266, 82, 17, 17)]
    return ('<svg viewBox="0 0 340 120" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh(blobs, 11, 22, clip_y=100, max_dist=52, fill_opacity=0.05, r_scale=1.7) + "</svg>")

def footer_svg() -> str:
    blobs = []
    for cx in (110, 362, 614):
        blobs += [(cx, 40, 52, 12), (cx - 28, 35, 12, 12), (cx - 4, 27, 16, 16), (cx + 26, 34, 13, 13)]
    wisps = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.7" fill-opacity="0.30"/>'
        for x, y in [(205, 40), (232, 33), (259, 38), (455, 36), (482, 29), (509, 34)]
    )
    return ('<svg viewBox="0 0 720 56" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh(blobs, 7, 14, clip_y=46, max_dist=34)
            + f'<g class="hero-nodes">{wisps}</g></svg>')
