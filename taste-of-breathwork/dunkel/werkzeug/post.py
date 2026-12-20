"""Nacharbeit für dunkel/index.html: Pfade, Meta, JS-Farben, Override-Schicht."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from palette import NIGHT, LIME, LIME_H, ON_LIME, GOLD, GOLD_L, GOLD_D, hx, ch, js
p = sys.argv[1]; layer = open(sys.argv[2], encoding='utf-8').read()
s = open(p, encoding='utf-8').read()

def rep(a, b, n=None):
    global s
    c = s.count(a)
    assert c and (n is None or c == n), (a, c)
    s = s.replace(a, b)

# Pfade (Seite liegt eine Ebene tiefer)
rep('src="bilder/', 'src="../bilder/')
rep('url(fonts/', 'url(../fonts/')
rep('href="taste-of-breathwork.md"', 'href="../taste-of-breathwork.md"')
# Testseite: nicht indexieren, kein strukturiertes Duplikat
rep('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">\n<meta name="color-scheme" content="dark">', 1)
rep('<meta name="theme-color" content="#ffffff">', '<meta name="theme-color" content="#131116">', 1)
s = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', '', s, flags=re.S)
s = re.sub(r'<title>(.*?)</title>', r'<title>\1 (Testversion dunkel)</title>', s, count=1)

# Ruhe-Leinwand: Nacht statt Lavendel
rep('g.addColorStop(0, "#FAF7FE"); g.addColorStop(.5, "#F3EDFC"); g.addColorStop(1, "#ECE4FB");',
    'g.addColorStop(0, "#141217"); g.addColorStop(.5, "#18161C"); g.addColorStop(1, "#1C1A20");', 1)
rep('c:[236,228,252]', 'c:[40,36,47]', 1)
rep('c:[222,206,249]', 'c:[58,52,66]', 1)
rep('c:[205,186,246]', 'c:[%d,%d,%d]' % tuple(round(v * .33) for v in GOLD), 1)
rep('c:[240,234,252]', 'c:[34,31,40]', 1)
rep('core.addColorStop(0, "rgba(255,255,255," + (.55 + .3 * br).toFixed(3) + ")"); core.addColorStop(1, "rgba(255,255,255,0)");',
    'core.addColorStop(0, "rgba(%s," + (.10 + .12 * br).toFixed(3) + ")"); core.addColorStop(1, "rgba(%s,0)");' % (js(GOLD), js(GOLD)), 1)
rep('ctx.strokeStyle = "rgba(255,255,255," + (.55 * (1 - q)', 'ctx.strokeStyle = "rgba(%s," + (.3 * (1 - q)' % js(GOLD), 1)
rep('ctx.fillStyle = "rgba(255,255,255," + a.toFixed(3) + ")";', 'ctx.fillStyle = "rgba(244,243,236," + (a * .7).toFixed(3) + ")";', 1)
# Konfetti
rep('["#7A4BC9","#B99CF0","#EE8DBE","#F6B8D3","#F3C98B","#FFFFFF","#C77BE6"]',
    '["%s","%s","#FFFFFF","%s","#F6E6C4","#FFFFFF","%s"]' % (hx(GOLD), hx(GOLD_L), hx(GOLD_D), hx(GOLD_D)), 1)
rep('ctx.shadowColor = "rgba(122,75,201,.35)"', 'ctx.shadowColor = "rgba(%s,.35)"' % js(GOLD), 1)

rep('rgb(122 75 201 / calc(', 'rgb(%s / calc(' % ch(GOLD), 1)
rep('rgba(11,11,15,calc(', 'rgba(234,233,227,calc(', 2)
# Override-Schicht vor dem letzten </style>
i = s.rfind('</style>')
tokens = ':root{--night:%s;--lime:%s;--lime-h:%s;--on-lime:%s;--gold:%s;--gold-l:%s;--gold-d:%s;--gold-rgb:%s;--night-rgb:%s}\n' % (
    hx(NIGHT), hx(LIME), hx(LIME_H), hx(ON_LIME), hx(GOLD), hx(GOLD_L), hx(GOLD_D), ch(GOLD), ch(NIGHT))
s = s[:i] + tokens + layer + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('post ok')
