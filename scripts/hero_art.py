"""Logo-derived artwork: flat-bottomed clouds made of neural-link nodes.

Points are sampled inside a union of ellipses and circles (a cumulus
silhouette: billowing top, flat base), denser and smaller toward the core,
sparser and larger at the rim, with faint halo dust just outside the
outline. Dot size and opacity follow depth and local density. Edges link
near neighbours with distance-faded opacity. Two layers (back/front) drift
slowly in opposite phases via CSS (drift-a / drift-b) and a subset of
nodes twinkles; reduced-motion disables all of it. Deterministic.
"""
import math
import random

def _depth(x, y, blobs):
    best = -1e9
    for bx, by, rx, ry in blobs:
        q = math.hypot((x - bx) / rx, (y - by) / ry)
        best = max(best, (1.0 - q) * min(rx, ry))
    return best

def _dedupe(pts, min_dist=10):
    kept = []
    for p in pts:
        px, py = p[0], p[1]
        hit = next((i for i, q in enumerate(kept) if (px - q[0]) ** 2 + (py - q[1]) ** 2 < min_dist ** 2), None)
        if hit is None:
            kept.append(p)
        elif len(p) > 2 and p[2] > kept[hit][2]:
            kept[hit] = p
    return kept

def _mesh_layer(blobs, seed, step, opacity_scale=1.0):
    rng = random.Random(seed)
    pts = []  # (x, y, depth, halo)
    for bx, by, rx, ry in blobs:
        n = max(6, int((rx + ry) * 0.28))
        for i in range(n):
            a = 2 * math.pi * i / n + rng.uniform(-0.05, 0.05)
            x, y = bx + rx * math.cos(a), by + ry * math.sin(a)
            d = _depth(x, y, blobs)
            if d >= -3:
                pts.append((x, y, max(d, 0.0), False))
    for bx, by, rx, ry in blobs:
        if ry >= rx * 0.9:
            continue  # halo only on the billowing top/sides, not the flat base span
        n = max(4, int(rx * 0.16))
        for i in range(n):
            a = rng.uniform(0, 2 * math.pi)
            if math.sin(a) > 0.55:
                continue  # below the centreline is the flat base; keep dust above
            x, y = bx + rx * rng.uniform(1.04, 1.22) * math.cos(a), by + ry * rng.uniform(1.04, 1.22) * math.sin(a)
            if _depth(x, y, blobs) < 0 and rng.random() < 0.55:
                pts.append((x, y, 0.0, True))
    x0 = min(bx - rx for bx, by, rx, ry in blobs)
    x1 = max(bx + rx for bx, by, rx, ry in blobs)
    y0 = min(by - ry for bx, by, rx, ry in blobs)
    y1 = max(by + ry for bx, by, rx, ry in blobs)
    gy = y0
    row = 0
    while gy <= y1:
        gx = x0 + (step / 2 if row % 2 else 0)
        while gx <= x1:
            x, y = gx + rng.uniform(-4, 4), gy + rng.uniform(-4, 4)
            d = _depth(x, y, blobs)
            if d > 0 and rng.random() < min(1.0, 0.30 + d / 26.0):
                pts.append((x, y, d, False))
            gx += step
        gy += step * 0.86
        row += 1
    best = {}
    for x, y, d, halo in pts:
        key = (round(x), round(y))
        cand = (round(x), round(y), d, halo)
        if key not in best or (best[key][3] and not halo) or d > best[key][2]:
            best[key] = cand
    pts = _dedupe(list(best.values()))
    solid = [p for p in pts if not p[3]]
    parts = []
    for i, (ax, ay, _da, _ha) in enumerate(solid):
        near = sorted(((ax - bx) ** 2 + (ay - by) ** 2, j) for j, (bx, by, _, _) in enumerate(solid) if j != i)[:2]
        for dist, j in near:
            if j > i and dist < 58 ** 2:
                op = max(0.10, 0.52 - math.sqrt(dist) / 130.0) * opacity_scale
                parts.append(f'<line x1="{ax}" y1="{ay}" x2="{solid[j][0]}" y2="{solid[j][1]}" stroke-opacity="{op:.2f}"/>')
    for i, (px, py, d, halo) in enumerate(pts):
        dens = sum(1 for qx, qy, _, _ in solid if (px - qx) ** 2 + (py - qy) ** 2 <= 34 ** 2)
        t = min(1.0, d / 30.0)
        if halo:
            r, op = 1.1, 0.16 * opacity_scale
        else:
            r = max(1.1, (3.2 - 1.7 * t) * (1.18 - 0.09 * min(dens, 6)) + rng.uniform(-0.35, 0.35))
            op = min(0.9, (0.30 + 0.48 * t) * (0.82 + 0.05 * min(dens, 6))) * opacity_scale
        tw = ' class="tw"' if not halo and (i * 7 + seed) % 6 == 0 else ""
        delay = f' style="animation-delay:-{rng.uniform(0, 3.5):.1f}s"' if tw else ""
        parts.append(f'<circle{tw}{delay} cx="{px}" cy="{py}" r="{r:.1f}" fill-opacity="{op:.2f}"/>')
    return f'<g class="hero-nodes">{"".join(parts)}</g>'

_BRAIN_BLOBS = [
    (210, 160, 190, 44),
    (92, 118, 40, 40), (138, 88, 54, 54), (192, 102, 46, 46),
    (242, 86, 52, 52), (296, 106, 44, 44), (330, 132, 34, 34),
    (130, 150, 42, 42), (200, 160, 46, 46), (270, 150, 42, 42),
]

def hero_svg(variant: str) -> str:
    cfg = {
        "hub":     dict(step=29, seed=3),
        "clf-c02": dict(step=24, seed=5),
        "aif-c01": dict(step=21, seed=8),
    }[variant]
    back = [(bx + 8, by - 6, rx * 1.08, ry * 1.08) for bx, by, rx, ry in _BRAIN_BLOBS]
    return (
        '<svg class="hero-art" viewBox="0 0 420 300" fill="none" stroke="currentColor" '
        'stroke-linecap="round" aria-hidden="true" focusable="false">'
        f'<g class="drift-b">{_mesh_layer(back, cfg["seed"] + 40, cfg["step"] + 9, opacity_scale=0.45)}</g>'
        f'<g class="drift-a">{_mesh_layer(_BRAIN_BLOBS, cfg["seed"], cfg["step"])}</g>'
        "</svg>"
    )

def cloud_svg() -> str:
    blobs = [(170, 80, 150, 30),
             (66, 62, 32, 32), (118, 42, 40, 40), (172, 50, 36, 36), (222, 62, 32, 32), (256, 74, 24, 24)]
    return ('<svg viewBox="0 0 340 120" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh_layer(blobs, 11, 18) + "</svg>")

def footer_svg() -> str:
    blobs = []
    for cx in (110, 362, 614):
        blobs += [(cx, 42, 52, 13), (cx - 26, 34, 15, 15), (cx, 28, 18, 18), (cx + 26, 34, 15, 15)]
    return ('<svg viewBox="0 0 720 72" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh_layer(blobs, 7, 14) + "</svg>")
