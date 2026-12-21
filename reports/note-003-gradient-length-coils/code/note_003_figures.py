"""Figures for Ignition technical note 3, drawn as SVG with the site's colour tokens so they follow light and dark
mode when inlined in the report page.

    python analysis/note_003_figures.py <report folder>/data/note_003.json <report folder>/figures
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

W = 720
FONT = 'font-family="IBM Plex Sans, system-ui, sans-serif"'


def bands(d: dict) -> str:
    """Field error of the published coil sets in bands of the gradient length: median and middle half, log scale."""
    bs = d["bands"]
    h, ml, mr, mt, mb = 360, 64, 20, 34, 64
    x0, x1 = 0.0, 15.0
    lo, hi = math.log10(0.05), math.log10(40)
    X = lambda v: ml + (v - x0) / (x1 - x0) * (W - ml - mr)  # noqa: E731
    Y = lambda pct: mt + (hi - math.log10(pct)) / (hi - lo) * (h - mt - mb)  # noqa: E731
    grid = "".join(
        f'<line x1="{ml}" x2="{W - mr}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="var(--rule)" stroke-width="1"/>'
        f'<text x="{ml - 8}" y="{Y(v) + 4:.1f}" text-anchor="end" font-size="12" fill="var(--muted)">{v:g}%</text>'
        for v in (0.1, 0.3, 1, 3, 10, 30))
    ticks = "".join(
        f'<text x="{X(v):.1f}" y="{h - mb + 20}" text-anchor="middle" font-size="12" fill="var(--muted)">{v}</text>'
        f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{h - mb}" y2="{h - mb + 5}" stroke="var(--muted)"/>'
        for v in (0, 2, 4, 6, 8, 10, 12, 15))
    marks = []
    for b in bs:
        xa, xb = X(b["from"]) + 5, X(b["to"]) - 5
        marks.append(
            f'<g><title>Gradient length {b["band"]}: median field error {b["median_pct"]:.2f}%, middle half '
            f'{b["q25_pct"]:.2f}% to {b["q75_pct"]:.2f}%, {b["coil_sets"]:,} coil sets</title>'
            f'<rect x="{xa:.1f}" y="{Y(b["q75_pct"]):.1f}" width="{xb - xa:.1f}" '
            f'height="{Y(b["q25_pct"]) - Y(b["q75_pct"]):.1f}" rx="3" fill="var(--dalpha)" fill-opacity="0.22"/>'
            f'<line x1="{xa:.1f}" x2="{xb:.1f}" y1="{Y(b["median_pct"]):.1f}" y2="{Y(b["median_pct"]):.1f}" '
            f'stroke="var(--dalpha)" stroke-width="3"/>'
            f'<text x="{(xa + xb) / 2:.1f}" y="{Y(b["q75_pct"]) - 7:.1f}" text-anchor="middle" font-size="12" '
            f'fill="var(--ink)">{b["median_pct"]:.2f}%</text></g>')
    s2 = d["s2"]
    a, z = s2["leading_min_gradient_length"], s2["record_gradient_length"]
    top3 = s2["largest_gradient_length_three_periods"]
    yb = h - mb + 34
    note = (f'<line x1="{X(a):.1f}" x2="{X(z):.1f}" y1="{yb}" y2="{yb}" stroke="var(--ink)" stroke-width="5"/>'
            f'<text x="{X(a) - 8:.1f}" y="{yb + 4}" text-anchor="end" font-size="12" fill="var(--ink)">'
            f'the five leading S2 entries, {a:.1f} to {z:.1f}, all with three field periods</text>'
            f'<line x1="{X(top3):.1f}" x2="{X(top3):.1f}" y1="{mt - 6}" y2="{h - mb}" stroke="var(--ink)" '
            f'stroke-width="1.2" stroke-dasharray="4 4"/>'
            f'<text x="{X(top3) - 6:.1f}" y="{mt + 6}" text-anchor="end" font-size="12" fill="var(--ink)">'
            f'largest value with three field periods in the data: {top3:.2f}</text>')
    return (f'<svg viewBox="0 0 {W} {h + 14}" role="img" {FONT} aria-label="Field error of published coil sets against '
            f'the gradient length of their boundary, in bands: the median falls from {bs[0]["median_pct"]:.1f} percent '
            f'to {bs[-1]["median_pct"]:.2f} percent and is nearly flat above 8">{grid}{ticks}'
            f'<line x1="{ml}" x2="{W - mr}" y1="{h - mb}" y2="{h - mb}" stroke="var(--ink)" stroke-width="1"/>'
            f'<text x="{ml}" y="14" font-size="12" fill="var(--muted)">Field error of the coil sets (median and middle '
            f'half), logarithmic scale</text>'
            f'<text x="{W - mr}" y="{h + 8}" text-anchor="end" font-size="12" fill="var(--muted)">Gradient length of the '
            f'boundary (the S2 objective)</text>{"".join(marks)}{note}</svg>')


def fifths(d: dict) -> str:
    """Share of coil sets that meet their three geometric requirements with a field error under 1 percent."""
    q = d["fifths"]
    bh, gap, ml, mr, mt = 22, 12, 150, 70, 30
    h = mt + len(q) * (bh + gap) + 8
    vmax = max(x["good_pct"] for x in q) * 1.1
    X = lambda v: ml + v / vmax * (W - ml - mr)  # noqa: E731
    out = [f'<text x="{ml}" y="14" font-size="12" fill="var(--muted)">Coil sets that meet all three geometric '
           f'requirements with a field error under 1%</text>']
    for i, x in enumerate(q):
        y = mt + i * (bh + gap)
        w = max(2.0, X(x["good_pct"]) - ml)
        out.append(f'<text x="{ml - 10}" y="{y + 15}" text-anchor="end" font-size="12.5" fill="var(--ink)">'
                   f'{x["from"]:.1f} to {x["to"]:.1f}</text>'
                   f'<path d="M{ml} {y}H{ml + w - 4:.1f}a4 4 0 0 1 4 4V{y + bh - 4}a4 4 0 0 1 -4 4H{ml}Z" '
                   f'fill="var(--dalpha)"><title>Gradient length {x["from"]:.2f} to {x["to"]:.2f}: {x["good_pct"]:.2f}% '
                   f'of {x["coil_sets"]:,} coil sets</title></path>'
                   f'<text x="{ml + w + 6:.1f}" y="{y + 15}" font-size="12" fill="var(--ink)">{x["good_pct"]:.1f}%</text>')
    out.append(f'<line x1="{ml}" x2="{ml}" y1="{mt - 4}" y2="{h - 6}" stroke="var(--ink)" stroke-width="1"/>'
               f'<text x="{ml - 10}" y="{mt - 10}" text-anchor="end" font-size="12" fill="var(--muted)">Gradient length</text>')
    return (f'<svg viewBox="0 0 {W} {h}" role="img" {FONT} aria-label="Share of coil sets meeting their requirements with '
            f'a field error under 1 percent, by fifth of the gradient length: from {q[0]["good_pct"]:.1f} to '
            f'{q[-1]["good_pct"]:.1f} percent">{"".join(out)}</svg>')


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    (out / "field-error-by-gradient-length.svg").write_text(bands(data))
    (out / "requirements-met-by-fifth.svg").write_text(fifths(data))
    print("wrote", out / "field-error-by-gradient-length.svg", out / "requirements-met-by-fifth.svg")
