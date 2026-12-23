"""Logo-derived artwork: clouds made of neural-link nodes.

Points are sampled inside a union of circles (the brain-cloud outline) with
depth falloff: denser and smaller toward the core, sparser and larger at
the rim, plus a faint halo of dust points just outside the outline. Dot
size and opacity follow local density as well as depth. Edges link near
neighbours with distance-faded opacity. Two layers (back/front) drift
slowly in opposite phases via CSS (drift-a / drift-b); a subset of nodes
twinkles. A base arc of linked nodes sits under the hero cloud, echoing
the mark. Deterministic per variant; reduced-motion disables animation.
"""
import math
import random

def _depth(x, y, blobs):
    return max(r - math.hypot(x - bx, y - by) for bx, by, r in blobs)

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
    for bx, by, r in blobs:
        n = max(6, int(r * 0.5))
        for i in range(n):
            a = 2 * math.pi * i / n + rng.uniform(-0.05, 0.05)
            x, y = bx + r * math.cos(a), by + r * math.sin(a)
            d = _depth(x, y, blobs)
            if d >= -3:
                pts.append((x, y, max(d, 0.0), False))
    # Halo dust: just outside the outline, faint and unconnected.
    for bx, by, r in blobs:
        n = max(4, int(r * 0.22))
        for i in range(n):
            a = 2 * math.pi * i / n + rng.uniform(-0.08, 0.08)
            rr = r * rng.uniform(1.04, 1.22)
            x, y = bx + rr * math.cos(a), by + rr * math.sin(a)
            if _depth(x, y, blobs) < 0 and rng.random() < 0.55:
                pts.append((x, y, 0.0, True))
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
        delay = f' style="animation-delay:-{rng.uniform(0, 4):.1f}s"' if tw else ""
        parts.append(f'<circle{tw}{delay} cx="{px}" cy="{py}" r="{r:.1f}" fill-opacity="{op:.2f}"/>')
    return f'<g class="hero-nodes">{"".join(parts)}</g>'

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
    (95, 112, 40), (140, 82, 52), (190, 98, 44),
    (238, 98, 44), (286, 82, 52), (330, 112, 40),
    (118, 148, 42), (185, 160, 46), (248, 160, 46), (308, 148, 42),
    (150, 172, 38), (215, 178, 40), (278, 170, 38),
]

def hero_svg(variant: str) -> str:
    cfg = {
        "hub":     dict(step=29, seed=3, arc=(52, 368, 244)),
        "clf-c02": dict(step=24, seed=5, arc=(52, 368, 248)),
        "aif-c01": dict(step=21, seed=8, arc=(48, 372, 252)),
    }[variant]
    back = [(bx + 8, by - 6, r * 1.08) for bx, by, r in _BRAIN_BLOBS]
    return (
        '<svg class="hero-art" viewBox="0 0 420 300" fill="none" stroke="currentColor" '
        'stroke-linecap="round" aria-hidden="true" focusable="false">'
        f'<g class="drift-b">{_mesh_layer(back, cfg["seed"] + 40, cfg["step"] + 9, opacity_scale=0.45)}</g>'
        f'<g class="drift-a">{_mesh_layer(_BRAIN_BLOBS, cfg["seed"], cfg["step"])}</g>'
        + _base_arc(*cfg["arc"])
        + "</svg>"
    )

def cloud_svg() -> str:
    blobs = [(66, 64, 34), (118, 44, 42), (172, 50, 38), (222, 64, 34), (258, 76, 26), (120, 84, 32), (196, 86, 30)]
    return ('<svg viewBox="0 0 340 120" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh_layer(blobs, 11, 18) + "</svg>")

def footer_svg() -> str:
    blobs = [(92, 36, 16), (122, 29, 19), (150, 36, 16),
             (338, 38, 15), (366, 31, 18), (394, 38, 15),
             (606, 36, 16), (636, 29, 19), (664, 36, 16)]
    return ('<svg viewBox="0 0 720 72" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">' + _mesh_layer(blobs, 7, 14) + "</svg>")
