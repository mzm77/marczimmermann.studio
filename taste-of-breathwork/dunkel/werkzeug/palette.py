"""Farben der dunklen Testversion, an einer Stelle."""
NIGHT   = (19, 17, 22)
LIME    = (242, 255, 147)   # nur Buttons
LIME_H  = (251, 255, 224)   # Button beim Zeigen
ON_LIME = (23, 22, 15)
GOLD    = (221, 180, 108)   # Akzent
GOLD_L  = (239, 211, 154)
GOLD_D  = (184, 146, 78)

def hx(c): return '#%02X%02X%02X' % c
def ch(c): return '%d %d %d' % c     # für rgb(var(--x-rgb) / a)
def js(c): return '%d,%d,%d' % c     # für "rgba(" + ... im Canvas-JS
