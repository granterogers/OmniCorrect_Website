"""Simplified small symbol (README fix 1): the C and a solid nib wedge only, no inner circle or slit.
Drawn on a 32-unit grid (favicon) and a 16-unit grid. The nib is kept apart from the C by a thin blue gap."""
import math, sys
BLUE = '#0143C5'
def f(v): return f'{v:.2f}'.rstrip('0').rstrip('.')
def pt(cx, cy, r, deg):
    a = math.radians(deg); return (cx + r * math.cos(a), cy - r * math.sin(a))
def nib(tip, back, wb, at, ws):
    """A nib along the axis tip -> back centre: wb = half-width at the back, ws = half-width at the shoulders (at = 0..1)."""
    ax, ay = back[0] - tip[0], back[1] - tip[1]; L = math.hypot(ax, ay); ux, uy = ax / L, ay / L; px, py = -uy, ux
    sh = (tip[0] + ax * at, tip[1] + ay * at)
    return [tip, (sh[0] - px * ws, sh[1] - py * ws), (back[0] - px * wb, back[1] - py * wb),
            (back[0] + px * wb, back[1] + py * wb), (sh[0] + px * ws, sh[1] + py * ws)]
def small(n, rx, c, r, stroke, a0, a1, nibpts, gap, round_=0.6, square=True, fg='#fff'):
    s0 = pt(c[0], c[1], r, a0); s1 = pt(c[0], c[1], r, a1)
    big = 1 if (a0 - a1) % 360 < 180 else 0  # the C goes the long way round, over the top and the left
    arc = f'M{f(s0[0])} {f(s0[1])}A{f(r)} {f(r)} 0 {big} 0 {f(s1[0])} {f(s1[1])}'
    poly = 'M' + ' '.join(f'{f(x)} {f(y)}' for x, y in nibpts) + 'Z'
    bg = f'<rect width="{n}" height="{n}" rx="{rx}" fill="{BLUE}"/>' if square else ''
    knock = f'<path d="{poly}" fill="{BLUE}" stroke="{BLUE}" stroke-width="{f(2 * gap + round_)}" stroke-linejoin="round"/>' if square else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n}" height="{n}">{bg}'
            f'<path d="{arc}" fill="none" stroke="{fg}" stroke-width="{f(stroke)}" stroke-linecap="round"/>{knock}'
            f'<path d="{poly}" fill="{fg}" stroke="{fg}" stroke-width="{f(round_)}" stroke-linejoin="round"/></svg>')
P32 = dict(n=32, rx=7, c=(16, 16), r=11.5, stroke=3, a0=58, a1=-30, gap=1.25,
           nibpts=nib(tip=(5, 27.5), back=(24.5, 8), wb=2.4, at=0.6, ws=3.4))
P16 = dict(n=16, rx=3.5, c=(8, 8), r=5, stroke=2, a0=62, a1=-30, gap=0.9, round_=0.4,
           nibpts=nib(tip=(2.2, 13.8), back=(12.4, 3.9), wb=1.3, at=0.6, ws=1.9))
if __name__ == '__main__':
    open(sys.argv[1] + '/symbol-32.svg', 'w').write(small(**P32)); open(sys.argv[1] + '/symbol-16.svg', 'w').write(small(**P16))
