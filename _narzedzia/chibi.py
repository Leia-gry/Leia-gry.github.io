# Etap 63b: Świąteczne postacie chibi 73–84 (NIE koty) – różne rozmiary i sylwetki; przestrzeń 400x500 jak koty-bohaterowie
import sys, json, math
sys.path.insert(0, '/home/claude/gen')
from kawaii import P, F, LN, C, E, lin, rad, mir, both, fmt, item, O, T0

def star(cx, cy, r, ri=None, n=5, rot=-90):
    ri = ri or r * 0.45; pts = []
    for k in range(n * 2):
        rr = r if k % 2 == 0 else ri; a = math.radians(rot + k * 180 / n)
        pts.append('%.1f %.1f' % (cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return 'M ' + ' L '.join(pts) + ' Z'

SKIN = '#ffdcc6'; SKIN2 = '#fff0e4'

# ---------- oczy (osobna warstwa – mruganie) ----------
def eyes(kind, col, cx, cy, sp, k=1.0, lashes=False):
    s = ''
    for i, x in enumerate((cx - sp, cx + sp)):
        kk = kind
        if kind == 'wink': kk = 'round' if i == 0 else 'happy'
        if kk == 'round':
            s += E(x, cy, 11 * k, 13 * k, O) + C(x - 3.5 * k, cy - 5 * k, 4.2 * k, '#ffffff') + C(x + 3 * k, cy + 5 * k, 1.8 * k, '#ffffff')
        elif kk == 'dot':
            s += C(x, cy, 8 * k, O) + C(x - 2.5 * k, cy - 3 * k, 2.8 * k, '#ffffff')
        elif kk == 'iris':
            s += C(x, cy, 15 * k, col, 4) + E(x, cy + 1, 6 * k, 9.5 * k, O) + C(x - 5 * k, cy - 6 * k, 4.2 * k, '#ffffff')
        elif kk == 'sparkle':
            s += E(x, cy, 15 * k, 17 * k, col, 4) + E(x, cy + 3 * k, 8 * k, 10 * k, O) + C(x - 5 * k, cy - 6 * k, 5 * k, '#ffffff') + C(x + 5 * k, cy + 8 * k, 2.4 * k, '#ffffff')
        elif kk == 'happy':
            s += LN('M %s %s Q %s %s %s %s' % (x - 13 * k, cy + 4 * k, x, cy - 12 * k, x + 13 * k, cy + 4 * k), O, 6)
        elif kk == 'smile':
            s += LN('M %s %s Q %s %s %s %s' % (x - 12 * k, cy - 3 * k, x, cy + 9 * k, x + 12 * k, cy - 3 * k), O, 6)
        elif kk == 'coal':
            s += C(x, cy, 10 * k, '#2a2a30') + C(x - 3 * k, cy - 3.5 * k, 3 * k, '#8a8a96')
        if lashes:
            d = -1 if i == 0 else 1
            s += LN('M %s %s l %s %s' % (x + d * 13 * k, cy - 8 * k, d * 7, -6), O, 3)
    return T0 + s + '</g>'

def cheeks(cx, cy, sp, c='#ff9aa8', rx=15, ry=8):
    return E(cx - sp, cy, rx, ry, c, extra='opacity=".6"') + E(cx + sp, cy, rx, ry, c, extra='opacity=".6"')

def smile(cx, cy, w=12, open_=True):
    if open_: return P('M %s %s Q %s %s %s %s Z' % (cx - w, cy, cx, cy + w * 1.9, cx + w, cy), '#ff7a8e', 4)
    return LN('M %s %s Q %s %s %s %s' % (cx - w, cy, cx, cy + w, cx + w, cy), O, 4.5)

def EMPTY_TAIL(): return '<g/>'

def hero(L, theme, p, draw, items, sr_name, q, ey, tail=None, tp=(110, 160), ta=20, eye_args=None):
    p = dict(p, id=str(L)); q = dict(q, id=str(L) + 's')
    ea = eye_args
    def ey_svg(pp): return eyes(pp.get('eyes', ea[0]), pp.get('eyec', ea[1]), ea[2], ea[3], ea[4], ea[5] if len(ea) > 5 else 1.0, pp.get('lashes', False))
    d = {'theme': theme, 'cat': T0 + draw(p) + '</g>', 'tail': tail(p) if tail else EMPTY_TAIL(), 'eyes': ey_svg(p), 'ey': round(-5.2 + ea[3] * 0.4, 1),
         'tp': list(tp), 'ta': ta, 'items': items,
         'sr': {'name': sr_name, 'cat': T0 + draw(q) + '</g>', 'tail': tail(q) if tail else EMPTY_TAIL(), 'eyes': ey_svg(q)}, 'npc': 1}
    return d

# ---------- wspólne przedmioty (rysowane w miejscu, w przestrzeni postaci) ----------
def scarf(cx, cy, w, c1, c2, end=1):
    s = P('M %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z' % (cx - w / 2, cy - 8, cx, cy + 18, cx + w / 2, cy - 8, cx + w / 2 + 2, cy + 12, cx, cy + 40, cx - w / 2 - 2, cy + 12), c1, 5)
    s += LN('M %s %s v 22 M %s %s v 24 M %s %s v 22' % (cx - w / 4, cy + 2, cx, cy + 8, cx + w / 4, cy + 2), c2, 4)
    ex = cx + end * w * 0.28
    s += P('M %s %s L %s %s L %s %s L %s %s Z' % (ex - 12, cy + 18, ex + end * 22, cy + 86, ex + end * 4, cy + 92, ex - 16 * end - 4, cy + 22), c1, 5)
    s += LN('M %s %s l %s 0 M %s %s l %s 0' % (ex - 2, cy + 46, end * 16, ex + 2, cy + 66, end * 16), c2, 4)
    return s
def santa_hat(cx, by, w, tipdx=70, col='#e0343f', fur='#ffffff'):
    h = w * 0.62
    s = P('M %s %s C %s %s %s %s %s %s C %s %s %s %s %s %s Z' % (cx - w / 2 + 8, by, cx - w / 2 + 14, by - h * 0.8, cx + 10, by - h * 1.15, cx + tipdx, by - h * 0.7,
          cx + tipdx - 6, by - h * 0.45, cx + w / 2 - 20, by - h * 0.4, cx + w / 2 - 8, by), col, 5)
    s += C(cx + tipdx + 4, by - h * 0.62, w * 0.09, fur, 4.5)
    s += P('M %s %s Q %s %s %s %s L %s %s Q %s %s %s %s Z' % (cx - w / 2, by - 14, cx, by - 26, cx + w / 2, by - 14, cx + w / 2, by + 12, cx, by, cx - w / 2, by + 12), fur, 5)
    return s
def gift(cx, cy, w, h, c1, c2):
    s = P('M %s %s H %s V %s H %s Z' % (cx - w / 2, cy - h / 2 + 10, cx + w / 2, cy + h / 2, cx - w / 2), c1, 4.5)
    s += P('M %s %s H %s V %s H %s Z' % (cx - w / 2 - 5, cy - h / 2, cx + w / 2 + 5, cy - h / 2 + 14, cx - w / 2 - 5), c1, 4.5)
    s += F('M %s %s H %s V %s H %s Z' % (cx - 6, cy - h / 2, cx + 6, cy + h / 2 - 2, cx - 6), c2)
    s += P('M %s %s q -22 -18 -24 -2 q 6 10 24 2 Z M %s %s q 22 -18 24 -2 q -6 10 -24 2 Z' % (cx, cy - h / 2, cx, cy - h / 2), c2, 3.5)
    return s
def candy_cane(x, y0, y1, r=14, sw=10):
    d = 'M %s %s V %s Q %s %s %s %s Q %s %s %s %s' % (x, y1, y0 + r, x, y0, x - r, y0, x - 2 * r, y0, x - 2 * r, y0 + r)
    return LN(d, O, sw + 7) + LN(d, '#ffffff', sw) + LN(d, '#e0343f', sw, 'stroke-dasharray="7 7"').replace('stroke-linecap="round"', 'stroke-linecap="butt"')
def mug(cx, cy, k, col):
    s = P('M %s %s H %s V %s Q %s %s %s %s Z' % (cx - 18 * k, cy - 18 * k, cx + 18 * k, cy + 16 * k, cx, cy + 24 * k, cx - 18 * k, cy + 16 * k), col, 4)
    s += LN('M %s %s q %s 2 %s 14 q -2 10 %s 10' % (cx + 18 * k, cy - 8 * k, 12 * k, 0, -12 * k), O, 4.5) + E(cx, cy - 18 * k, 18 * k, 5 * k, '#6a3a1e', 3)
    s += C(cx - 6 * k, cy - 22 * k, 5 * k, '#ffffff', 2.5) + C(cx + 6 * k, cy - 21 * k, 5 * k, '#ffe0ec', 2.5) + LN('M %s %s q -5 -8 0 -16 M %s %s q -5 -8 0 -16' % (cx - 6 * k, cy - 34 * k, cx + 8 * k, cy - 34 * k), '#ffffff', 3, 'opacity=".85"')
    return s
def sled(x0, y0, col='#d8343f'):
    return (P('M %s %s H %s V %s H %s Z' % (x0 + 14, y0 + 22, x0 + 96, y0 + 36, x0 + 14), '#c8844a', 4.5) + P('M %s %s H %s V %s H %s Z' % (x0 + 14, y0 + 8, x0 + 96, y0 + 20, x0 + 14), '#e0a066', 4) +
            LN('M %s %s V %s M %s %s V %s' % (x0 + 28, y0 + 36, y0 + 50, x0 + 82, y0 + 36, y0 + 50), O, 5) +
            LN('M %s %s H %s Q %s %s %s %s Q %s %s %s %s' % (x0 + 6, y0 + 52, x0 + 94, x0 + 112, y0 + 52, x0 + 110, y0 + 34, x0 + 108, y0 + 24, x0 + 100, y0 + 28), O, 11) +
            LN('M %s %s H %s Q %s %s %s %s Q %s %s %s %s' % (x0 + 6, y0 + 52, x0 + 94, x0 + 112, y0 + 52, x0 + 110, y0 + 34, x0 + 108, y0 + 24, x0 + 100, y0 + 28), col, 6))
def lantern(cx, cy, k=1):
    return (LN('M %s %s q 0 -%s %s -%s' % (cx, cy - 26 * k, 14 * k, 0, 0), O, 4) + P('M %s %s H %s L %s %s H %s Z' % (cx - 14 * k, cy - 24 * k, cx + 14 * k, cx + 18 * k, cy + 22 * k, cx - 18 * k), '#ffe07a', 4) +
            P('M %s %s H %s V %s H %s Z' % (cx - 20 * k, cy + 20 * k, cx + 20 * k, cy + 28 * k, cx - 20 * k), '#3a3a46', 3.5) + P('M %s %s H %s V %s H %s Z' % (cx - 16 * k, cy - 30 * k, cx + 16 * k, cy - 22 * k, cx - 16 * k), '#3a3a46', 3.5) +
            P('M %s %s Q %s %s %s %s Q %s %s %s %s Z' % (cx, cy + 12 * k, cx - 7 * k, cy, cx, cy - 10 * k, cx + 7 * k, cy, cx, cy + 12 * k), '#ff8a2e', 2) + LN('M %s %s v -10' % (cx, cy - 30 * k), O, 4))
def bell(cx, cy, k=1, col='#f2b632'):
    return P('M %s %s Q %s %s %s %s Q %s %s %s %s Z' % (cx - 18 * k, cy + 14 * k, cx - 18 * k, cy - 20 * k, cx, cy - 20 * k, cx + 18 * k, cy - 20 * k, cx + 18 * k, cy + 14 * k), col, 4) + E(cx, cy + 14 * k, 21 * k, 5 * k, col, 4) + C(cx, cy + 20 * k, 5 * k, '#b37d12', 3) + E(cx - 7 * k, cy - 6 * k, 3 * k, 7 * k, '#ffffff', extra='opacity=".6"')
def cookie_plate(cx, cy):
    return (E(cx, cy + 10, 46, 11, '#ffffff', 4.5) + C(cx - 14, cy, 13, '#d8a060', 3) + C(cx + 12, cy + 2, 13, '#c07636', 3) + C(cx - 18, cy - 3, 2.4, '#5a3a22') + C(cx - 10, cy + 4, 2.4, '#5a3a22') + C(cx + 12, cy, 2.4, '#ffffff'))
def milk(cx, cy):
    return P('M %s %s H %s L %s %s H %s Z' % (cx - 13, cy - 30, cx + 13, cx + 10, cy + 28, cx - 10), '#ffffff', 4) + F('M %s %s H %s L %s %s H %s Z' % (cx - 11, cy - 14, cx + 11, cx + 9, cy + 25, cx - 9), '#f0f6ff')

# =====================================================================
CH = {}

# ---------------- 73 ELFIK (mały) ----------------
def d73(p):
    s = ''
    for x0 in (172, 208):   # pasiaste rajstopy
        s += P('M %d 420 H %d V 462 H %d Z' % (x0, x0 + 20, x0), '#ffffff', 5) + LN('M %d 430 h 20 M %d 442 h 20 M %d 454 h 20' % (x0, x0, x0), p['stripe'], 5).replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    s += P('M 194 458 L 196 480 L 160 480 Q 138 480 136 466 Q 134 452 146 456 Q 150 466 160 460 L 172 456 Z', p['shoe'], 5) + C(138, 452, 6, '#ffd23f', 3)
    s += P(mir('M 194 458 L 196 480 L 160 480 Q 138 480 136 466 Q 134 452 146 456 Q 150 466 160 460 L 172 456 Z'), p['shoe'], 5) + C(262, 452, 6, '#ffd23f', 3)
    s += lin('tu' + p['id'], p['tunic'], p['tunic2']) + P('M 160 356 L 240 356 L 262 432 Q 200 446 138 432 Z', 'url(#tu%s)' % p['id'])
    s += LN('M 142 428 l 10 -10 l 10 10 l 10 -10 l 10 10 l 10 -10 l 10 10 l 10 -10 l 10 10 l 10 -10 l 10 10 l 10 -10 l 10 10 l 6 -6', p['trim'], 4)
    s += P('M 148 398 H 252 V 412 H 148 Z', '#3a2626', 3) + P('M 190 396 H 210 V 414 H 190 Z', 'none', 4, '#ffd23f')
    s += both(P, 'M 166 362 C 150 372, 140 392, 136 410 Q 146 420 156 412 C 160 396, 166 384, 176 376 Z', p['tunic']) + both(P, 'M 136 412 m -12 0 a 12 12 0 1 0 24 0 a 12 12 0 1 0 -24 0', SKIN)
    s += P('M 156 356 l 11 18 l 11 -18 l 11 18 l 11 -18 l 11 18 l 11 -18 l 11 18 l 11 -18 Z', p['collar'], 4)
    s += both(P, 'M 132 292 Q 96 262 76 250 Q 92 300 136 320 Z', SKIN) + both(F, 'M 126 296 Q 104 280 92 272 Q 104 300 128 312 Z', '#ffb8b0')
    s += rad('fa' + p['id'], SKIN2, SKIN) + C(200, 300, 74, 'url(#fa%s)' % p['id'], 6)
    s += P('M 126 296 C 124 238, 170 222, 200 224 C 230 222, 276 238, 274 296 C 264 272, 248 262, 236 278 C 226 258, 212 256, 200 274 C 188 256, 174 258, 164 278 C 152 262, 136 272, 126 296 Z', p['hair'], 5)
    s += cheeks(200, 328, 40) + C(160, 330, 2, '#d88a6a') + C(166, 336, 2, '#d88a6a') + C(234, 336, 2, '#d88a6a') + C(240, 330, 2, '#d88a6a')
    s += E(200, 322, 6, 4.5, '#ffb8a0', 3) + smile(200, 336, 11)
    return s
p73 = dict(tunic='#4cbe6a', tunic2='#2f8f4e', trim='#ffd23f', collar='#e0343f', stripe='#e0343f', shoe='#2f8f4e', hair='#c8642a')
s73 = dict(p73, tunic='#5ab0f0', tunic2='#2a6ad8', trim='#ffffff', collar='#ffffff', stripe='#2a6ad8', shoe='#2a6ad8', hair='#f6e0a0')
it73 = [
    item('Lampki na szyi', 'lampki na szyi', 'p', (146, 350, 108, 50), LN('M 152 362 Q 200 392 248 362', '#2f5a3a', 3) + ''.join(E(x, y + 6, 5, 7, c, 3) for x, y, c in [(164, 370, '#ff4a5a'), (182, 378, '#ffd23f'), (200, 381, '#3fa7ff'), (218, 378, '#ff8fd0'), (236, 370, '#3fae5e')])),
    item('Młoteczek', 'młoteczek', 'm', (90, 360, 70, 80), LN('M 136 414 L 112 372', O, 10) + LN('M 136 414 L 112 372', '#e0b070', 5) + P('M 96 360 L 124 344 L 134 360 L 106 376 Z', '#e0343f', 4) + LN('M 104 358 l 22 -12', '#ffffff', 3)),
    item('Cukrowa laska', 'cukrową laskę', 'f', (236, 330, 70, 110), candy_cane(268, 340, 432, 13, 9)),
    item('Drewniany konik', 'drewnianego konika', 'm', (282, 380, 120, 104),
         LN('M 296 470 Q 344 490 392 470', O, 11) + LN('M 296 470 Q 344 490 392 470', '#e0343f', 6) + LN('M 320 470 L 328 446 M 368 470 L 360 446', O, 7) +
         P('M 318 448 Q 316 420 340 420 H 362 Q 370 404 378 396 Q 396 398 398 412 L 384 418 Q 380 444 366 448 Z', '#f2c890', 4.5) + C(384, 404, 2.5, O) + LN('M 370 400 q -8 -4 -14 4 q -4 8 -12 8', '#e0343f', 5) + LN('M 318 430 q -12 0 -14 12', '#c8642a', 5)),
    item('Prezent z kokardą', 'prezent z kokardą', 'm', (12, 400, 106, 84), gift(64, 446, 74, 56, '#3a7ad8', '#ffd23f')),
    item('Czapka elfa', 'czapkę elfa', 'f', (118, 120, 236, 160),
         P('M 128 262 C 132 196, 176 166, 222 172 C 262 178, 296 168, 322 140 C 318 178, 296 214, 272 238 L 272 262 Z', '#3fae5e', 5) + LN('M 160 214 Q 200 196 250 204', '#7fd39a', 6, 'opacity=".7"') +
         bell(324, 150, 0.75) + P('M 122 248 Q 200 230 278 248 L 280 272 Q 200 256 120 272 Z', '#e0343f', 5) + LN('M 136 262 l 8 -8 M 166 256 l 8 -8 M 196 254 l 8 -8 M 226 256 l 8 -8 M 256 262 l 8 -8', '#ffd23f', 3)),
]
CH[73] = hero(73, 'Elfik', p73, d73, it73, 'Zimowy Elfik', s73, 0, eye_args=('sparkle', '#5a9a3a', 200, 306, 30, 0.9))

# ---------------- 74 ŚWIĘTY MIKOŁAJ (duży, okrągły) ----------------
def d74(p):
    s = ''
    for cx in (166, 234):
        s += P('M %d 440 H %d V 458 H %d Z' % (cx - 22, cx + 22, cx - 22), p['coat2'], 5)
        s += P('M %d 456 L %d 470 Q %d 486 %d 484 Q %d 486 %d 470 L %d 456 Z' % (cx - 24, cx - 30, cx - 30, cx, cx + 32, cx + 28, cx + 24), '#1e1e26', 5)
    s += rad('co' + p['id'], p['coat'], p['coat2'], .4, .35, .8) + E(200, 368, 128, 96, 'url(#co%s)' % p['id'], 6)
    s += ''.join(C(200 + (k % 2) * 6 - 3, 290 + k * 16, 11, p['fur'], 3.5) for k in range(10)) + ''.join(C(86 + k * 17, 438 + (k % 2) * 3 - abs(k - 7) * 1.2, 11, p['fur'], 3.5) for k in range(15))
    s += P('M 76 380 Q 200 404 324 380 L 324 400 Q 200 424 76 400 Z', '#2a2a32', 4.5) + P('M 182 384 H 218 V 418 H 182 Z', 'none', 6, p['buckle']) + P('M 182 384 H 218 V 418 H 182 Z', 'none', 2, O)
    s += both(P, 'M 104 316 C 80 330, 62 360, 64 388 Q 82 400 98 390 C 100 366, 110 348, 124 336 Z', p['coat'])
    s += both(C, 70, 396, 22, p['mitt'], 5) if False else C(72, 396, 22, p['mitt'], 5) + C(328, 396, 22, p['mitt'], 5) + E(84, 378, 18, 9, p['fur'], 4) + E(316, 378, 18, 9, p['fur'], 4)
    s += rad('fa' + p['id'], SKIN2, SKIN) + C(200, 186, 82, 'url(#fa%s)' % p['id'], 6)
    s += both(P, 'M 122 176 C 106 186, 106 214, 120 226 C 126 210, 128 196, 132 182 Z', p['beard'], 4)
    s += P('M 128 214 C 130 290, 168 318, 200 320 C 232 318, 270 290, 272 214 C 258 238, 236 236, 222 226 Q 200 238 178 226 C 164 236, 142 238, 128 214 Z', p['beard'], 5)
    s += LN('M 160 262 q 6 18 0 34 M 200 272 q 4 20 0 38 M 240 262 q -6 18 0 34', '#dfe6f0', 3)
    s += cheeks(200, 196, 46, '#ff8a9a', 16, 9) + C(200, 206, 13, '#ffa8a0', 4)
    s += P('M 200 222 C 186 210, 162 214, 156 228 C 172 226, 186 232, 200 228 C 214 232, 228 226, 244 228 C 238 214, 214 210, 200 222 Z', p['beard'], 4)
    s += smile(200, 236, 9)
    s += both(P, 'M 150 152 Q 164 140 182 150 Q 166 152 152 160 Z', p['beard'], 3.5)
    return s
p74 = dict(coat='#ff4a52', coat2='#c01e2a', fur='#ffffff', buckle='#ffd23f', mitt='#2a2a32', beard='#ffffff')
s74 = dict(p74, coat='#5a8af0', coat2='#2448b8', buckle='#c8d0e0', mitt='#ffffff', beard='#f4f8ff')
it74 = [
    item('Czapka Mikołaja', 'czapkę Mikołaja', 'f', (104, 30, 240, 140), santa_hat(200, 140, 190, 84)),
    item('Worek z prezentami', 'worek z prezentami', 'm', (-6, 180, 160, 230),
         P('M 14 290 C -6 350, 14 400, 70 400 C 126 400, 144 350, 126 290 Q 70 306 14 290 Z', '#a8784a', 5) + gift(46, 260, 44, 46, '#e0343f', '#ffd23f') + gift(96, 258, 40, 40, '#3fae5e', '#ffffff') + P('M 14 290 Q 70 306 126 290 L 130 302 Q 70 320 10 302 Z', '#8a5a3a', 4), back=True),
    item('Dzwonek', 'dzwonek', 'm', (300, 340, 80, 90), LN('M 328 396 L 344 368', O, 9) + LN('M 328 396 L 344 368', '#a8784a', 5) + bell(352, 356, 0.9)),
    item('Lista grzecznych dzieci', 'listę grzecznych dzieci', 'f', (36, 396, 76, 92),
         P('M 50 404 H 98 V 474 H 50 Z', '#fff6dc', 4) + P('M 46 470 H 102 Q 108 478 102 484 H 46 Q 40 478 46 470 Z', '#f2d898', 3.5) + ''.join(LN('M 58 %d h 22' % y, '#c0b090', 3) + LN('M 84 %d l 3 3 l 7 -8' % (y + 1), '#3fae5e', 3) for y in (418, 434, 450))),
    item('Okularki', 'okularki', 'p', (140, 168, 120, 40), C(172, 190, 15, 'none', 4.5, '#c89000') + C(228, 190, 15, 'none', 4.5, '#c89000') + LN('M 187 188 Q 200 182 213 188', '#c89000', 3.5)),
    item('Mleko i ciasteczka', 'mleko i ciasteczka', 'p', (300, 410, 100, 76), cookie_plate(362, 462) + milk(318, 446)),
]
CH[74] = hero(74, 'Święty Mikołaj', p74, d74, it74, 'Zimowy Mikołaj', s74, 0, eye_args=('smile', O, 200, 174, 34, 1.0))

# ---------------- 75 RENIFER (wysoki, smukłe nogi) ----------------
def d75(p):
    s = ''
    for x0 in (176, 206):
        s += P('M %d 404 H %d V 466 H %d Z' % (x0, x0 + 18, x0), p['fur2'], 5) + P('M %d 464 H %d L %d 482 H %d Z' % (x0 - 2, x0 + 20, x0 + 22, x0 - 4), p['hoof'], 4.5)
    s += rad('bo' + p['id'], p['fur'], p['fur2'], .4, .3, .8) + E(200, 372, 52, 54, 'url(#bo%s)' % p['id'], 6) + E(200, 384, 30, 34, p['belly'])
    s += both(P, 'M 160 346 C 146 360, 140 384, 142 404 Q 152 410 160 402 C 160 384, 166 368, 176 358 Z', p['fur2']) + both(E, 'M 0', '') if False else both(P, 'M 160 346 C 146 360, 140 384, 142 404 Q 152 410 160 402 C 160 384, 166 368, 176 358 Z', p['fur2'])
    s += E(150, 408, 11, 8, p['hoof'], 4) + E(250, 408, 11, 8, p['hoof'], 4)
    ant = 'M 172 184 C 160 150, 150 120, 128 96 M 156 136 C 140 134, 124 126, 114 112 M 146 116 C 148 96, 156 80, 168 70 M 136 100 C 126 88, 120 74, 120 60'
    s += LN(ant, O, 15) + LN(ant, p['ant'], 8) + LN(mir(ant), O, 15) + LN(mir(ant), p['ant'], 8)
    s += both(P, 'M 128 224 C 98 214, 80 196, 82 182 C 104 180, 128 196, 140 212 Z', p['fur']) + both(F, 'M 122 218 C 104 210, 94 200, 94 192 C 108 192, 122 202, 130 212 Z', '#f8c0b0')
    s += rad('fa' + p['id'], p['fur3'], p['fur'], .4, .3, .8) + E(200, 240, 80, 74, 'url(#fa%s)' % p['id'], 6)
    s += P('M 186 172 Q 200 156 214 172 Q 206 180 200 192 Q 194 180 186 172 Z', p['fur2'], 3.5)
    s += E(200, 284, 46, 30, p['belly'], 4) + E(200, 266, 15, 10, p['nose'], 4) + E(195, 262, 4, 2.5, '#ffffff', extra='opacity=".7"')
    s += cheeks(200, 262, 54) + LN('M 200 276 v 6 M 188 284 Q 194 290 200 284 Q 206 290 212 284', O, 4)
    return s
p75 = dict(fur='#b8763c', fur2='#8a5228', fur3='#dca06a', belly='#f6e2c8', hoof='#4a2e1a', ant='#f0d6a0', nose='#5a3020')
s75 = dict(p75, fur='#e8ecf2', fur2='#b8c4d4', fur3='#ffffff', belly='#ffffff', hoof='#5a6a8a', ant='#ffe9a8', nose='#3a4a6a')
def t75(p): return C(30, 112, 15, p['belly'], 4) + C(26, 104, 8, '#ffffff')
it75 = [
    item('Szelki z dzwoneczkami', 'szelki z dzwoneczkami', 'p', (144, 330, 112, 70), LN('M 152 340 Q 200 380 248 340', O, 16) + LN('M 152 340 Q 200 380 248 340', '#e0343f', 9) + bell(176, 368, 0.45) + bell(200, 376, 0.45) + bell(224, 368, 0.45)),
    item('Szalik', 'szalik', 'm', (140, 300, 124, 110), scarf(200, 318, 100, '#3fae5e', '#ffffff', -1)),
    item('Marchewka', 'marchewkę', 'f', (96, 360, 80, 80), P('M 146 394 L 158 404 L 112 432 Q 104 436 106 428 Z', '#ff8a2e', 4) + P('M 150 396 Q 144 374 152 370 Q 156 384 158 398 Z', '#3fae5e', 3) + P('M 154 400 Q 168 380 176 384 Q 168 394 160 404 Z', '#3fae5e', 3)),
    item('Latarenka', 'latarenkę', 'f', (226, 360, 60, 90), lantern(256, 418, 0.9)),
    item('Saneczki', 'saneczki', 'p', (282, 408, 122, 76), sled(286, 416)),
    item('Wianek na porożu', 'wianek na porożu', 'm', (96, 50, 210, 130),
         ''.join(C(x, y, 10, c, 3) for x, y, c in [(128, 98, '#3fae5e'), (142, 112, '#2f8f4e'), (156, 132, '#3fae5e'), (272, 98, '#3fae5e'), (258, 112, '#2f8f4e'), (244, 132, '#3fae5e')]) +
         ''.join(C(x, y, 6, '#e0343f', 2.5) for x, y in [(134, 108), (150, 124), (266, 108), (250, 124)]) + P(star(200, 84, 20), '#ffd23f', 3.5)),
]
CH[75] = hero(75, 'Renifer', p75, d75, it75, 'Śnieżny Renifer', s75, 0, tail=t75, tp=(118, 152), ta=40, eye_args=('iris', '#6a3a1a', 200, 236, 36, 1.05))

# ---------------- 76 BAŁWANEK (duży, dwie kule) ----------------
def d76(p):
    twig = 'M 134 330 L 66 290 M 92 306 L 80 278 M 80 298 L 56 302'
    s = LN(twig, O, 12) + LN(twig, '#8a5a3a', 6) + LN(mir(twig), O, 12) + LN(mir(twig), '#8a5a3a', 6)
    s += rad('sb' + p['id'], '#ffffff', p['snow2'], .4, .3, .8) + C(200, 404, 80, 'url(#sb%s)' % p['id'], 6)
    for y in (366, 404, 442): s += C(200, y, 8, p['coal'], 2) + C(198, y - 2, 2.5, '#ffffff', extra='opacity=".4"')
    s += C(200, 250, 84, 'url(#sb%s)' % p['id'], 6) + E(160, 212, 22, 12, '#ffffff', extra='opacity=".8"')
    s += P('M 198 254 L 250 272 L 198 278 Q 190 266 198 254 Z', '#ff8a2e', 4) + LN('M 214 262 l 2 6 M 228 266 l 2 5', '#d86a1a', 2.5)
    s += cheeks(200, 270, 50, p['cheek']) + ''.join(C(x, y, 4.2, p['coal']) for x, y in [(172, 296), (184, 303), (200, 306), (216, 303), (228, 296)])
    return s
p76 = dict(snow2='#d0e2f4', coal='#2a2a30', cheek='#ff9aa8')
s76 = dict(p76, snow2='#a8d4f8', coal='#2a4a8a', cheek='#ffb0d0')
it76 = [
    item('Cylinder z ostrokrzewem', 'cylinder z ostrokrzewem', 'm', (114, 58, 176, 128),
         P('M 150 170 L 158 84 Q 200 72 242 84 L 250 170 Z', '#2a2a32', 5) + P('M 154 150 H 246 L 248 170 H 152 Z', '#e0343f', 4) + E(200, 172, 84, 13, '#2a2a32', 5) +
         P('M 222 150 Q 234 132 250 136 Q 242 144 248 152 Z', '#2f8f4e', 3) + P('M 224 152 Q 208 138 194 144 Q 204 150 200 158 Z', '#2f8f4e', 3) + C(222, 154, 5.5, '#e0343f', 2.5) + C(232, 158, 5.5, '#e0343f', 2.5)),
    item('Szalik', 'szalik', 'm', (130, 318, 140, 120), scarf(200, 334, 118, '#e0343f', '#ffffff', 1)),
    item('Miotła', 'miotłę', 'f', (290, 220, 100, 220), LN('M 318 240 L 352 400', O, 11) + LN('M 318 240 L 352 400', '#a8784a', 6) + P('M 338 394 L 366 388 L 384 432 Q 364 444 334 436 Z', '#e8c060', 4.5) + LN('M 344 404 L 342 432 M 356 402 L 358 436 M 368 400 L 374 430', '#b89030', 2.5) + LN('M 338 398 L 366 392', '#e0343f', 5)),
    item('Gil na gałązce', 'gila na gałązce', 'm', (30, 240, 80, 70), E(68, 274, 20, 16, '#e0343f', 4) + C(56, 262, 12, '#2a2a32', 3.5) + P('M 44 262 L 36 266 L 46 268 Z', '#2a2a32', 2) + C(54, 260, 2.4, '#ffffff') + P('M 82 270 L 98 266 L 92 282 Z', '#5a5a66', 3) + LN('M 66 290 v 6 M 72 290 v 6', O, 3)),
    item('Śnieżna kula', 'śnieżną kulę', 'f', (10, 398, 100, 88), P('M 24 466 H 96 L 90 482 H 30 Z', '#a8784a', 4) + C(60, 432, 36, '#dff1ff', 4.5, extra='fill-opacity=".9"') + P('M 60 412 L 76 446 H 44 Z', '#2f8f4e', 3) + E(60, 456, 26, 6, '#ffffff') + C(46, 420, 2.5, '#ffffff') + C(74, 426, 2, '#ffffff')),
    item('Rękawiczki', 'rękawiczki', 'p', (30, 260, 344, 70), ''.join(P('M %d 286 q -14 -2 -16 12 q 0 16 16 16 q 16 0 16 -14 q 0 -8 -6 -10 q 2 -10 -6 -10 q -6 0 -4 6 Z' % x, '#3a7ad8', 4) for x in (62, 340)) + LN('M 50 302 h 22 M 328 302 h 22', '#ffffff', 4)),
]
CH[76] = hero(76, 'Bałwanek', p76, d76, it76, 'Lodowy Bałwanek', s76, 0, eye_args=('coal', O, 200, 236, 32, 1.0))

# ---------------- 77 PIERNICZEK (płaski, średni) ----------------
def d77(p):
    s = ''
    limbs = 'M 174 360 L 112 384 M 226 360 L 288 384 M 184 420 L 166 464 M 216 420 L 234 464'
    s += LN(limbs, O, 50) + LN(limbs, p['dough'], 38)
    s += E(200, 388, 50, 60, p['dough'], 6) + C(200, 272, 70, p['dough'], 6)
    s += F('M 142 332 Q 200 348 258 332 Q 240 360 200 362 Q 160 360 142 332 Z', p['dough'])   # szyja (bez obrysu)
    ic = 'M 114 368 q 6 8 0 16 q -6 8 0 16 M 286 368 q -6 8 0 16 q 6 8 0 16 M 150 460 q 8 -6 16 0 q 8 6 16 0 M 218 460 q 8 -6 16 0 q 8 6 16 0'
    s += LN(ic, p['icing'], 5)
    for y, c in ((364, p['b1']), (392, p['b2']), (420, p['b1'])): s += C(200, y, 9, c, 3.5) + C(197, y - 3, 2.5, '#ffffff', extra='opacity=".6"')
    s += LN('M 150 230 Q 200 206 250 230', p['icing'], 5, 'stroke-dasharray="2 10"')
    s += cheeks(200, 292, 40, '#ff8a9a', 13, 9) + LN('M 178 302 Q 200 322 222 302', p['icing'], 6)
    return s
p77 = dict(dough='#c97a3a', icing='#ffffff', b1='#e0343f', b2='#3fae5e')
s77 = dict(p77, dough='#fff0dc', icing='#ff8fb8', b1='#5ab0f0', b2='#ff8fb8')
it77 = [
    item('Lukrowa muszka', 'lukrową muszkę', 'f', (160, 320, 80, 46), P('M 200 342 L 170 326 Q 162 342 170 358 Z M 200 342 L 230 326 Q 238 342 230 358 Z', '#ff8fb8', 4) + C(200, 342, 7, '#ffffff', 3.5)),
    item('Lizak', 'lizak', 'm', (60, 300, 80, 120), LN('M 108 390 L 94 344', O, 8) + LN('M 108 390 L 94 344', '#ffffff', 4) + C(88, 328, 24, '#ff5a9a', 4.5) + LN('M 88 328 m -14 0 a 14 14 0 1 1 14 14 a 8 8 0 1 1 -8 -8', '#ffffff', 4)),
    item('Wałek do ciasta', 'wałek do ciasta', 'm', (256, 350, 120, 64), P('M 272 368 H 352 V 398 H 272 Z', '#f0c890', 4.5) + LN('M 260 383 H 272 M 352 383 H 366', O, 10) + LN('M 260 383 H 272 M 352 383 H 366', '#c8904a', 5) + LN('M 284 376 h 50', '#ffffff', 3, 'opacity=".6"')),
    item('Szklanka mleka', 'szklankę mleka', 'f', (290, 418, 60, 68), milk(320, 452)),
    item('Talerz z ciastkami', 'talerz z ciastkami', 'm', (10, 430, 104, 52), cookie_plate(62, 452)),
    item('Kokardka', 'kokardkę', 'f', (150, 182, 110, 64), P('M 204 214 L 166 194 Q 154 214 166 234 Z M 204 214 L 242 194 Q 254 214 242 234 Z', '#e0343f', 4.5) + C(204, 214, 9, '#ffd23f', 3.5) + LN('M 170 202 l 12 8 M 238 202 l -12 8', '#ff8a92', 3)),
]
CH[77] = hero(77, 'Pierniczek', p77, d77, it77, 'Lukrowy Pierniczek', s77, 0, eye_args=('round', O, 200, 270, 26, 0.95))

# ---------------- 78 PINGWINEK (malutki) ----------------
def d78(p):
    s = E(176, 480, 22, 9, p['feet'], 4) + E(224, 480, 22, 9, p['feet'], 4)
    s += both(P, 'M 128 374 C 104 392, 96 420, 100 440 Q 116 436 128 420 C 134 404, 138 392, 140 382 Z', p['body2'])
    s += rad('pg' + p['id'], p['body1'], p['body2'], .4, .3, .8) + E(200, 396, 80, 88, 'url(#pg%s)' % p['id'], 6)
    s += F('M 200 330 C 176 312, 140 330, 146 362 C 150 382, 170 388, 200 380 C 230 388, 250 382, 254 362 C 260 330, 224 312, 200 330 Z', p['face'])
    s += E(200, 432, 52, 46, p['face'])
    s += cheeks(200, 366, 42) + P('M 188 364 L 212 364 L 200 380 Z', p['beak'], 3.5)
    if p.get('patch'): s += both(F, 'M 136 334 Q 140 316 156 316 Q 150 330 148 346 Z', p['patch'])
    return s
p78 = dict(body1='#4a5262', body2='#262a34', face='#ffffff', feet='#ffb02e', beak='#ffb02e')
s78 = dict(p78, body1='#7a8aa8', body2='#3a4a6a', face='#fff6dc', feet='#f2b632', beak='#f2b632', patch='#ffc640')
it78 = [
    item('Nauszniki', 'nauszniki', 'p', (120, 290, 160, 80), LN('M 146 336 Q 200 280 254 336', O, 10) + LN('M 146 336 Q 200 280 254 336', '#ff8fb8', 5) + ''.join(''.join(C(x + dx, 340 + dy, 9, '#ffffff', 3) for dx, dy in [(-6, -6), (6, -6), (-6, 6), (6, 6)]) + C(x, 340, 10, '#ffd0e0') for x in (142, 258))),
    item('Szalik', 'szalik', 'm', (140, 362, 124, 100), scarf(200, 384, 100, '#3ab0c8', '#ffffff', 1)),
    item('Rybka', 'rybkę', 'f', (64, 400, 70, 50), P('M 76 424 Q 96 406 118 422 Q 96 440 76 424 Z', '#ff8a5a', 4) + P('M 118 422 L 130 412 L 130 434 Z', '#ff8a5a', 4) + C(88, 420, 2.5, O)),
    item('Kubek kakao', 'kubek kakao', 'm', (272, 380, 70, 80), mug(302, 426, 0.95, '#e0343f')),
    item('Kra lodowa', 'krę lodową', 'f', (282, 448, 116, 40), P('M 290 470 L 302 456 L 380 452 L 394 466 L 384 480 L 300 482 Z', '#dff1ff', 4.5) + LN('M 300 472 L 386 470', '#a8d0f0', 3)),
    item('Śnieżki', 'śnieżki', 'p', (10, 436, 96, 50), C(36, 466, 16, '#ffffff', 4) + C(70, 470, 14, '#ffffff', 4) + C(54, 448, 13, '#ffffff', 4) + LN('M 26 472 q 8 6 18 2', '#b8d8f4', 3)),
]
CH[78] = hero(78, 'Pingwinek', p78, d78, it78, 'Cesarski Pingwinek', s78, 0, eye_args=('round', O, 200, 350, 26, 0.9))

# ---------------- 79 ANIOŁEK (średni) ----------------
def d79(p):
    W = 'M 168 352 C 130 300, 74 300, 66 330 C 78 338, 70 354, 86 360 C 80 374, 92 388, 112 382 C 112 398, 132 404, 148 392 C 160 386, 168 372, 172 362 Z'
    s = both(P, W, '#ffffff') + both(LN, 'M 88 338 Q 124 340 160 358 M 100 364 Q 130 362 160 366', '#e0d6f0', 3)
    s += E(178, 478, 14, 8, SKIN, 4) + E(222, 478, 14, 8, SKIN, 4)
    s += lin('rb' + p['id'], p['robe'], p['robe2']) + P('M 170 344 C 150 390, 132 440, 128 470 Q 200 486 272 470 C 268 440, 250 390, 230 344 Z', 'url(#rb%s)' % p['id'])
    s += LN('M 134 462 Q 200 478 266 462', p['trim'], 6) + P(star(200, 420, 12), p['trim'], 2.5)
    s += both(P, 'M 172 352 C 156 364, 146 386, 144 404 Q 156 412 164 404 C 166 388, 172 374, 182 366 Z', p['robe']) + C(146, 410, 11, SKIN, 4) + C(254, 410, 11, SKIN, 4)
    s += rad('fa' + p['id'], SKIN2, SKIN) + C(200, 272, 76, 'url(#fa%s)' % p['id'], 6)
    curls = [(132, 250, 20), (140, 222, 22), (162, 200, 22), (190, 192, 22), (218, 194, 22), (244, 204, 22), (264, 228, 22), (270, 256, 19), (126, 278, 16), (274, 282, 16)]
    s += ''.join(C(x, y, r, p['hair'], 5) for x, y, r in curls) + ''.join(C(x, y, r - 4, p['hair']) for x, y, r in curls)
    s += F('M 150 228 Q 200 210 250 228 Q 230 244 200 240 Q 170 244 150 228 Z', p['hair'])
    s += cheeks(200, 300, 42) + smile(200, 312, 9)
    return s
p79 = dict(robe='#ffffff', robe2='#eee6ff', trim='#f2b632', hair='#ffd25a')
s79 = dict(p79, robe='#ffe8f2', robe2='#ffc4dc', hair='#f0a860')
it79 = [
    item('Aureola', 'aureolę', 'f', (116, 140, 168, 52), E(200, 166, 76, 16, 'none', 9) + E(200, 166, 76, 16, 'none', 6, '#ffd23f') + E(200, 163, 72, 11, 'none', 2, '#fff6c0')),
    item('Złota harfa', 'złotą harfę', 'f', (82, 330, 80, 110), P('M 100 430 Q 86 372 112 344 Q 134 330 150 348 Q 136 356 130 372 Q 126 404 144 430 Z', '#f2b632', 4.5) + LN('M 112 426 L 118 358 M 122 426 L 126 354 M 132 428 L 132 362', '#fff3c0', 2.5)),
    item('Gwiezdna różdżka', 'gwiezdną różdżkę', 'f', (236, 300, 80, 120), LN('M 256 412 L 284 334', O, 8) + LN('M 256 412 L 284 334', '#ffffff', 4) + P(star(288, 326, 20), '#ffd23f', 3.5) + C(306, 306, 3, '#ffd23f') + C(270, 312, 2.5, '#ffd23f')),
    item('Gwiezdny pył', 'gwiezdny pył', 'm', (40, 150, 320, 190), ''.join(P(star(x, y, r), '#ffd23f', 2.5) for x, y, r in [(64, 220, 12), (96, 170, 8), (334, 196, 13), (308, 160, 8), (330, 300, 8), (60, 300, 8)])),
    item('Obłoczek', 'obłoczek', 'm', (290, 410, 112, 76), P('M 304 476 Q 290 476 292 460 Q 294 442 314 446 Q 316 426 340 428 Q 356 416 372 432 Q 396 430 396 452 Q 404 472 388 476 Z', '#ffffff', 4.5) + P(star(344, 426, 12), '#ffd23f', 3)),
    item('Złota szarfa', 'złotą szarfę', 'f', (146, 366, 108, 40), P('M 152 376 Q 200 392 248 376 L 248 390 Q 200 406 152 390 Z', '#f2b632', 4) + C(200, 390, 6, '#fff3c0', 2.5)),
]
CH[79] = hero(79, 'Aniołek', p79, d79, it79, 'Różany Aniołek', s79, 0, eye_args=('sparkle', '#5ab8ff', 200, 284, 32, 0.95))

# ---------------- 80 MIŚ POLARNY (duży, puszysty) ----------------
def d80(p):
    s = ''
    for cx in (160, 240):
        s += E(cx, 462, 36, 22, p['fur'], 6) + E(cx, 466, 16, 10, p['pad'])
    s += rad('bb' + p['id'], p['fur2'], p['fur'], .4, .3, .8) + E(200, 380, 112, 96, 'url(#bb%s)' % p['id'], 6) + E(200, 400, 66, 60, p['belly'])
    s += both(P, 'M 104 330 C 76 346, 62 376, 66 404 Q 88 418 104 404 C 104 380, 112 362, 126 350 Z', p['fur']) + E(80, 408, 18, 14, p['pad'], 4) + E(320, 408, 18, 14, p['pad'], 4)
    s += C(122, 138, 30, p['fur'], 6) + C(278, 138, 30, p['fur'], 6) + C(122, 140, 16, p['pad']) + C(278, 140, 16, p['pad'])
    s += C(200, 212, 98, 'url(#bb%s)' % p['id'], 6) if False else E(200, 212, 102, 90, 'url(#bb%s)' % p['id'], 6)
    s += E(200, 250, 48, 36, p['belly'], 4) + E(200, 234, 17, 12, '#2a2a30', 3) + E(195, 230, 5, 3, '#ffffff', extra='opacity=".6"')
    s += LN('M 200 246 v 8 M 184 256 Q 192 264 200 256 Q 208 264 216 256', O, 4.5) + cheeks(200, 238, 70)
    return s
p80 = dict(fur='#f4f6fa', fur2='#ffffff', belly='#ffffff', pad='#b8c4d4')
s80 = dict(p80, fur='#a8703f', fur2='#d8a06a', belly='#f2dcc0', pad='#6a4024')
it80 = [
    item('Czapka z pomponem', 'czapkę z pomponem', 'f', (112, 60, 176, 110), P('M 122 158 C 122 104, 158 84, 200 84 C 242 84, 278 104, 278 158 Z', '#e0343f', 5) + LN('M 132 128 l 12 -10 l 12 10 l 12 -10 l 12 10 l 12 -10 l 12 10 l 12 -10 l 12 10 l 12 -10 l 12 10 l 12 -10', '#ffffff', 4) + C(200, 80, 17, '#ffffff', 4.5) + P('M 116 150 H 284 V 168 H 116 Z', '#ffffff', 5)),
    item('Szalik w paski', 'szalik w paski', 'm', (120, 284, 160, 124), scarf(200, 300, 150, '#3fae5e', '#ffffff', -1)),
    item('Kubek kakao', 'kubek kakao', 'm', (284, 352, 80, 90), mug(322, 398, 1.1, '#3a7ad8')),
    item('Słoik miodu', 'słoik miodu', 'm', (40, 350, 76, 90), P('M 52 384 H 104 V 430 Q 78 440 52 430 Z', '#ffc640', 4.5, extra='fill-opacity=".95"') + P('M 48 370 H 108 V 386 H 48 Z', '#e0343f', 4) + LN('M 60 404 h 34', '#ffffff', 3, 'opacity=".6"')),
    item('Sanki', 'sanki', 'p', (282, 418, 122, 72), sled(286, 424, '#3a7ad8')),
    item('Mały bałwanek', 'małego bałwanka', 'm', (10, 408, 80, 80), C(50, 462, 22, '#ffffff', 4) + C(50, 428, 16, '#ffffff', 4) + C(45, 425, 2.5, O) + C(55, 425, 2.5, O) + P('M 50 430 L 62 434 L 50 436 Z', '#ff8a2e', 2) + P('M 38 414 H 62 V 408 H 38 Z', '#2a2a32', 3)),
]
CH[80] = hero(80, 'Miś Polarny', p80, d80, it80, 'Miś Brunatny', s80, 0, eye_args=('round', O, 200, 206, 44, 0.85))

# ---------------- 81 PANI MIKOŁAJOWA (średnia, pulchna) ----------------
def d81(p):
    s = E(176, 476, 20, 9, '#2a2a32', 4) + E(224, 476, 20, 9, '#2a2a32', 4)
    s += rad('dr' + p['id'], p['dress'], p['dress2'], .4, .3, .8) + P('M 160 336 C 130 380, 116 430, 118 468 Q 200 484 282 468 C 284 430, 270 380, 240 336 Z', 'url(#dr%s)' % p['id'])
    s += ''.join(C(124 + k * 16, 468 + (k % 2) * 2 - abs(k - 4.5) * 0.6, 10, '#ffffff', 3.5) for k in range(10))
    s += both(P, 'M 164 344 C 142 358, 128 384, 126 408 Q 140 416 150 406 C 152 386, 160 370, 174 360 Z', p['dress']) + C(130, 412, 12, SKIN, 4) + C(270, 412, 12, SKIN, 4)
    s += C(200, 168, 32, p['hair'], 5) + C(196, 162, 12, '#ffffff', extra='opacity=".5"')
    s += rad('fa' + p['id'], SKIN2, SKIN) + C(200, 256, 76, 'url(#fa%s)' % p['id'], 6)
    s += P('M 126 262 C 116 200, 160 182, 200 184 C 240 182, 284 200, 274 262 C 262 228, 236 214, 200 222 C 164 214, 138 228, 126 262 Z', p['hair'], 5)
    s += cheeks(200, 280, 44, '#ff8a9a', 16, 9) + smile(200, 292, 10)
    return s
p81 = dict(dress='#ff4a52', dress2='#c01e2a', hair='#f2f2f6')
s81 = dict(p81, dress='#4cbe6a', dress2='#2f8f4e', hair='#e8d0a8')
it81 = [
    item('Fartuszek z serduszkiem', 'fartuszek z serduszkiem', 'm', (150, 334, 100, 140), P('M 170 344 H 230 V 372 Q 246 380 248 396 L 244 462 H 156 L 152 396 Q 154 380 170 372 Z', '#ffffff', 4.5) + P('M 200 420 c -10 -7 -12 -16 -6 -20 c 3 -2 6 0 6 3 c 0 -3 3 -5 6 -3 c 6 4 4 13 -6 20 Z', '#e0343f', 2.5) + LN('M 160 462 q 10 -6 20 0 q 10 6 20 0 q 10 -6 20 0 q 10 6 20 0', '#ffb0c0', 3)),
    item('Okulary', 'okulary', 'p', (140, 248, 120, 40), C(172, 268, 16, 'none', 4.5, '#c89000') + C(228, 268, 16, 'none', 4.5, '#c89000') + LN('M 188 266 Q 200 260 212 266', '#c89000', 3.5)),
    item('Tacka z pierniczkami', 'tackę z pierniczkami', 'f', (60, 380, 116, 56), E(116, 414, 54, 12, '#c8d0dc', 4.5) + P(star(96, 402, 13, 6.5), '#c07636', 3) + C(122, 400, 11, '#f2c890', 3) + P('M 146 404 c -9 -6 -11 -14 -5 -18 c 3 -2 5 0 5 3 c 0 -3 3 -5 5 -3 c 6 4 4 12 -5 18 Z', '#c07636', 3)),
    item('Imbryk z herbatką', 'imbryk z herbatką', 'm', (262, 380, 96, 80), E(304, 424, 30, 26, '#ffffff', 4.5) + LN('M 334 418 q 16 -4 20 -18', O, 6) + LN('M 274 416 q -10 2 -10 14 q 2 10 12 8', O, 5) + E(304, 398, 12, 5, '#3fae5e', 3) + C(304, 392, 4, '#3fae5e', 2.5) + C(296, 428, 5, '#e0343f')),
    item('Koszyk z włóczką', 'koszyk z włóczką', 'm', (290, 420, 110, 66), P('M 298 444 H 392 L 384 482 H 306 Z', '#c8904a', 4.5) + LN('M 304 458 H 388 M 308 470 H 384', '#a06a2a', 2.5) + C(326, 440, 15, '#ff8fb8', 3.5) + C(358, 440, 15, '#5ab0f0', 3.5) + LN('M 340 430 L 374 412 M 346 434 L 380 418', '#a8784a', 3)),
    item('Czepek z ostrokrzewem', 'czepek z ostrokrzewem', 'm', (130, 148, 140, 60), P('M 140 196 C 144 164, 172 152, 200 152 C 228 152, 256 164, 260 196 Q 200 182 140 196 Z', '#ffffff', 4.5) + P('M 224 160 Q 236 146 250 150 Q 242 158 248 166 Z', '#2f8f4e', 3) + P('M 226 162 Q 210 150 198 156 Q 208 162 204 170 Z', '#2f8f4e', 3) + C(224, 166, 5, '#e0343f', 2.5) + C(232, 170, 5, '#e0343f', 2.5)),
]
CH[81] = hero(81, 'Pani Mikołajowa', p81, d81, it81, 'Zielona Mikołajowa', s81, 0, eye_args=('smile', O, 200, 262, 30, 1.0))

# ---------------- 82 DZIADEK DO ORZECHÓW (wysoki, chudy) ----------------
def d82(p):
    s = ''
    for x0 in (176, 206):
        s += P('M %d 396 H %d V 444 H %d Z' % (x0, x0 + 18, x0), p['pants'], 5) + P('M %d 440 H %d V 470 L %d 482 H %d Z' % (x0 - 2, x0 + 20, x0 + 24, x0 - 6), '#1e1e26', 4.5)
    s += lin('ja' + p['id'], p['coat'], p['coat2']) + P('M 156 300 H 244 L 250 410 H 150 Z', 'url(#ja%s)' % p['id'])
    for y in (318, 342, 366, 390): s += C(186, y, 5, p['gold'], 2.5) + C(214, y, 5, p['gold'], 2.5)
    s += P('M 150 398 H 250 V 410 H 150 Z', p['gold'], 3)
    s += both(P, 'M 158 304 C 146 318, 140 346, 140 372 Q 150 380 160 372 C 160 350, 164 332, 172 320 Z', p['coat']) + C(146, 380, 11, '#ffffff', 4) + C(254, 380, 11, '#ffffff', 4)
    s += P('M 152 152 Q 152 136 168 136 H 232 Q 248 136 248 152 V 290 Q 248 304 232 304 H 168 Q 152 304 152 290 Z', SKIN, 6)
    s += both(P, 'M 152 170 Q 140 200 148 250 L 158 250 L 158 170 Z', p['hair'], 4)
    s += P('M 160 252 H 240 V 296 Q 240 304 230 304 H 170 Q 160 304 160 296 Z', p['beard'], 5) + LN('M 170 268 H 230', O, 4) + LN('M 176 268 v 10 M 188 268 v 10 M 200 268 v 10 M 212 268 v 10 M 224 268 v 10', O, 2.5)
    s += P('M 200 244 C 186 232, 166 236, 160 250 C 176 250, 188 254, 200 250 C 212 254, 224 250, 240 250 C 234 236, 214 232, 200 244 Z', p['beard'], 4)
    s += E(200, 226, 10, 12, '#ffb8a0', 3.5) + C(170, 236, 9, '#ff7a84', extra='opacity=".7"') + C(230, 236, 9, '#ff7a84', extra='opacity=".7"')
    s += both(LN, 'M 172 178 l 18 4', O, 5)
    return s
p82 = dict(coat='#ff4a52', coat2='#b01e2a', pants='#2a4ab8', gold='#ffd23f', hair='#2a2a32', beard='#ffffff')
s82 = dict(p82, coat='#ffffff', coat2='#d0e2f8', pants='#2a2a32', gold='#c8d0e0', hair='#8a5a3a', beard='#f4f8ff')
it82 = [
    item('Wysoka czapa', 'wysoką czapę', 'f', (136, 20, 128, 136), P('M 150 144 L 156 44 Q 200 32 244 44 L 250 144 Z', '#1e1e26', 5) + P('M 150 128 L 250 128 L 252 146 L 148 146 Z', '#e0343f', 4) + LN('M 154 48 Q 200 38 246 48', '#ffd23f', 6) + P(star(200, 90, 17, 8, 8), '#ffd23f', 3) + P('M 200 38 Q 180 18 196 12 Q 212 18 200 38 Z', '#ffffff', 3.5)),
    item('Złote epolety', 'złote epolety', 'p', (126, 286, 148, 40), both(P, 'M 134 306 Q 134 292 152 292 Q 170 294 170 306 Z', '#ffd23f', 4) + both(LN, 'M 138 308 v 8 M 148 308 v 9 M 158 308 v 9 M 166 308 v 8', '#e0a000', 3)),
    item('Szarfa z orderem', 'szarfę z orderem', 'f', (150, 296, 104, 116), P('M 156 302 L 172 298 L 248 400 L 232 406 Z', '#ffffff', 4) + P(star(196, 352, 13, 6, 8), '#ffd23f', 3) + C(196, 352, 4, '#e0343f')),
    item('Orzech', 'orzech', 'm', (100, 362, 56, 56), P('M 128 366 C 150 366, 152 388, 148 400 C 144 412, 112 412, 108 400 C 104 388, 106 366, 128 366 Z', '#c8904a', 4.5) + LN('M 128 368 V 410 M 116 378 Q 122 388 116 398 M 140 378 Q 134 388 140 398', '#8a5a2a', 3)),
    item('Bębenek', 'bębenek', 'm', (286, 388, 112, 96), P('M 300 424 V 468 Q 342 486 384 468 V 424 Z', '#e0343f', 4.5) + E(342, 424, 42, 13, '#fff6e8', 4.5) + LN('M 302 436 L 322 466 L 342 436 L 362 466 L 382 436', '#ffd23f', 4) + LN('M 316 408 L 352 424 M 372 402 L 336 426', O, 7) + LN('M 316 408 L 352 424 M 372 402 L 336 426', '#e8c48a', 3.5)),
    item('Miseczka orzechów', 'miseczkę orzechów', 'f', (12, 420, 104, 64), P('M 22 446 Q 26 482 64 482 Q 102 482 106 446 Z', '#3a7ad8', 4.5) + E(64, 446, 42, 8, '#2a5ab8', 3.5) + ''.join(E(x, y, 11, 9, '#c8904a', 3) for x, y in [(44, 438), (64, 432), (84, 438), (54, 426), (74, 424)])),
]
CH[82] = hero(82, 'Dziadek do Orzechów', p82, d82, it82, 'Śnieżny Dziadek do Orzechów', s82, 0, eye_args=('round', O, 200, 196, 24, 1.0))

# ---------------- 83 LISEK POLARNY (niski, wielki ogon) ----------------
def d83(p):
    s = E(170, 474, 20, 10, p['fur'], 5) + E(230, 474, 20, 10, p['fur'], 5)
    s += rad('fb' + p['id'], p['fur2'], p['fur'], .4, .3, .8) + E(200, 414, 66, 66, 'url(#fb%s)' % p['id'], 6) + E(200, 424, 36, 44, p['belly'])
    s += both(P, 'M 172 410 L 168 470 L 186 470 L 188 412 Z', p['fur'])
    ear = 'M 140 246 L 128 168 Q 160 180 180 218 Z'
    s += both(P, ear, p['fur']) + both(F, 'M 144 232 L 138 188 Q 156 198 168 220 Z', p['inear']) + both(F, 'M 128 168 L 132 188 L 146 184 Q 138 172 128 168 Z', p['tip'])
    s += P('M 128 266 C 120 226, 156 206, 200 206 C 244 206, 280 226, 272 266 L 296 292 L 262 298 C 248 330, 226 346, 200 346 C 174 346, 152 330, 138 298 L 104 292 Z', 'url(#fb%s)' % p['id'])
    s += F('M 160 302 C 168 280, 232 280, 240 302 C 236 326, 220 340, 200 342 C 180 340, 164 326, 160 302 Z', p['belly'])
    s += E(200, 300, 10, 7, '#2a2a30', 3) + LN('M 200 307 v 6 M 190 314 Q 195 320 200 314 Q 205 320 210 314', O, 4) + cheeks(200, 306, 46)
    return s
p83 = dict(fur='#f2f4f8', fur2='#ffffff', belly='#ffffff', inear='#c8d0de', tip='#9aa4b8')
s83 = dict(p83, fur='#ee8a3e', fur2='#ffb472', belly='#fff4e6', inear='#ffd2b0', tip='#3a2a2a')
def t83(p):
    d = 'M 30 126 C 10 110, 2 80, 10 52 C 16 30, 34 14, 50 10 C 56 30, 58 60, 52 86 C 48 104, 40 118, 30 126 Z'
    return P(d, p['fur'], 5) + P('M 50 10 C 58 18, 60 30, 56 40 C 48 36, 40 30, 36 22 C 40 16, 44 12, 50 10 Z', p['tip'] if p['tip'] != '#3a2a2a' else '#ffffff', 3)
it83 = [
    item('Szalik-komin', 'szalik-komin', 'm', (146, 330, 108, 50), P('M 150 342 Q 200 360 250 342 L 252 364 Q 200 382 148 364 Z', '#5ab0e8', 5) + LN('M 162 348 v 20 M 176 352 v 22 M 190 354 v 22 M 204 354 v 22 M 218 354 v 22 M 232 352 v 20', '#3a90c8', 2.5)),
    item('Opaska ze śnieżynką', 'opaskę ze śnieżynką', 'f', (130, 190, 140, 70), LN('M 140 236 Q 200 196 260 236', O, 11) + LN('M 140 236 Q 200 196 260 236', '#5ab0e8', 6) + C(200, 212, 16, '#ffffff', 3.5) + LN('M 200 200 v 24 M 190 206 l 20 12 M 190 218 l 20 -12', '#5ab0e8', 3)),
    item('Gałązka jarzębiny', 'gałązkę jarzębiny', 'f', (100, 380, 76, 80), LN('M 164 452 Q 150 420 136 396', '#8a5a3a', 5) + P('M 146 420 Q 126 412 118 424 Q 132 430 146 420 Z', '#3fae5e', 3) + ''.join(C(x, y, 6, '#ff5a3a', 2.5) for x, y in [(138, 392), (150, 394), (144, 384), (156, 386)])),
    item('Latarenka', 'latarenkę', 'f', (28, 380, 70, 100), lantern(62, 440, 1.0)),
    item('Ślady w śniegu', 'ślady w śniegu', 'p', (276, 446, 128, 40), E(340, 466, 60, 14, '#ffffff', 4) + ''.join(C(x, y, 4.5, '#b8cce0') + C(x - 5, y - 6, 2, '#b8cce0') + C(x, y - 8, 2, '#b8cce0') + C(x + 5, y - 6, 2, '#b8cce0') for x, y in [(304, 470), (328, 462), (352, 472), (376, 464)])),
    item('Płatki śniegu', 'płatki śniegu', 'p', (60, 140, 290, 200), ''.join(C(x, y, r, '#ffffff', 2.5, '#9cc8ec') for x, y, r in [(84, 230, 8), (330, 200, 9), (300, 160, 6), (96, 170, 6), (316, 300, 6), (76, 310, 7)])),
]
CH[83] = hero(83, 'Lisek Polarny', p83, d83, it83, 'Rudy Lisek', s83, 0, tail=t83, tp=(128, 178), ta=55, eye_args=('iris', '#5ac0f0', 200, 266, 32, 0.95))

# ---------------- 84 CHOINKA (wysoka) ----------------
def d84(p):
    s = P('M 182 432 H 218 V 462 H 182 Z', '#8a5a3a', 5)
    s += E(178, 474, 20, 10, p['boot'], 4.5) + E(222, 474, 20, 10, p['boot'], 4.5)
    tiers = [(96, 150, 62), (160, 236, 98), (226, 330, 132), (300, 434, 160)]
    for k, (top, bot, hw) in enumerate(tiers):
        g = 'ti%d%s' % (k, p['id'])
        wave = ' '.join('Q %s %s %s %s' % (200 - hw + (j + 0.5) * hw / 3, bot + 14, 200 - hw + (j + 1) * hw / 3, bot) for j in range(6))
        s += lin(g, p['g1'], p['g2']) + P('M 200 %s L %s %s %s Z' % (top - 70 if k == 0 else top - 46, 200 + hw, bot, wave.replace('Q', 'Q', 1)) if False else 'M 200 %s L %s %s ' % (top - 70 if k == 0 else top - 46, 200 + hw, bot) + rev_wave(hw, bot) + ' Z', 'url(#%s)' % g)
        s += LN('M %s %s L %s %s' % (200 - hw * 0.55, bot - 10, 200 - hw * 0.2, top - 20), '#ffffff', 4, 'opacity=".25"')
        s += ''.join(C(200 - hw + j * hw / 3, bot + 4, 7, p['snow']) for j in range(7))
    s += cheeks(200, 318, 44) + smile(200, 326, 11)
    return s
def rev_wave(hw, bot):
    pts = []
    for j in range(6, 0, -1):
        x1 = 200 - hw + j * hw / 3; x0 = 200 - hw + (j - 1) * hw / 3
        pts.append('Q %s %s %s %s' % ((x0 + x1) / 2, bot + 14, x0, bot))
    return ' '.join(pts)
p84 = dict(g1='#4cc46a', g2='#1f7a3a', snow='#ffffff', boot='#e0343f')
s84 = dict(p84, g1='#e8f4ff', g2='#9cc4e8', snow='#ffffff', boot='#3a7ad8')
it84 = [
    item('Gwiazda na czubek', 'gwiazdę na czubek', 'f', (150, 0, 100, 96), P(star(200, 44, 38, 17), '#ffd23f', 5) + E(190, 34, 8, 5, '#ffffff', extra='opacity=".6"')),
    item('Bombki', 'bombki', 'p', (110, 120, 180, 300), ''.join(C(x, y, 11, c, 3.5) + E(x - 3, y - 4, 3, 2, '#ffffff', extra='opacity=".7"') for x, y, c in [(172, 132, '#e0343f'), (228, 144, '#3a7ad8'), (150, 214, '#ffd23f'), (252, 220, '#e0343f'), (128, 380, '#3a7ad8'), (272, 396, '#ffd23f'), (186, 414, '#ff8fd0')])),
    item('Łańcuch lampek', 'łańcuch lampek', 'm', (120, 150, 160, 120), LN('M 140 172 Q 200 196 256 168 M 128 248 Q 200 276 272 244', '#2f5a3a', 3) + ''.join(E(x, y, 5, 7, c, 3) for x, y, c in [(156, 180, '#ffd23f'), (184, 188, '#ff4a5a'), (214, 186, '#3fa7ff'), (242, 176, '#ffd23f'), (148, 258, '#ff4a5a'), (176, 266, '#3fa7ff'), (204, 266, '#ffd23f'), (234, 260, '#ff4a5a'), (260, 250, '#3fa7ff')])),
    item('Cukrowe laski', 'cukrowe laski', 'p', (60, 290, 290, 120), candy_cane(98, 312, 372, 10, 7) + candy_cane(332, 300, 360, 10, 7)),
    item('Prezenty pod choinką', 'prezenty pod choinką', 'p', (14, 400, 380, 88), gift(56, 450, 70, 58, '#e0343f', '#ffd23f') + gift(348, 452, 64, 52, '#3a7ad8', '#ffffff') + gift(110, 466, 40, 34, '#ffd23f', '#e0343f')),
    item('Czerwone kokardy', 'czerwone kokardy', 'p', (90, 220, 220, 130), ''.join(P('M %d %d l -16 -10 q -6 10 0 20 Z M %d %d l 16 -10 q 6 10 0 20 Z' % (x, y, x, y), '#e0343f', 3.5) + C(x, y, 4.5, '#ffd23f', 2.5) for x, y in [(118, 236), (282, 236), (104, 330), (296, 330)])),
]
CH[84] = hero(84, 'Choinka', p84, d84, it84, 'Śnieżna Choinka', s84, 0, eye_args=('sparkle', '#2a7a40', 200, 296, 32, 0.95))

if __name__ == '__main__':
    json.dump({str(k): v for k, v in CH.items()}, open('/home/claude/gen/cats73.json', 'w'), ensure_ascii=False)
    print('ok', len(CH))
