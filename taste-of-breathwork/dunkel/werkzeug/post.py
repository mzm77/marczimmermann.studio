"""Nacharbeit für dunkel/index.html: Pfade, Meta, JS-Farben, Override-Schicht."""
import sys, re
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
rep('c:[205,186,246]', 'c:[70,76,40]', 1)
rep('c:[240,234,252]', 'c:[34,31,40]', 1)
rep('core.addColorStop(0, "rgba(255,255,255," + (.55 + .3 * br).toFixed(3) + ")"); core.addColorStop(1, "rgba(255,255,255,0)");',
    'core.addColorStop(0, "rgba(242,255,147," + (.10 + .12 * br).toFixed(3) + ")"); core.addColorStop(1, "rgba(242,255,147,0)");', 1)
rep('ctx.strokeStyle = "rgba(255,255,255," + (.55 * (1 - q)', 'ctx.strokeStyle = "rgba(242,255,147," + (.3 * (1 - q)', 1)
rep('ctx.fillStyle = "rgba(255,255,255," + a.toFixed(3) + ")";', 'ctx.fillStyle = "rgba(244,243,236," + (a * .7).toFixed(3) + ")";', 1)
# Konfetti
rep('["#7A4BC9","#B99CF0","#EE8DBE","#F6B8D3","#F3C98B","#FFFFFF","#C77BE6"]',
    '["#F2FF93","#E4F07E","#FFFFFF","#D9DCCB","#F8FFD0","#FFFFFF","#C8D45F"]', 1)
rep('ctx.shadowColor = "rgba(122,75,201,.35)"', 'ctx.shadowColor = "rgba(242,255,147,.35)"', 1)

rep('rgb(122 75 201 / calc(', 'rgb(242 255 147 / calc(', 1)
rep('rgba(11,11,15,calc(', 'rgba(234,233,227,calc(', 2)
# Override-Schicht vor dem letzten </style>
i = s.rfind('</style>')
s = s[:i] + layer + '\n' + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('post ok')
