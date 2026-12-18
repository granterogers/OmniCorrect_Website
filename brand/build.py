"""Build every OmniCorrect logo file from the master symbol and the outlined wordmark (TRACKER W2).

    npm run brand            # = python3 brand/build.py --install (needs: pip install fonttools uharfbuzz pillow)

- Master: brand/omnicorrect-symbol.svg, a copy of research/brand/source/omnicorrect-symbol.svg in the commercialisation
  repo (a white C with a pen nib on a blue rounded square). Large sizes use it as drawn.
- Small sizes (16 and 32 px): small.py, the C and a solid nib only (research/brand/README.md, fix 1).
- Wordmark: "OmniCorrect" in Inter SemiBold (@fontsource/inter, SIL Open Font License 1.1), shaped with HarfBuzz
  (kerning on), tracked -1%, converted to outlines, brand blue #0143C5 (README fix 2). No font is needed to show any of
  the files.
- PNGs are rendered with resvg (the site's @resvg/resvg-js) by render.cjs.

Writes brand/out/site and brand/out/brand. --install copies the site files into public/, public/press/ and
src/assets/brand/; copy brand/out/brand/ to research/brand/final/ (and social/) in the commercialisation repo by hand.
"""
import json
import math
import os
import re
import struct
import subprocess
import sys

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

sys.path.insert(0, os.path.dirname(__file__))
from small import P16, P32, small  # noqa: E402

BLUE = '#0143C5'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INSTALL = '--install' in sys.argv
args = [a for a in sys.argv[1:] if a != '--install']
master_file = args[0] if len(args) > 0 else os.path.join(HERE, 'omnicorrect-symbol.svg')
font_dir = args[1] if len(args) > 1 else os.path.join(ROOT, 'node_modules', '@fontsource', 'inter', 'files')
OUT = args[2] if len(args) > 2 else os.path.join(HERE, 'out')
for d in ('site', 'brand', 'tmp'):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)


def f(v):
    return f'{v:.2f}'.rstrip('0').rstrip('.')


# ---- master symbol: the square and the glyph, in the master's own units ------------------------------------------
src = open(master_file, encoding='utf-8').read()
inner = re.search(r'<g transform="[^"]*">(.*)</g>', src, re.S).group(1)
rect = re.search(r'<rect x="(\d+)" y="(\d+)" width="(\d+)" height="(\d+)" rx="(\d+)"[^>]*/>', inner)
SX, SY, SW, SH, SRX = map(float, rect.groups())                      # 290 38 956 949 209
glyph = inner.replace(rect.group(0), '').strip()                     # white C + nib, then the blue slit and nib hole
glyph = re.sub(r'\n\s*', '', glyph)
square = f'<rect x="{f(SX)}" y="{f(SY)}" width="{f(SW)}" height="{f(SH)}" rx="{f(SRX)}" fill="{BLUE}"/>'
# one-colour version: the white parts, with the slit and the ring round the nib's hole cut out (a mask)
white_paths = re.findall(r'<path fill="#FFFFFF" d="([^"]+)"/>', glyph)
slit = re.search(r'<path fill="#0143C5" d="([^"]+)"/>', glyph).group(1)
circles = re.findall(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"', glyph)
(ccx, ccy, cr1), (_, _, cr2) = circles


def one_colour(fill, mid):
    return (f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="{f(SX)}" y="{f(SY)}" width="{f(SW)}" height="{f(SH)}">'
            f'<rect x="{f(SX)}" y="{f(SY)}" width="{f(SW)}" height="{f(SH)}" fill="#fff"/><path d="{slit}" fill="#000"/>'
            f'<circle cx="{ccx}" cy="{ccy}" r="{cr1}" fill="#000"/><circle cx="{ccx}" cy="{ccy}" r="{cr2}" fill="#fff"/></mask>'
            f'<g mask="url(#{mid})" fill="{fill}">' + ''.join(f'<path d="{d}"/>' for d in white_paths) + '</g>')


def svg(vb, body, w=None, h=None, title='OmniCorrect'):
    x, y, vw, vh = vb
    size = f' width="{f(w)}" height="{f(h)}"' if w else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{f(x)} {f(y)} {f(vw)} {f(vh)}"{size}>'
            f'<title>{title}</title>{body}</svg>\n')


# ---- wordmark and tagline: HarfBuzz shaping, fontTools outlines ---------------------------------------------------
def ttf(weight):
    path = os.path.join(OUT, 'tmp', f'inter-{weight}.ttf')
    if not os.path.exists(path):
        t = TTFont(os.path.join(font_dir, f'inter-latin-{weight}-normal.woff'))
        t.flavor = None
        t.save(path)
    return path


def outline(text, weight, track_em=0.0):
    path = ttf(weight)
    tt = TTFont(path)
    gs, order, upm = tt.getGlyphSet(), tt.getGlyphOrder(), tt['head'].unitsPerEm
    font = hb.Font(hb.Face(hb.Blob.from_file_path(path)))
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {'kern': True, 'liga': True})
    pen, bpen, x = SVGPathPen(gs), BoundsPen(gs), 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        t = (1, 0, 0, -1, x + pos.x_offset, -pos.y_offset)
        gs[order[info.codepoint]].draw(TransformPen(pen, t))
        gs[order[info.codepoint]].draw(TransformPen(bpen, t))
        x += pos.x_advance + track_em * upm
    return {'d': pen.getCommands(), 'bounds': bpen.bounds, 'cap': tt['OS/2'].sCapHeight, 'upm': upm,
            'name': tt['name'].getDebugName(4)}


