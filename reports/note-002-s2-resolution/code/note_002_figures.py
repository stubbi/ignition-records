"""Figures for Ignition technical note 2, drawn as SVG with the site's colour tokens (var(--ink),
var(--dalpha), ...) so they follow light and dark mode when inlined in the report page.

    python analysis/note_002_figures.py <report folder>/data/note_002.json <report folder>/figures
"""

from __future__ import annotations

import json
import sys
from html import escape
from pathlib import Path

W = 720
FONT = 'font-family="IBM Plex Sans, system-ui, sans-serif"'


def sweep(d: dict) -> str:
    """The record's surface at every resolution tested: one dot per resolution, joined by a line."""
    pts = d["record"]["sweep"]
    h, ml, mr, mt, mb = 320, 64, 168, 22, 46
    lo, hi = 0.64, 0.70
    rs = [p["resolution"] for p in pts]
    X = lambda r: ml + (r - rs[0]) / (rs[-1] - rs[0]) * (W - ml - mr)  # noqa: E731
    Y = lambda v: mt + (hi - v) / (hi - lo) * (h - mt - mb)  # noqa: E731
    grid = "".join(
        f'<line x1="{ml}" x2="{W - mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="var(--rule)" stroke-width="1"/>'
        f'<text x="{ml - 8}" y="{Y(v) + 4:.1f}" text-anchor="end" font-size="12" fill="var(--muted)">{v:.2f}</text>'
        for v in (0.64, 0.66, 0.68, 0.70))
    ticks = "".join(
        f'<text x="{X(r):.1f}" y="{h - mb + 20}" text-anchor="middle" font-size="12" fill="var(--muted)">{r}</text>'
        f'<line x1="{X(r):.1f}" x2="{X(r):.1f}" y1="{h - mb}" y2="{h - mb + 5}" stroke="var(--muted)"/>' for r in rs)
    # the best score any other entry has on record, as a reference line
    other = max(r["official"] for r in d["rows"] if r["official_feasible"] and not r["selects_resolution"])
    ref = (f'<line x1="{ml}" x2="{W - mr}" y1="{Y(other):.1f}" y2="{Y(other):.1f}" stroke="var(--muted)" '
           f'stroke-width="1.5" stroke-dasharray="5 4"/>'
           f'<text x="{W - mr + 14}" y="{Y(other) + 4:.1f}" font-size="12" fill="var(--muted)">{other:.5f}: the best</text>'
           f'<text x="{W - mr + 14}" y="{Y(other) + 19:.1f}" font-size="12" fill="var(--muted)">entry that does not</text>'
           f'<text x="{W - mr + 14}" y="{Y(other) + 34:.1f}" font-size="12" fill="var(--muted)">select a resolution,</text>'
           f'<text x="{W - mr + 14}" y="{Y(other) + 49:.1f}" font-size="12" fill="var(--muted)">scored at 10</text>')
    path = "".join(f'{"M" if i == 0 else "L"}{X(p["resolution"]):.1f} {Y(p["score"]):.1f}' for i, p in enumerate(pts))
    dots, labels = [], []
    for p in pts:
        own = p["resolution"] == d["record"]["argmax"] and abs(p["score"] - d["record"]["official"]) < 1e-12
        x, y = X(p["resolution"]), Y(p["score"])
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if own else 4.5}" fill="var(--dalpha)" stroke="var(--paper)" '
                    f'stroke-width="2"><title>Resolution {p["resolution"]}: score {p["score"]:.5f}, largest violation '
                    f'{p["feasibility"]:.4f}</title></circle>')
        # a label goes above its dot unless it would then sit on the reference line or leave the plot
        below = p["resolution"] == rs[0] or -6 < (y - 12) - Y(other) < 16
        i = pts.index(p)
        rising = 0 < i < len(pts) - 1 and pts[i + 1]["score"] > p["score"]   # keep the label off a rising line
        last = p["resolution"] == rs[-1]
        # the last label goes to the right of its dot; one below a rising line goes to the right of the line
        anchor = "start" if last or (rising and below) else ("end" if rising else "middle")
        dx = 14 if last else (8 if anchor == "start" else (-8 if anchor == "end" else 0))
        labels.append(f'<text x="{x + dx:.1f}" y="{y + (4 if last else 22 if below else -10):.1f}" text-anchor="{anchor}" '
                      f'font-size="12" fill="var(--ink)">{p["score"]:.5f}{" (the record)" if own else ""}</text>')
    return (f'<svg viewBox="0 0 {W} {h}" role="img" {FONT} aria-label="Score of the S2 record surface at solver '
            f'resolutions {rs[0]} to {rs[-1]}: from {min(p["score"] for p in pts):.3f} to '
            f'{max(p["score"] for p in pts):.3f}">{grid}{ticks}'
            f'<line x1="{ml}" x2="{W - mr}" y1="{h - mb}" y2="{h - mb}" stroke="var(--ink)" stroke-width="1"/>'
            f'<text x="{(ml + W - mr) / 2:.1f}" y="{h - 6}" text-anchor="middle" font-size="12" fill="var(--muted)">'
            f'Resolution of the equilibrium (poloidal and toroidal modes)</text>'
            f'<text x="{ml}" y="12" font-size="12" fill="var(--muted)">Score of the same surface</text>'
            f'{ref}<path d="{path}" fill="none" stroke="var(--ink)" stroke-width="2"/>{"".join(dots)}{"".join(labels)}</svg>')


