"""Erzeugt die dunkle Testvariante aus taste-of-breathwork/index.html (Gold als Akzent, Limette nur für Buttons).
Farben werden je nach CSS-Eigenschaft umgerechnet (Hintergrund, Vordergrund, Linie)."""
import re, math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from palette import LIME as _LIME, LIME_H as _LIME_H, ON_LIME as _ON, GOLD as _GOLD, GOLD_L as _GOLD_L

SRC, DST = sys.argv[1], sys.argv[2]

# ---------- Farbmathe (OKLCH) ----------
def s2l(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def l2s(c):
    c = max(0, min(1, c))
    v = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
    return round(max(0, min(1, v)) * 255)
def rgb2oklch(r, g, b):
    r, g, b = s2l(r), s2l(g), s2l(b)
    l = 0.4122214708*r + 0.5363325363*g + 0.0514459929*b
    m = 0.2119034982*r + 0.6806995451*g + 0.1073969566*b
    s = 0.0883024619*r + 0.2817188376*g + 0.6299787005*b
    l, m, s = l ** (1/3), m ** (1/3), s ** (1/3)
    L = 0.2104542553*l + 0.7936177850*m - 0.0040720468*s
    A = 1.9779984951*l - 2.4285922050*m + 0.4505937099*s
    B = 0.0259040371*l + 0.7827717662*m - 0.8086757660*s
    C = math.hypot(A, B); h = math.degrees(math.atan2(B, A)) % 360
    return L, C, h
def oklch2rgb(L, C, h):
    A = C * math.cos(math.radians(h)); B = C * math.sin(math.radians(h))
    l = (L + 0.3963377774*A + 0.2158037573*B) ** 3
    m = (L - 0.1055613458*A - 0.0638541728*B) ** 3
    s = (L - 0.0894841775*A - 1.2914855480*B) ** 3
    r = 4.0767416621*l - 3.3077115913*m + 0.2309699292*s
    g = -1.2684380046*l + 2.6097574011*m - 0.3413193965*s
    b = -0.0041960863*l - 0.7034186147*m + 1.7076147010*s
    return l2s(r), l2s(g), l2s(b)

LIME = rgb2oklch(*_LIME)        # nur Buttons
LIME_H = rgb2oklch(*_LIME_H)
ON_LIME = rgb2oklch(*_ON)
ACC = rgb2oklch(*_GOLD)         # Gold: Akzent
ACC_L = rgb2oklch(*_GOLD_L)     # helles Gold
BG_H, BG_C = 300, 0.012                     # Nacht mit Hauch Pflaume
FG_H, FG_C = 100, 0.008                     # warmes Off-White

def violetish(C, h):  # violett, lila, rosa, pink
    return C >= 0.035 and (h >= 255 or h <= 20)

def bg(L, C, h, a):
    if violetish(C, h):
        if L > 0.8:   # Pastell-Lavendel/Rosa -> dunkle Fläche
            return (0.18 + (1 - L) * 0.5, 0.02, 305), a
        return ACC, (a if a >= 0.999 else a * 0.75)   # kräftiges Violett -> Gold
    if C >= 0.035:   # andere Farbtöne: Mint, Pfirsich, Rot
        if L > 0.8:
            return (0.18 + (1 - L) * 0.5, 0.016, h), a
        return (L, C, h), a
    # neutral
    if L > 0.6:
        if a < 0.5:   # leichter weißer Schleier: bleibt hell (auf dunklen Blöcken)
            return (L, C, h), a
        return (0.175 + (1 - L) * 0.5, BG_C, BG_H), a
    if a < 1 and a <= 0.4:   # dunkle Tönung -> helle Tönung
        return (0.93, FG_C, FG_H), min(1, a * 0.7)
    return (max(0.11, L * 0.8), BG_C, BG_H), a   # festes Dunkel bleibt dunkel

def fg(L, C, h, a):
    if violetish(C, h):
        return (ACC if L <= 0.75 else ACC_L), a
    if C >= 0.035:
        return (L, C, h), a
    if L < 0.6:
        Lp = 0.965 - (max(L, 0.1) - 0.1) * (0.27 / 0.45)
        return (Lp, FG_C, FG_H), a
    return (L, min(C, FG_C), FG_H if C < 0.01 else h), a

def line(L, C, h, a):
    if violetish(C, h):
        return ACC, a * 0.8
    if C < 0.035 and L < 0.6:
        return (0.93, FG_C, FG_H), a
    if C < 0.035 and L >= 0.6 and a >= 0.5:   # helle Linie auf hellem Grund -> dunkle Linie
        return (0.32, BG_C, BG_H), a
    return (L, C, h), a

def shadow(L, C, h, a):
    if violetish(C, h) or C >= 0.035:   # farbige Glows -> neutrale Tiefe
        return (0.0, 0, 0), min(1, a * 1.2)
    if L < 0.6:
        return (0.0, 0, 0), min(1, a * 1.6)
    return (L, C, h), a * 0.25

# ---------- Parser ----------
COL = re.compile(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b|rgba?\(\s*[\d.]+\s*,\s*[\d.]+\s*,\s*[\d.]+\s*(?:,\s*[\d.]+\s*)?\)|\b(?:white|black)\b')

def parse(tok):
    t = tok.lower()
    if t == 'white': return 255, 255, 255, 1
    if t == 'black': return 0, 0, 0, 1
    if t.startswith('#'):
        hx = t[1:]
        if len(hx) in (3, 4): hx = ''.join(c * 2 for c in hx)
        r, g, b = int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16)
        a = int(hx[6:8], 16) / 255 if len(hx) == 8 else 1
        return r, g, b, a
    n = [float(x) for x in re.findall(r'[\d.]+', t)]
    return n[0], n[1], n[2], (n[3] if len(n) > 3 else 1)

def fmt(rgb, a, orig):
    r, g, b = rgb
    if a >= 0.999 and not orig.lower().startswith('rgba'):
        return '#%02X%02X%02X' % (r, g, b)
    a = round(max(0, min(1, a)), 3)
    al = '0' if a == 0 else (('%g' % a).lstrip('0') if a < 1 else '1')
    return 'rgba(%d,%d,%d,%s)' % (r, g, b, al)

def conv(tok, fn):
    r, g, b, a = parse(tok)
    if a == 0:   # transparente Stopps: nur Farbton mitnehmen
        L, C, h = rgb2oklch(r, g, b)
        (L2, C2, h2), _ = fn(L, C, h, 1)
        return fmt(oklch2rgb(L2, C2, h2), 0, 'rgba')
    L, C, h = rgb2oklch(r, g, b)
    (L2, C2, h2), a2 = fn(L, C, h, a)
    return fmt(oklch2rgb(L2, C2, h2), a2, tok)

FG_PROPS = {'color', 'fill', 'stroke', 'caret-color', '-webkit-text-fill-color', 'text-decoration-color',
            'text-decoration', 'stop-color', 'accent-color', '-webkit-text-stroke', '-webkit-text-stroke-color', 'text-shadow'}
LINE_PROPS = ('border', 'outline', 'column-rule')
FG_VARS = {'--ink', '--text', '--muted', '--accent', '--from', '--to'}
BG_VARS = {'--dawn', '--rose', '--mint', '--lav', '--soft', '--mark'}

def rule_for(prop, val):
    p = prop.strip().lower()
    if p in FG_VARS: return fg
    if p == '--line': return line
    fixed = {'--cta': LIME, '--cta-h': LIME_H, '--on-cta': ON_LIME}
    if p in fixed: return lambda L, C, h, a, v=fixed[p]: (v, a)
    if p in BG_VARS: return bg
    if p.startswith('--'):
        return bg if 'gradient' in val else fg
    if p in FG_PROPS: return fg
    if p.startswith(LINE_PROPS): return line
    if p in ('box-shadow', 'filter', '-webkit-box-shadow'): return shadow
    return bg  # background, background-color, background-image, mask etc.

def conv_decls(css):
    def rep(m):
        prop, val = m.group(1), m.group(2)
        fn = rule_for(prop, val)
        if prop.strip().lower() == 'text-shadow':
            fn = shadow
        return prop + ':' + COL.sub(lambda c: conv(c.group(0), fn), val)
    return re.sub(r'([\w-]+)\s*:\s*([^;{}]+)', rep, css)

def svg_data(m):  # data-URI-SVGs in CSS: %23xxxxxx
    return m.group(0)

html = open(SRC, encoding='utf-8').read()

# 1) <style>
html = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + conv_decls(m.group(2)) + m.group(3), html, flags=re.S)
# 2) style="" Attribute
html = re.sub(r'style="([^"]*)"', lambda m: 'style="' + conv_decls(m.group(1)) + '"', html)
# 3) SVG-Attribute
html = re.sub(r'\b(fill|stroke|stop-color)="(#[0-9a-fA-F]{3,8})"',
              lambda m: m.group(0) if m.group(2).upper() in ('#4285F4', '#34A853', '#FBBC05', '#EA4335')
              else '%s="%s"' % (m.group(1), conv(m.group(2), fg)), html)
open(DST, 'w', encoding='utf-8').write(html)
print('ok')