WM = outline('OmniCorrect', 600, -0.01)
TAG = outline('Private AI autocorrect for Windows', 500)
wx0, wy0, wx1, wy1 = WM['bounds']


# ---- lockup: symbol + wordmark, laid out as the source pack's horizontal version -----------------------------------
CAP = 0.42 * SH          # wordmark cap height, as a share of the symbol's height
GAP = 0.20 * SW          # space between the symbol and the wordmark
k = CAP / WM['cap']
base = SY + SH / 2 + CAP / 2                 # caps centred on the symbol
wm_x = SX + SW + GAP - wx0 * k
LOCK_W = SW + GAP + (wx1 - wx0) * k
LOCK_VB = (SX, SY, LOCK_W, SH)


def wordmark_g(fill, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<path{c} fill="{fill}" transform="translate({f(wm_x)} {f(base)}) scale({k:.6f})" d="{WM["d"]}"/>'


def lockup(wm_fill, cls='', symbol='colour', mid='m'):
    sym = square + glyph if symbol == 'colour' else one_colour(symbol, mid)
    return sym + wordmark_g(wm_fill, cls)


def tile(n, frac, glyph_fill=None):
    """A full-bleed blue square n x n with the glyph; the master square is scaled to frac of the tile."""
    s = n * frac / SW
    tx, ty = n / 2 - (SX + SW / 2) * s, n / 2 - (SY + SH / 2) * s
    g = glyph if glyph_fill is None else one_colour(glyph_fill, 't')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" width="{n}" height="{n}">'
            f'<rect width="{n}" height="{n}" fill="{BLUE}"/><g transform="translate({f(tx)} {f(ty)}) scale({s:.6f})">{g}</g></svg>\n')


def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(text)
    return p


def png(svg_path, width, out_rel):
    out = os.path.join(OUT, out_rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['node', os.path.join(HERE, 'render.cjs'), svg_path, str(width), out], check=True)
    return out


def ico(out_rel, pngs):
    """A .ico holding PNG images (Windows Vista and later, every current browser)."""
    data = [open(p, 'rb').read() for p, _ in pngs]
    head = struct.pack('<HHH', 0, 1, len(data))
    offset, dirs = 6 + 16 * len(data), b''
    for (p, size), d in zip(pngs, data):
        dirs += struct.pack('<BBBBHHII', size % 256, size % 256, 0, 0, 1, 32, len(d), offset)
        offset += len(d)
    open(os.path.join(OUT, out_rel), 'wb').write(head + dirs + b''.join(data))


# ---- files -----------------------------------------------------------------------------------------------------
sym_vb = (SX, SY, SW, SH)
B = 'brand'
files = {
    # the redrawn set, kept in research/brand/ (README fix 3: this is the version we use)
    f'{B}/omnicorrect-symbol.svg': svg(sym_vb, square + glyph),
    f'{B}/omnicorrect-symbol-white.svg': svg(sym_vb, one_colour('#FFFFFF', 'w'), title='OmniCorrect (one colour, white)'),
    f'{B}/omnicorrect-symbol-black.svg': svg(sym_vb, one_colour('#000000', 'b'), title='OmniCorrect (one colour, black)'),
    f'{B}/omnicorrect-symbol-32.svg': small(**P32).replace('<svg ', '<svg ', 1),
    f'{B}/omnicorrect-symbol-16.svg': small(**P16),
    f'{B}/omnicorrect-wordmark.svg': svg((wx0, wy0, wx1 - wx0, wy1 - wy0), f'<path fill="{BLUE}" d="{WM["d"]}"/>'),
    f'{B}/omnicorrect-lockup-light.svg': svg(LOCK_VB, lockup(BLUE), title='OmniCorrect (for light backgrounds)'),
    f'{B}/omnicorrect-lockup-dark.svg': svg(LOCK_VB, lockup('#FFFFFF'), title='OmniCorrect (for dark backgrounds)'),
    f'{B}/omnicorrect-lockup-white.svg': svg(LOCK_VB, lockup('#FFFFFF', symbol='#FFFFFF'), title='OmniCorrect (one colour, white)'),
    # website
    'site/favicon.svg': small(**P32),
    'site/press/logo-mark.svg': svg(sym_vb, square + glyph),
    'site/press/logo-mark-small.svg': small(**P32),
    'site/press/logo-mark-white.svg': svg(sym_vb, one_colour('#FFFFFF', 'w'), title='OmniCorrect (one colour, white)'),
    'site/press/logo-wordmark-light.svg': svg(LOCK_VB, lockup(BLUE), title='OmniCorrect (for light backgrounds)'),
    'site/press/logo-wordmark-dark.svg': svg(LOCK_VB, lockup('#FFFFFF'), title='OmniCorrect (for dark backgrounds)'),
    # the header's inline lockup: the wordmark takes its colour from CSS (brand blue; white in dark mode)
    'site/assets/lockup.svg': svg(LOCK_VB, lockup(BLUE, 'wm'), title='OmniCorrect').replace('<title>OmniCorrect</title>', ''),
    'site/assets/lockup-og.svg': svg(LOCK_VB, lockup(BLUE)),
    'tmp/touch.svg': tile(180, 0.84),
    'tmp/avatar.svg': tile(400, 0.70),
}
paths = {rel: write(rel, text) for rel, text in files.items()}

