"""Bespoke page artwork derived from the SurfSense mark's motifs.

Three reusable components, drawn as line art in currentColor:
- brain puffs: scalloped lobes with inner curls (top of the mark)
- wave: tapered swoosh with echo lines and a curl hook (centre of the mark)
- node mesh: connected dots on a base arc (bottom of the mark)

Placements are strategic and restrained: hero composition, a small puff
cluster in the exam-traps band corner, and a wave/node strip above the
footer. Variants differ per page by wave phase and mesh density.
"""

def _puffs(x0, y0, scale=1.0):
    # Two lobes of bumps along a baseline, centre gap; inner curls per lobe.
    def lobe(cx):
        bumps = [(0, 26), (34, 44), (72, 36), (108, 42), (138, 24)]
        d = f"M{cx},{y0}"
        for dx, r in bumps:
            d += f" a{r * scale:.0f},{r * scale:.0f} 0 0 1 {dx * scale:.0f},{-r * 0.55 * scale:.0f}"
        d += f" l{14 * scale:.0f},{26 * scale:.0f}"
        curls = ""
        for dx, dy in [(30, -18), (74, -26), (112, -14)]:
            curls += (f"M{cx + dx * scale:.0f},{y0 + dy * scale:.0f} "
                      f"a{11 * scale:.0f},{11 * scale:.0f} 0 1 1 {16 * scale:.0f},{-10 * scale:.0f} ")
        return d, curls
    left, lc = lobe(x0)
    right, rc = lobe(x0 + 168 * scale)
    return f'<path d="{left}"/><path d="{right}"/><path d="{lc}{rc}" stroke-width="1.6"/>'

def _nodes(seed, count, ox, oy):
    pts = []
    x, y = ox, oy
    for i in range(count):
        pts.append((round(x), round(y)))
        x += 30 + (seed * (i + 3) * 7) % 20
        y += 12 - (seed * (i + 5) * 5) % 24
        if x > ox + 150:
            x, y = ox + (i % 3) * 24, y + 34
    edges = []
    for i, (ax, ay) in enumerate(pts):
        near = sorted(((ax - bx) ** 2 + (ay - by) ** 2, j) for j, (bx, by) in enumerate(pts) if j != i)[:2]
        for _, j in near:
            if j > i:
                edges.append(f'<line x1="{ax}" y1="{ay}" x2="{pts[j][0]}" y2="{pts[j][1]}"/>')
    dots = "".join(f'<circle cx="{px}" cy="{py}" r="4"/>' for px, py in pts)
    arc = f'<path d="M{ox - 6},{oy + 66} C{ox + 70},{oy + 96} {ox + 170},{oy + 96} {ox + 238},{oy + 62}" fill="none"/>'
    return f'<g class="hero-nodes">{arc}{"".join(edges)}{dots}</g>'

def _wave(y, amp, phase, width=420):
    x0, x1 = 8, width - 8
    peaks = 3
    seg = (x1 - x0) / peaks
    d = f"M{x0},{y + amp * phase:.0f}"
    for i in range(peaks):
        cx = x0 + seg * (i + 0.5)
        d += f" C{cx:.0f},{y - amp:.0f} {cx + seg * 0.25:.0f},{y + amp:.0f} {x0 + seg * (i + 1):.0f},{y + amp * phase:.0f}"
    return d

def _swoosh():
    # Tapered filled wave: thin tail left, swelling middle, curl hook right.
    return ('<path d="M14,150 C90,104 180,92 262,108 C304,116 332,140 330,170 '
            'C328,196 304,210 282,200 C264,192 262,168 278,156 '
            'C214,150 120,158 14,150 Z" fill="currentColor" fill-opacity="0.12" stroke="none"/>')

def hero_svg(variant: str) -> str:
    cfg = {
        "hub":     dict(waves=[(196, 12, 0.4, 0.30), (224, 9, -0.3, 0.18)], nodes=8, seed=3, puffs=True),
        "clf-c02": dict(waves=[(194, 16, 0.5, 0.34), (222, 12, -0.4, 0.22), (248, 9, 0.3, 0.14)], nodes=10, seed=5, puffs=True),
        "aif-c01": dict(waves=[(192, 18, -0.5, 0.32), (220, 13, 0.4, 0.22), (246, 10, -0.3, 0.15)], nodes=12, seed=8, puffs=True),
    }[variant]
    waves = "".join(
        f'<path d="{_wave(y, amp, phase)}" fill="none" stroke-width="{2.5 if i == 0 else 1.8}" stroke-opacity="{op}"/>'
        for i, (y, amp, phase, op) in enumerate(cfg["waves"])
    )
    curl = ('<path d="M322,128 C356,140 368,172 350,200 C336,222 306,228 290,208 C278,193 284,170 302,164" '
            'fill="none" stroke-width="2.2" stroke-opacity="0.30"/>')
    puffs = f'<g stroke-width="2.4" stroke-opacity="0.28">{_puffs(36, 112)}</g>' if cfg["puffs"] else ""
    return (
        '<svg class="hero-art" viewBox="0 0 420 300" fill="none" stroke="currentColor" '
        'stroke-linecap="round" aria-hidden="true" focusable="false">'
        f'{puffs}{_swoosh()}{waves}{curl}{_nodes(cfg["seed"], cfg["nodes"], 52, 192)}'
        "</svg>"
    )

def puffs_svg() -> str:
    return ('<svg viewBox="0 0 340 120" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">'
            f'<g stroke-width="2.4" stroke-opacity="0.5">{_puffs(16, 96, 0.92)}</g></svg>')

def footer_svg() -> str:
    # Wide thin strip: two wave lines flowing into a node cluster at right.
    wave1 = _wave(20, 7, 0.4, width=720)
    wave2 = _wave(34, 5, -0.3, width=720)
    nodes = [(560, 12), (592, 26), (624, 14), (656, 28), (688, 16), (576, 34), (640, 36)]
    edges = [(0, 1), (1, 3), (2, 3), (3, 4), (1, 5), (3, 6), (5, 6), (0, 2)]
    lines = "".join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}"/>' for a, b in edges)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="3.2"/>' for x, y in nodes)
    return ('<svg viewBox="0 0 720 44" fill="none" stroke="currentColor" stroke-linecap="round" '
            'aria-hidden="true" focusable="false">'
            f'<path d="{wave1}" stroke-width="1.8" stroke-opacity="0.35"/>'
            f'<path d="{wave2}" stroke-width="1.5" stroke-opacity="0.2"/>'
            f'<g class="hero-nodes" stroke-opacity="0.4">{lines}{dots}</g></svg>')