def pairs(d: dict) -> str:
    """Every entry that is feasible at resolution 10 or 14: its score at 10 (open) and at 14 (filled), joined."""
    rows = [r for r in d["rows"] if r["r10"] and r["r14"] and (r["r10"]["feasible"] or r["r14"]["feasible"])]
    rows.sort(key=lambda r: -max(r["r10"]["score"], r["r14"]["score"]))
    rh, ml, mr, mt = 17, 190, 96, 46
    h = mt + len(rows) * rh + 40
    lo = min(min(s for s in (r["r10"]["score"], r["r14"]["score"]) if s > 0) for r in rows)
    lo, hi = (int(lo * 20) / 20), 0.70
    X = lambda v: ml + (v - lo) / (hi - lo) * (W - ml - mr)  # noqa: E731
    vals, v = [], lo
    while v <= hi + 1e-9:
        vals.append(round(v, 2))
        v += 0.05
    grid = "".join(
        f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{mt - 6}" y2="{h - 34}" stroke="var(--rule)" stroke-width="1"/>'
        f'<text x="{X(v):.1f}" y="{h - 18}" text-anchor="middle" font-size="12" fill="var(--muted)">{v:.2f}</text>'
        for v in vals)
    key = (f'<circle cx="{ml + 6}" cy="14" r="4.5" fill="var(--paper)" stroke="var(--ink)" stroke-width="1.6"/>'
           f'<text x="{ml + 16}" y="18" font-size="12" fill="var(--ink)">resolution 10</text>'
           f'<circle cx="{ml + 118}" cy="14" r="4.5" fill="var(--dalpha)"/>'
           f'<text x="{ml + 128}" y="18" font-size="12" fill="var(--ink)">resolution 14</text>'
           f'<path d="M{ml + 226} 10l8 8M{ml + 234} 10l-8 8" stroke="var(--ink)" stroke-width="1.8"/>'
           f'<text x="{ml + 242}" y="18" font-size="12" fill="var(--ink)">infeasible at that resolution</text>')
    out = []
    for i, r in enumerate(rows):
        y = mt + i * rh + rh / 2
        a, b = r["r10"], r["r14"]
        tip = (f'{escape(r["solver"])}, {r["date"]} ({r["id"]}): {a["score"]:.5f} at resolution 10, '
               f'{b["score"]:.5f} at resolution 14' + ("; selects resolution 14" if r["selects_resolution"] else ""))
        short = r["solver"] if len(r["solver"]) <= 18 else r["solver"][:17] + "…"
        name = f'{escape(short)} {r["date"][2:]}'
        out.append(f'<text x="{ml - 12}" y="{y + 4:.1f}" text-anchor="end" font-size="12" fill="var(--ink)" '
                   f'font-weight="{600 if r["selects_resolution"] else 400}">{name}</text>')
        g = [f"<title>{tip}</title>"]
        if a["feasible"] and b["feasible"]:
            g.append(f'<line x1="{X(a["score"]):.1f}" x2="{X(b["score"]):.1f}" y1="{y:.1f}" y2="{y:.1f}" '
                     f'stroke="var(--ink)" stroke-width="1.6"/>')
        for res, p in ((10, a), (14, b)):
            if p["feasible"]:
                g.append(f'<circle cx="{X(p["score"]):.1f}" cy="{y:.1f}" r="4.5" '
                         + ('fill="var(--paper)" stroke="var(--ink)" stroke-width="1.6"/>' if res == 10
                            else 'fill="var(--dalpha)"/>'))
        if a["feasible"] != b["feasible"]:
            x = W - mr + 14
            g.append(f'<path d="M{x} {y - 4:.1f}l8 8M{x + 8} {y - 4:.1f}l-8 8" stroke="var(--ink)" stroke-width="1.8"/>'
                     f'<text x="{x + 14}" y="{y + 4:.1f}" font-size="11.5" fill="var(--ink)">at '
                     f'{14 if a["feasible"] else 10}</text>')
        out.append(f'<g>{"".join(g)}</g>')
    return (f'<svg viewBox="0 0 {W} {h}" role="img" {FONT} aria-label="Score of each S2 entry at resolution 10 and at '
            f'resolution 14. Names in bold select their own resolution with a coefficient of 1e-14.">{grid}{key}'
            f'{"".join(out)}</svg>')


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    (out / "record-by-resolution.svg").write_text(sweep(data))
    (out / "scores-at-10-and-14.svg").write_text(pairs(data))
    print("wrote", out / "record-by-resolution.svg", out / "scores-at-10-and-14.svg")