# ---- PNGs ------------------------------------------------------------------------------------------------------
png(paths['site/favicon.svg'], 32, 'site/favicon-32.png')
png(paths[f'{B}/omnicorrect-symbol-16.svg'], 16, 'tmp/favicon-16.png')
ico('site/favicon.ico', [(os.path.join(OUT, 'tmp/favicon-16.png'), 16), (os.path.join(OUT, 'site/favicon-32.png'), 32)])
png(paths['tmp/touch.svg'], 180, 'site/apple-touch-icon.png')
png(paths['site/press/logo-mark.svg'], 1024, 'site/press/logo-mark-1024.png')
png(paths['site/press/logo-mark.svg'], 512, 'site/press/logo-mark-512.png')
png(paths['site/press/logo-wordmark-light.svg'], 1600, 'site/press/logo-wordmark-light.png')
png(paths['site/press/logo-wordmark-dark.svg'], 1600, 'site/press/logo-wordmark-dark.png')
png(paths['tmp/avatar.svg'], 400, f'{B}/social/omnicorrect-avatar-400.png')

# ---- banners: blue, the one-colour white lockup with the tagline under it, centred -------------------------------
def banner(name, bw, bh, lh, tcap, gap, safe=None):
    """lh = lockup height, tcap = tagline cap height, gap = space between them (px). safe = (w, h) the block must fit."""
    ls = lh / SH
    lw = LOCK_W * ls
    tx0, _, tx1, _ = TAG['bounds']
    ts = tcap / TAG['cap']
    tw = (tx1 - tx0) * ts
    block = lh + gap + tcap
    if safe:
        assert max(lw, tw) <= safe[0] and block <= safe[1], (name, lw, tw, block, safe)
    top = (bh - block) / 2
    body = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {bw} {bh}" width="{bw}" height="{bh}"><title>OmniCorrect</title>'
            f'<rect width="{bw}" height="{bh}" fill="{BLUE}"/>'
            f'<g transform="translate({f((bw - lw) / 2)} {f(top)}) scale({ls:.6f}) translate({f(-SX)} {f(-SY)})">{lockup("#FFFFFF", symbol="#FFFFFF", mid="bn")}</g>'
            f'<path fill="#FFFFFF" fill-opacity="0.9" transform="translate({f((bw - tw) / 2 - tx0 * ts)} {f(top + lh + gap + tcap)}) scale({ts:.6f})" d="{TAG["d"]}"/></svg>\n')
    png(write(f'tmp/{name}.svg', body), bw, f'{B}/social/omnicorrect-{name}-{bw}x{bh}.png')
    return {'lockup_w': round(lw), 'tagline_w': round(tw), 'block_h': round(block)}


banner_info = {
    # LinkedIn page: centred, clear of the mobile crop and of the profile picture over the bottom left
    'linkedin-banner': banner('linkedin-banner', 1128, 191, 72, 16, 22),
    # X: the profile picture covers the bottom left, and narrow screens crop the top and bottom
    'x-header': banner('x-header', 1500, 500, 120, 26, 36, safe=(1100, 300)),
    # YouTube: TVs show all 2560 x 1440, phones and computers only the central 1546 x 423, so everything goes there
    'youtube-banner': banner('youtube-banner', 2560, 1440, 200, 40, 56, safe=(1546, 423)),
}
print(banner_info)

json.dump({'font': WM['name'], 'tagline_font': TAG['name'], 'lockup_ratio': LOCK_W / SH, 'cap_share': CAP / SH},
          open(os.path.join(OUT, 'tmp', 'info.json'), 'w'), indent=1)
if INSTALL:
    import shutil
    site = os.path.join(OUT, 'site')
    for name in ('favicon.svg', 'favicon-32.png', 'favicon.ico', 'apple-touch-icon.png'):
        shutil.copy(os.path.join(site, name), os.path.join(ROOT, 'public', name))
    for name in os.listdir(os.path.join(site, 'press')):
        shutil.copy(os.path.join(site, 'press', name), os.path.join(ROOT, 'public', 'press', name))
    os.makedirs(os.path.join(ROOT, 'src', 'assets', 'brand'), exist_ok=True)
    for name in os.listdir(os.path.join(site, 'assets')):
        shutil.copy(os.path.join(site, 'assets', name), os.path.join(ROOT, 'src', 'assets', 'brand', name))
    print('installed the site files')
print('built', len(files), 'SVGs; lockup width/height', round(LOCK_W / SH, 3), '; fonts', WM['name'], '/', TAG['name'])
