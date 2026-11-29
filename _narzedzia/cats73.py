# Koty 73–84 (Etap 63) – „Zimowa strona” albumu
import sys, json
sys.path.insert(0, '/home/claude/gen')
from kawaii import *

def star(cx, cy, r, ri=None, n=5, rot=-90):
    import math
    ri = ri or r * 0.45; pts = []
    for k in range(n * 2):
        rr = r if k % 2 == 0 else ri; a = math.radians(rot + k * 180 / n)
        pts.append('%.1f %.1f' % (cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return 'M ' + ' L '.join(pts) + ' Z'

def hood(id_, col, dark, inner=None, top=40):
    """kaptur kombinezonu: obejmuje głowę, otwór na buzię (evenodd)"""
    outer = "M 76 222 C 68 %d, 122 %d, 200 %d C 278 %d, 332 %d, 324 222 C 324 270, 300 300, 266 312 L 134 312 C 100 300, 76 270, 76 222 Z" % (top + 86, top, top, top, top + 86)
    hole = "M 112 214 C 112 158, 150 128, 200 128 C 250 128, 288 158, 288 214 C 288 258, 252 288, 200 288 C 148 288, 112 258, 112 214 Z"
    s = rad(id_, inner or col, col) + '<path d="%s %s" fill="url(#%s)" fill-rule="evenodd" stroke="%s" stroke-width="6" stroke-linejoin="round"/>' % (outer, hole, id_, O)
    return s

CATS = {}

# ===================== 73 RENIFER (abisyński, rudawy) =====================
def out73(p):
    s = lin('on' + p['id'], p['on1'], p['on2']) + P(TORSO_P, 'url(#on%s)' % p['id']) + E(200, 372, 44, 54, p['belly'], 5)
    s += LN("M 200 300 V 318", O, 4) + C(200, 300, 5, p['belly'], 3)
    return s, ''
p73 = dict(fur='#c8844a', fur2='#eab27a', marks=['ticked'], mark='#8a5226', ears='point', inear='#ffb3a0', wisp='#fff2e0', head='wedge', eyes='iris', eyec='#e8a020',
           mouth='open', muzc='#fff2e4', legc='#8a5a34', shoe='boot', shoec='#4a2e1a', sleeve='#9a6438', pawc='#f3dcc0', cuff='#ffffff', on1='#a8703f', on2='#86562f', belly='#f3dcc0',
           tailc='#c8844a', tailtip='#6a3a1a')
s73 = dict(p73, fur='#f2f2f6', fur2='#ffffff', mark='#c8ccd8', inear='#ffc6d2', eyec='#5ac0ff', muzc='#ffffff', legc='#5a9ad8', shoec='#2a4a7a', sleeve='#7ab8ec', pawc='#ffffff', on1='#9ad0f6', on2='#5a9ad8', belly='#ffffff', tailc='#f2f2f6', tailtip='#a8c8e8')
it73 = [
    item('Szelki z dzwoneczkami', 'szelki z dzwoneczkami', 'p', (146, 290, 108, 70),
         LN("M 156 300 Q 200 336 244 300", O, 17) + LN("M 156 300 Q 200 336 244 300", '#d8343f', 10) + ''.join(C(x, y, 9, '#f2b632', 4) + LN('M %d %d v5' % (x, y + 2), O, 3) for x, y in [(174, 326), (200, 334), (226, 326)])),
    item('Czerwony nosek', 'czerwony nosek', 'm', (184, 214, 32, 32), C(200, 230, 12, '#ff3a4a', 4) + C(196, 225, 4, '#ffffff')),
    item('Marchewka', 'marchewkę', 'f', (80, 322, 96, 104),
         P("M 140 352 L 154 366 L 98 420 Q 88 426 90 416 Z", '#ff8a2e', 4.5) + LN("M 124 370 l 8 6 M 112 384 l 8 6 M 102 398 l 7 5", '#d86a1a', 3) +
         P("M 146 356 Q 138 330 148 324 Q 152 340 154 356 Z", '#3fae5e', 3.5) + P("M 150 360 Q 164 334 174 338 Q 164 352 158 364 Z", '#3fae5e', 3.5)),
    item('Mapa lotu', 'mapę lotu', 'f', (250, 334, 104, 84),
         P("M 262 346 H 340 V 404 H 262 Z", '#fff1cc', 4.5) + P("M 256 342 Q 262 334 268 342 V 408 Q 262 416 256 408 Z", '#f2d898', 4) + P("M 336 342 Q 342 334 348 342 V 408 Q 342 416 336 408 Z", '#f2d898', 4) +
         LN("M 274 394 Q 290 360 304 380 Q 316 396 326 362", '#d8343f', 3.5, 'stroke-dasharray="2 6"') + P(star(328, 360, 9), '#ffd23f', 2.5) + P("M 272 396 l 6 -8 l 6 8 Z", '#8a5a3a', 2)),
    item('Saneczki', 'saneczki', 'p', (286, 412, 116, 72),
         P("M 300 434 H 382 V 448 H 300 Z", '#c8844a', 4.5) + P("M 300 420 H 382 V 432 H 300 Z", '#e0a066', 4) + LN("M 314 448 V 462 M 368 448 V 462", O, 5) +
         LN("M 292 464 H 380 Q 398 464 396 446 Q 394 436 386 440", O, 11) + LN("M 292 464 H 380 Q 398 464 396 446 Q 394 436 386 440", '#d8343f', 6)),
    item('Kaptur renifera', 'kaptur renifera', 'm', (24, -40, 352, 356),
         LN("M 150 52 C 140 20, 118 0, 96 -16 M 138 30 C 120 26, 104 30, 92 40 M 130 12 C 128 -8, 136 -22, 146 -32", O, 15) + LN("M 150 52 C 140 20, 118 0, 96 -16 M 138 30 C 120 26, 104 30, 92 40 M 130 12 C 128 -8, 136 -22, 146 -32", '#e8c48a', 8) +
         LN("M 250 52 C 260 20, 282 0, 304 -16 M 262 30 C 280 26, 296 30, 308 40 M 270 12 C 272 -8, 264 -22, 254 -32", O, 15) + LN("M 250 52 C 260 20, 282 0, 304 -16 M 262 30 C 280 26, 296 30, 308 40 M 270 12 C 272 -8, 264 -22, 254 -32", '#e8c48a', 8) +
         P("M 84 150 C 50 140, 30 112, 36 96 C 58 100, 84 118, 96 138 Z", '#9a6438') + F("M 78 142 C 58 134, 46 118, 48 108 C 62 112, 78 124, 86 136 Z", '#f3c0b0') +
         P("M 316 150 C 350 140, 370 112, 364 96 C 342 100, 316 118, 304 138 Z", '#9a6438') + F("M 322 142 C 342 134, 354 118, 352 108 C 338 112, 322 124, 314 136 Z", '#f3c0b0') +
         hood('hd73', '#9a6438', O, '#b8804e') + LN("M 112 214 C 112 158, 150 128, 200 128 C 250 128, 288 158, 288 214", '#f3dcc0', 5, 'opacity=".7"') +
         P("M 196 46 l -10 -6 q -6 6 0 12 Z M 204 46 l 10 -6 q 6 6 0 12 Z", '#d8343f', 3) + C(200, 46, 5, '#ffd23f', 3)),
]
CATS[73] = hero(73, 'Renifer', p73, out73, it73, 'Polarny Renifer', s73)

# ===================== 74 PINGWINEK (tuxedo) =====================
def out74(p):
    s = P(TORSO_P, p['on1']) + E(200, 374, 52, 64, p['belly'], 5)
    if p.get('patch'): s += F("M 160 300 Q 200 320 240 300 Q 236 330 200 334 Q 164 330 160 300 Z", p['patch'])
    return s, ''
p74 = dict(fur='#33333d', fur2='#585868', marks=['tux'], ears='tall', inear='#ff9ab8', wisp='#8a8a9a', head='short', eyes='iris', eyec='#c8e040', mouth='tongue',
           legc='#2a2a34', shoe='flipper', shoec='#ffb02e', sleeve='#2a2a34', pawc='#ffffff', on1='#2a2a34', belly='#ffffff', tailc='#33333d', tailtip='#ffffff', whisk='#8a8a9a')
s74 = dict(p74, fur='#b8bcc8', fur2='#e2e4ec', marks=['tux'], wisp='#ffffff', eyec='#5ab0ff', legc='#3a4a6a', shoec='#f2b632', sleeve='#3a4a6a', on1='#3a4a6a', belly='#fff6dc', patch='#ffc640', tailc='#b8bcc8', tailtip='#ffffff', whisk=O)
it74 = [
    item('Szalik w paski', 'szalik w paski', 'm', (146, 276, 108, 112),
         P("M 150 290 Q 200 314 250 290 L 252 306 Q 200 332 148 306 Z", '#3ab0c8', 5) + LN("M 170 300 l 0 14 M 200 306 l 0 16 M 230 300 l 0 14", '#ffffff', 5) +
         P("M 222 312 L 240 380 L 216 384 L 206 318 Z", '#3ab0c8', 5) + LN("M 214 336 l 22 -4 M 218 356 l 22 -4", '#ffffff', 5) + LN("M 218 384 v 6 M 226 383 v 6 M 234 382 v 6", O, 3)),
    item('Śnieżka', 'śnieżkę', 'f', (94, 352, 62, 62), C(124, 382, 24, '#ffffff', 5) + LN("M 108 388 Q 120 398 136 392", '#b8d8f4', 4) + C(116, 372, 4, '#e8f4ff')),
    item('Kra z rybką', 'krę z rybką', 'f', (282, 420, 120, 64),
         P("M 290 460 L 302 440 L 380 436 L 396 456 L 384 474 L 300 476 Z", '#dff1ff', 4.5) + LN("M 300 462 L 386 460", '#a8d0f0', 3) +
         P("M 316 446 Q 340 428 362 444 Q 340 458 316 446 Z", '#ff8a5a', 4) + P("M 362 444 L 376 434 L 376 456 Z", '#ff8a5a', 4) + C(328, 442, 2.6, O)),
    item('Mini igloo', 'mini igloo', 'n', (12, 404, 100, 80),
         P("M 18 480 V 456 Q 18 410 62 410 Q 106 410 106 456 V 480 Z", '#ffffff', 4.5) + LN("M 22 444 H 102 M 28 428 H 96 M 42 410 V 428 M 82 410 V 428 M 34 444 V 480 M 90 444 V 480", '#a8d0f0', 2.5) +
         P("M 46 480 V 462 Q 46 446 62 446 Q 78 446 78 462 V 480 Z", '#3a5a8a', 3.5)),
    item('Płetwy-rękawiczki', 'płetwy-rękawiczki', 'p', (88, 352, 224, 72),
         P("M 104 372 Q 96 400 112 418 Q 128 412 146 396 Q 148 376 136 366 Z", '#2a2a34', 4.5) + P("M 296 372 Q 304 400 288 418 Q 272 412 254 396 Q 252 376 264 366 Z", '#2a2a34', 4.5) +
         LN("M 112 404 l 10 -6 M 288 404 l -10 -6", '#5a5a6a', 3)),
    item('Kaptur pingwina', 'kaptur pingwina', 'm', (66, 24, 268, 296),
         hood('hd74', '#2a2a34', O, '#4a4a58', top=38) + LN("M 112 214 C 112 158, 150 128, 200 128 C 250 128, 288 158, 288 214 C 288 258, 252 288, 200 288 C 148 288, 112 258, 112 214 Z", '#ffffff', 12) + LN("M 106 214 C 106 152, 148 120, 200 120 C 252 120, 294 152, 294 214 C 294 262, 256 294, 200 294 C 144 294, 106 262, 106 214 Z", O, 3) +
         P("M 186 60 Q 200 52 214 60 Q 210 78 200 84 Q 190 78 186 60 Z", '#ffb02e', 4) + C(170, 66, 6, '#ffffff', 3) + C(230, 66, 6, '#ffffff', 3) + C(171, 67, 3, O) + C(229, 67, 3, O)),
]
CATS[74] = hero(74, 'Pingwinek', p74, out74, it74, 'Cesarski Pingwinek', s74)

# ===================== 75 ANIOŁEK (perski biały) =====================
def out75(p):
    i = p['id']
    s = lin('rb' + i, p['on1'], p['on2']) + P(DRESS, 'url(#rb%s)' % i) + LN("M 114 438 Q 200 458 286 438", p['trim'], 7)
    for x, y in [(150, 400), (200, 418), (250, 400), (176, 372), (226, 372)]: s += P(star(x, y, 7), p['trim'], 2)
    s += P(BODICE, 'url(#rb%s)' % i) + LN("M 160 316 Q 200 328 240 316", p['trim'], 6)
    return s, ''
p75 = dict(fur='#faf6f0', fur2='#ffffff', marks=['cream'], ears='round', inear='#ffc6d2', head='round', eyes='sparkle', eyec='#5ab8ff', lashes=True, mouth='open', cheek='#ffb0c0',
           legc='#faf6f0', shoe='paw', shoec='#ffffff', sleeve='#ffffff', sleeveshape=SLEEVE_P, pawc='#ffffff', ruff='#ffffff', on1='#ffffff', on2='#eee6ff', trim='#f2b632',
           tailc='#faf6f0', tailw=22, muzc='#ffffff')
s75 = dict(p75, fur='#f6deb0', fur2='#fff3dc', inear='#ffb8c8', eyec='#b46ae8', legc='#f6deb0', sleeve='#ffe8f2', on1='#ffe8f2', on2='#ffc4dc', trim='#f2b632', ruff='#fff3dc', tailc='#f6deb0')
WING = "M 164 300 C 124 246, 62 236, 46 266 C 58 276, 50 296, 68 302 C 58 318, 70 336, 92 330 C 90 348, 112 358, 132 344 C 148 340, 160 326, 168 312 Z"
it75 = [
    item('Skrzydełka', 'skrzydełka', 'n', (34, 226, 332, 140), both(P, WING, '#ffffff') + both(LN, "M 70 284 Q 110 286 150 304 M 82 312 Q 118 312 152 314 M 104 336 Q 130 330 156 320", '#e0d6f0', 3), back=True),
    item('Złota harfa', 'złotą harfę', 'f', (66, 318, 86, 114),
         P("M 84 424 Q 70 360 98 330 Q 122 316 140 336 Q 124 344 118 360 Q 112 396 132 424 Z", '#f2b632', 4.5) + LN("M 96 420 L 104 346 M 106 420 L 112 342 M 116 422 L 118 350", '#fff3c0', 2.5) + C(140, 336, 6, '#ffe48a', 3)),
    item('Świeczka', 'świeczkę', 'f', (254, 316, 52, 100),
         P("M 268 352 H 292 V 400 H 268 Z", '#fff8ee', 4) + P("M 256 400 H 304 Q 300 412 280 412 Q 260 412 256 400 Z", '#f2b632', 4) + LN("M 280 352 v -8", O, 3) +
         P("M 280 344 Q 270 332 280 318 Q 290 332 280 344 Z", '#ffb02e', 3) + F("M 280 340 Q 275 333 280 326 Q 285 333 280 340 Z", '#fff3a0')),
    item('Gwiezdny pył', 'gwiezdny pył', 'm', (36, 56, 328, 170), ''.join(P(star(x, y, r), '#ffd23f', 2.5) for x, y, r in [(60, 150, 13), (92, 78, 9), (340, 128, 14), (310, 70, 8), (330, 206, 9), (50, 210, 8)])),
    item('Obłoczek z gwiazdką', 'obłoczek z gwiazdką', 'm', (286, 404, 116, 80),
         P("M 300 474 Q 286 474 288 458 Q 290 440 310 444 Q 312 424 336 426 Q 352 414 368 430 Q 392 428 392 450 Q 400 470 384 474 Z", '#ffffff', 4.5) + P(star(340, 424, 13), '#ffd23f', 3)),
    item('Aureola', 'aureolę', 'f', (112, 40, 176, 56), E(200, 68, 80, 18, 'none', 9, '#3a2626') + E(200, 68, 80, 18, 'none', 6, '#ffd23f') + E(200, 64, 76, 13, 'none', 2, '#fff6c0')),
]
CATS[75] = hero(75, 'Aniołek', p75, out75, it75, 'Złoty Aniołek', s75)

# ===================== 76 BAŁWANEK (brytyjski niebieski) =====================
SNOWBODY = "M 144 282 C 106 318, 108 420, 140 446 L 260 446 C 292 420, 294 318, 256 282 Q 200 298 144 282 Z"
def out76(p):
    i = p['id']; s = lin('sb' + i, p['on1'], p['on2']) + P(SNOWBODY, 'url(#sb%s)' % i)
    for y in (326, 362, 398): s += C(200, y, 8, p['btn'], 3) + C(198, y - 2, 2.5, '#ffffff', extra='opacity=".5"')
    s += F("M 156 300 Q 150 340 156 380", 'none') + LN("M 154 318 Q 148 360 158 408", '#ffffff', 6, 'opacity=".7"')
    return s, ''
p76 = dict(fur='#8f9bb0', fur2='#bcc6d8', marks=[], ears='round', inear='#e8a8b8', head='round', eyes='iris', eyec='#f09a3a', mouth='open', muzc='#c8d0de',
           legc='#ffffff', shoe='boot', shoec='#2a2a32', sleeve='#f4f8ff', sleeveshape=SLEEVE_P, pawc='#bcc6d8', on1='#ffffff', on2='#d8e4f2', btn='#2a2a32',
           tailc='#8f9bb0', tailw=16, taild="M 30 126 C 30 100, 14 86, 20 62 C 24 46, 36 38, 44 34")
s76 = dict(p76, fur='#f4f6fa', fur2='#ffffff', inear='#ffc6d2', eyec='#4ab0ff', muzc='#ffffff', legc='#dff0ff', sleeve='#e6f4ff', pawc='#ffffff', on1='#eaf6ff', on2='#a8d4f8', btn='#2a4a8a', tailc='#f4f6fa')
it76 = [
    item('Marchewkowy nos', 'marchewkowy nos', 'm', (188, 220, 56, 28), P("M 196 226 L 240 234 L 196 242 Q 190 234 196 226 Z", '#ff8a2e', 3.5) + LN("M 210 230 l 2 4 M 222 232 l 2 3", '#d86a1a', 2.5)),
    item('Szalik', 'szalik', 'm', (140, 276, 120, 130),
         P("M 146 292 Q 200 318 254 292 L 256 310 Q 200 338 144 310 Z", '#e0343f', 5) + LN("M 168 302 l 0 16 M 200 310 l 0 18 M 232 302 l 0 16", '#ffffff', 4) +
         P("M 160 314 L 146 392 L 172 396 L 180 318 Z", '#e0343f', 5) + LN("M 152 350 l 24 4 M 150 370 l 24 4", '#ffffff', 4) + LN("M 148 396 v 7 M 157 397 v 7 M 166 398 v 7", O, 3)),
    item('Miotła', 'miotłę', 'f', (252, 282, 76, 200),
         LN("M 298 290 L 274 428", O, 11) + LN("M 298 290 L 274 428", '#a8784a', 6) + P("M 262 424 L 290 430 L 300 476 Q 282 484 252 474 Z", '#e8c060', 4.5) + LN("M 266 440 L 262 470 M 276 440 L 274 476 M 286 440 L 288 476", '#b89030', 2.5) + LN("M 262 432 L 292 438", '#d8343f', 5)),
    item('Gałązka ostrokrzewu', 'gałązkę ostrokrzewu', 'f', (82, 344, 80, 76),
         P("M 112 380 Q 96 362 84 370 Q 92 374 88 384 Q 100 384 104 396 Q 108 386 112 380 Z", '#2f8f4e', 3.5) + P("M 116 380 Q 128 358 144 360 Q 138 368 146 376 Q 134 378 132 392 Q 124 384 116 380 Z", '#2f8f4e', 3.5) +
         C(108, 390, 7, '#e0343f', 3) + C(120, 394, 7, '#e0343f', 3) + C(114, 404, 7, '#e0343f', 3) + C(105, 387, 2, '#ffffff')),
    item('Kula śnieżna', 'kulę śnieżną', 'f', (14, 392, 96, 92),
         P("M 26 466 H 98 L 92 482 H 32 Z", '#a8784a', 4) + C(62, 432, 36, '#dff1ff', 4.5, extra='fill-opacity=".9"') + P("M 62 412 L 78 446 H 46 Z", '#2f8f4e', 3) + E(62, 456, 26, 6, '#ffffff') +
         C(46, 420, 2.5, '#ffffff') + C(76, 426, 2, '#ffffff') + C(56, 440, 2, '#ffffff') + E(48, 418, 8, 4, '#ffffff', extra='opacity=".7"')),
    item('Cylinder z ostrokrzewem', 'cylinder z ostrokrzewem', 'm', (110, 4, 184, 128),
         P("M 150 110 L 158 30 Q 200 18 242 30 L 250 110 Z", '#2a2a32', 5) + P("M 154 92 L 246 92 L 248 110 L 152 110 Z", '#e0343f', 4) + E(200, 114, 86, 14, '#2a2a32', 5) +
         P("M 220 92 Q 232 74 248 78 Q 240 86 246 94 Z", '#2f8f4e', 3) + P("M 222 94 Q 206 80 192 86 Q 202 92 198 100 Z", '#2f8f4e', 3) + C(220, 96, 5.5, '#e0343f', 2.5) + C(230, 100, 5.5, '#e0343f', 2.5) +
         LN("M 168 40 L 172 84", '#5a5a66', 4, 'opacity=".7"')),
]
CATS[76] = hero(76, 'Bałwanek', p76, out76, it76, 'Lodowy Bałwanek', s76)

# ===================== 77 KOLĘDNICZKA (szylkretowa calico) =====================
def out77(p):
    i = p['id']; s = lin('sk' + i, p['on1'], p['on2']) + P(DRESS, 'url(#sk%s)' % i)
    for k, x in enumerate(range(124, 290, 22)):
        y = 436 + (8 if 150 < x < 250 else 4)
        s += C(x, y, 7, ['#ffd23f', '#3a7ad8', '#ffffff', '#3fae5e'][k % 4], 2.5) + C(x, y, 2.5, '#e0343f')
    s += LN("M 116 418 Q 200 438 284 418", p['band'], 5)
    s += P(BODICE, p['vest']) + ''.join(C(x, 298, 4, c) for x, c in [(178, '#ff5a7a'), (192, '#ffd23f'), (208, '#3fae5e'), (222, '#3a7ad8')]) + LN("M 174 308 Q 200 316 226 308", '#ffd23f', 3)
    return s, ''
p77 = dict(fur='#fffaf4', fur2='#ffffff', marks=['calico'], mark='#3a3434', mark2='#f09a48', ears='tall', earc='#f09a48', earcR='#3a3434', inear='#ffb3c6', head='short',
           eyes='wink', mouth='open', legc='#ffffff', shoe='boot', shoec='#8a3a2a', sleeve='#ffffff', sleeveshape=SLEEVE_P, pawc='#ffffff', cuff=None,
           on1='#e0343f', on2='#b8222e', band='#3a3434', vest='#2a2a34', tailc='#f09a48', tailstripe='#3a3434')
s77 = dict(p77, mark='#7a849c', mark2='#f0c8a0', earc='#f0c8a0', earcR='#7a849c', on1='#4a8ae8', on2='#2a5ab8', band='#ffffff', vest='#ffffff', shoec='#2a4a8a', tailc='#f0c8a0', tailstripe='#7a849c')
it77 = [
    item('Korale', 'korale', 'p', (150, 282, 100, 52), ''.join(C(200 + 46 * __import__('math').sin(t / 10 * 3.14159 - 1.5708) * 0 + (t - 5) * 9.5, 298 + 14 - abs(t - 5) * 2.6 + row * 10, 5.5, '#e0343f', 2.5) for row in (0, 1) for t in range(11)) + C(200, 324, 6, '#ffd23f', 2.5)),
    item('Śpiewnik', 'śpiewnik', 'm', (72, 334, 104, 80),
         P("M 80 352 L 124 360 L 124 408 L 80 400 Z", '#ffffff', 4) + P("M 124 360 L 168 352 L 168 400 L 124 408 Z", '#ffffff', 4) + P("M 78 350 L 124 358 L 170 350 L 170 354 L 124 362 L 78 354 Z", '#8a3a2a', 3) +
         LN("M 90 376 h 22 M 90 386 h 22 M 136 376 h 22 M 136 386 h 22", '#c8c0d0', 2.5) + C(100, 372, 4, O) + LN("M 104 372 v -12", O, 2.5) + C(148, 382, 4, O) + LN("M 152 382 v -12 l 6 3", O, 2.5)),
    item('Gwiazda kolędnicza', 'gwiazdę kolędniczą', 'f', (270, -4, 136, 482),
         LN("M 338 116 L 290 470", O, 11) + LN("M 338 116 L 290 470", '#a8784a', 6) +
         LN("M 302 92 Q 292 130 304 160 M 376 92 Q 388 128 378 158", '#3fae5e', 5) + LN("M 316 104 Q 310 134 320 160", '#3a7ad8', 5) +
         P(star(338, 60, 58, 31, 8, -90), '#ffd23f', 5) + P(star(338, 60, 42, 24, 8, -67.5), '#e0343f', 3.5) + C(338, 60, 18, '#ffffff', 4) + P(star(338, 60, 9), '#3a7ad8', 2)),
    item('Koszyczek z pierniczkami', 'koszyczek z pierniczkami', 'm', (12, 398, 104, 86),
         P("M 22 438 H 106 L 96 482 H 32 Z", '#c8904a', 4.5) + LN("M 26 452 H 102 M 28 466 H 100 M 44 440 V 482 M 64 440 V 482 M 84 440 V 482", '#a06a2a', 2.5) + LN("M 30 438 Q 64 394 98 438", '#a06a2a', 6) +
         P("M 48 438 c -8 -6 -10 -14 -4 -18 c 3 -2 6 0 6 2 c 0 -2 3 -4 6 -2 c 6 4 4 12 -4 18 Z", '#c07636', 3) + P(star(76, 428, 12, 6), '#c07636', 3) + LN("M 72 428 h 8", '#ffffff', 2.5)),
    item('Czerwone trzewiki', 'czerwone trzewiki', 'p', (142, 434, 116, 50),
         ''.join(P("M %d 440 L %d 462 Q %d 482 %d 480 Q %d 482 %d 462 L %d 440 Z" % (x - 18, x - 24, x - 24, x, x + 30, x + 26, x + 18), '#e0343f', 5) + LN("M %d 450 h 20" % (x - 10), '#ffd23f', 3) for x in (176, 224))),
    item('Wianek z wstążkami', 'wianek z wstążkami', 'm', (92, 72, 252, 236),
         LN("M 284 130 Q 312 190 296 250 M 294 124 Q 330 180 324 240 M 276 136 Q 290 210 270 300", '#e0343f', 7) + LN("M 294 124 Q 330 180 324 240", '#3a7ad8', 7) + LN("M 276 136 Q 290 210 270 300", '#ffd23f', 7) +
         LN("M 104 136 Q 200 66 296 136", '#2f8f4e', 12) +
         ''.join(C(x, y, 13, c, 3.5) + C(x, y, 4.5, '#ffd23f') for x, y, c in [(112, 128, '#ff5a7a'), (142, 104, '#3a7ad8'), (172, 92, '#ffffff'), (200, 88, '#e0343f'), (228, 92, '#ffd23f'), (258, 104, '#3a7ad8'), (288, 128, '#ff5a7a')])),
]
CATS[77] = hero(77, 'Kolędniczka', p77, out77, it77, 'Zimowa Kolędniczka', s77)

# ===================== 78 DZIADEK DO ORZECHÓW (rudy pręgowany) =====================
def out78(p):
    i = p['id']; s = lin('jk' + i, p['on1'], p['on2']) + P(TORSO, 'url(#jk%s)' % i)
    s += P("M 140 416 L 260 416 L 262 436 L 138 436 Z", p['pants'], 5)
    for y in (316, 342, 368, 394): s += C(182, y, 5, p['btn'], 2.5) + C(218, y, 5, p['btn'], 2.5)
    s += LN("M 182 300 L 182 404 M 218 300 L 218 404", p['btn'], 2.5, 'opacity=".6"') + P("M 162 280 Q 200 296 238 280 L 236 294 Q 200 308 164 294 Z", p['btn'], 4)
    return s, ''
p78 = dict(fur='#f2963e', fur2='#ffc07a', marks=['tabby'], mark='#c8601c', ears='tall', inear='#ffb3a0', head='short', eyes='round', mouth='open',
           legc='#2a2a34', shoe='boot', shoec='#1e1e26', sleeve='#d8343f', pawc='#ffffff', on1='#e0343f', on2='#b01e2a', pants='#2a2a34', btn='#ffd23f',
           tailc='#f2963e', tailstripe='#c8601c')
s78 = dict(p78, fur='#f6dcb4', fur2='#fff0d8', mark='#d8a870', sleeve='#f2f6ff', on1='#ffffff', on2='#d0e2f8', pants='#2a4a8a', legc='#2a4a8a', btn='#c8d0e0', shoec='#2a3a5a', tailc='#f6dcb4', tailstripe='#d8a870')
it78 = [
    item('Złote epolety', 'złote epolety', 'p', (124, 268, 152, 44),
         both(P, "M 132 290 Q 132 274 152 274 Q 172 276 172 290 Z", '#ffd23f', 4) + both(LN, "M 136 292 v 8 M 146 292 v 9 M 156 292 v 9 M 166 292 v 8", '#e0a000', 3)),
    item('Biały pas z klamrą', 'biały pas z klamrą', 'm', (150, 286, 104, 128),
         P("M 156 290 L 172 286 L 248 404 L 232 410 Z", '#ffffff', 4) + P("M 190 338 H 214 V 358 H 190 Z", '#ffd23f', 3.5) + P("M 196 344 H 208 V 352 H 196 Z", '#e0343f', 2)),
    item('Orzech włoski', 'orzech włoski', 'm', (96, 358, 56, 56),
         P("M 124 362 C 146 362, 148 384, 144 396 C 140 408, 108 408, 104 396 C 100 384, 102 362, 124 362 Z", '#c8904a', 4.5) + LN("M 124 364 V 406 M 112 374 Q 118 384 112 394 M 136 374 Q 130 384 136 394", '#8a5a2a', 3)),
    item('Bębenek', 'bębenek', 'm', (286, 384, 112, 100),
         P("M 300 420 V 468 Q 342 486 384 468 V 420 Z", '#e0343f', 4.5) + E(342, 420, 42, 13, '#fff6e8', 4.5) + LN("M 302 432 L 322 466 L 342 432 L 362 466 L 382 432", '#ffd23f', 4) +
         LN("M 300 466 Q 342 482 384 466", '#ffd23f', 5) + LN("M 316 404 L 352 420 M 372 398 L 336 422", O, 7) + LN("M 316 404 L 352 420 M 372 398 L 336 422", '#e8c48a', 3.5) + C(316, 404, 6, '#ffffff', 3) + C(372, 398, 6, '#ffffff', 3)),
    item('Miseczka orzechów', 'miseczkę orzechów', 'f', (12, 420, 104, 64),
         P("M 22 446 Q 26 482 64 482 Q 102 482 106 446 Z", '#3a7ad8', 4.5) + E(64, 446, 42, 8, '#2a5ab8', 3.5) +
         ''.join(E(x, y, 11, 9, '#c8904a', 3) + LN('M %d %d v 8' % (x, y - 4), '#8a5a2a', 2) for x, y in [(44, 438), (64, 432), (84, 438), (54, 426), (74, 424)])),
    item('Wysoka czapa', 'wysoką czapę', 'f', (130, -12, 140, 152),
         P("M 146 128 L 152 20 Q 200 8 248 20 L 254 128 Z", '#1e1e26', 5) + P("M 146 112 L 254 112 L 256 130 L 144 130 Z", '#e0343f', 4) + LN("M 150 24 Q 200 14 250 24", '#ffd23f', 6) +
         P(star(200, 66, 18, 8, 8), '#ffd23f', 3) + C(200, 66, 6, '#e0343f', 2.5) + P("M 200 14 Q 178 -8 196 -16 Q 214 -8 200 14 Z", '#ffffff', 3.5) + E(200, 132, 62, 8, '#ffd23f', 3)),
]
CATS[78] = hero(78, 'Dziadek do Orzechów', p78, out78, it78, 'Śnieżny Dziadek do Orzechów', s78)

# ===================== 79 HOKEISTKA (bengalska) =====================
def out79(p):
    i = p['id']; s = lin('jr' + i, p['on1'], p['on2']) + P(TORSO_P, 'url(#jr%s)' % i)
    s += LN("M 138 400 H 262", p['stripe'], 8) + LN("M 136 414 H 264", p['stripe'], 4)
    s += LN("M 186 326 H 214 L 198 366", p['stripe'], 9) + P("M 134 426 L 266 426 L 268 446 L 132 446 Z", '#2a2a34', 5)
    s += P("M 168 280 Q 200 300 232 280 L 228 292 Q 200 308 172 292 Z", p['stripe'], 3)
    return s, ''
def legs79(p): pass
p79 = dict(fur='#eab45a', fur2='#f8d894', marks=['spots'], mark='#6a4020', ears='tall', inear='#ffb3a0', head='wedge', eyes='iris', eyec='#7ad04a', mouth='open', muzc='#fff6e6',
           legc='#2f6fe0', shoe='skate', shoec='#2a2a34', sleeve='#2f6fe0', sleeveshape=SLEEVE_P, pawc='#eab45a', on1='#3a7af0', on2='#2456c0', stripe='#ffffff',
           tailc='#eab45a', tailstripe='#6a4020')
s79 = dict(p79, fur='#f4efe6', fur2='#ffffff', mark='#8a8a96', eyec='#4ab0ff', legc='#e0343f', sleeve='#e0343f', pawc='#f4efe6', on1='#ff4a52', on2='#b8222e', stripe='#ffd23f', tailc='#f4efe6', tailstripe='#8a8a96')
it79 = [
    item('Rękawice hokejowe', 'rękawice hokejowe', 'p', (92, 356, 216, 68),
         ''.join(P("M %d 364 H %d Q %d 364 %d 378 V 404 Q %d 418 %d 418 H %d Q %d 418 %d 404 V 378 Q %d 364 %d 364 Z" % (x - 18, x + 18, x + 30, x + 30, x + 30, x + 18, x - 18, x - 30, x - 30, x - 30, x - 18), '#e0343f', 4.5) +
                 LN("M %d 392 H %d" % (x - 28, x + 28), '#ffffff', 5) + LN("M %d 368 v 20 M %d 368 v 20" % (x - 8, x + 8), '#b8222e', 2.5) for x in (124, 276))),
    item('Kij hokejowy', 'kij hokejowy', 'm', (28, 290, 110, 194),
         LN("M 122 300 L 96 462", O, 12) + LN("M 122 300 L 96 462", '#e8c48a', 7) + P("M 92 452 L 104 462 Q 100 478 86 478 H 40 Q 34 470 44 466 Z", '#2a2a34', 4) + LN("M 112 360 l 4 18", '#ffffff', 7)),
    item('Krążek', 'krążek', 'm', (110, 456, 56, 30), E(138, 474, 22, 7, '#1e1e26', 4) + P("M 116 468 V 474 Q 138 486 160 474 V 468", '#1e1e26', 4) + E(138, 466, 22, 7, '#3a3a46', 4)),
    item('Bidon', 'bidon', 'm', (300, 398, 64, 86),
         P("M 312 420 H 352 V 478 Q 332 486 312 478 Z", '#3fae5e', 4.5) + P("M 316 408 H 348 V 420 H 316 Z", '#ffffff', 4) + P("M 326 396 H 338 V 408 H 326 Z", '#2a2a34', 3) + LN("M 316 440 H 348", '#ffffff', 4)),
    item('Bramka', 'bramkę', 'f', (50, 240, 300, 236),
         LN("M 64 468 V 260 H 336 V 468", O, 14) + LN("M 64 468 V 260 H 336 V 468", '#e0343f', 8) +
         LN("M 100 262 V 468 M 140 262 V 468 M 180 262 V 468 M 220 262 V 468 M 260 262 V 468 M 300 262 V 468 M 66 300 H 334 M 66 340 H 334 M 66 380 H 334 M 66 420 H 334", '#ffffff', 2.5, 'opacity=".9"'), back=True),
    item('Kask hokejowy', 'kask hokejowy', 'm', (100, 70, 200, 176),
         P("M 110 186 C 106 120, 150 86, 200 86 C 250 86, 294 120, 290 186 L 268 182 C 264 142, 238 122, 200 122 C 162 122, 136 142, 132 182 Z", '#2f6fe0', 5) +
         LN("M 150 100 Q 200 84 250 100", '#ffffff', 5) + C(122, 188, 10, '#2f6fe0', 4) + C(278, 188, 10, '#2f6fe0', 4) + LN("M 124 196 Q 128 236 160 256 M 276 196 Q 272 236 240 256", '#2a2a34', 4, 'opacity=".8"')),
]
CATS[79] = hero(79, 'Hokeistka', p79, out79, it79, 'Gwiazda Lodowiska', s79)

# ===================== 80 KOMINIARZ (hawański brązowy) =====================
def out80(p):
    i = p['id']; s = lin('ks' + i, p['on1'], p['on2']) + P(TORSO, 'url(#ks%s)' % i)
    s += P("M 140 416 L 260 416 L 262 436 L 138 436 Z", p['pants'], 5)
    for y in (322, 350, 378): s += C(180, y, 5, p['btn'], 2.5) + C(220, y, 5, p['btn'], 2.5)
    s += P("M 166 280 L 200 318 L 234 280 Q 200 292 166 280 Z", '#ffffff', 3.5) + P("M 194 306 L 206 306 L 204 330 L 196 330 Z", '#e0343f', 2.5)
    return s, ''
p80 = dict(fur='#7a4a32', fur2='#a87050', marks=['soot'], ears='big', inear='#e8a0a0', wisp='#c8a088', head='short', eyes='sparkle', eyec='#8ad85a', mouth='open', muzc='#b88a6a',
           legc='#24242c', shoe='boot', shoec='#14141a', sleeve='#2a2a32', pawc='#a87050', on1='#34343e', on2='#1e1e26', pants='#24242c', btn='#ffd23f', tailc='#7a4a32', tailw=11)
s80 = dict(p80, fur='#2e2a32', fur2='#4a4452', marks=[], wisp='#8a8a9a', inear='#ff9ab8', eyec='#ffd23f', muzc='#5a5462', pawc='#4a4452', sleeve='#f2c040', on1='#ffd860', on2='#e0a820', pants='#ffffff', legc='#ffffff', btn='#ffffff', tailc='#2e2a32', whisk='#8a8a9a')
it80 = [
    item('Złoty guzik', 'złoty guzik', 'm', (176, 312, 48, 48), C(200, 336, 20, '#ffd23f', 4.5) + C(193, 330, 3, '#c89000') + C(207, 330, 3, '#c89000') + C(193, 342, 3, '#c89000') + C(207, 342, 3, '#c89000') + E(194, 326, 6, 3, '#fff6c0')),
    item('Czterolistna koniczynka', 'czterolistną koniczynkę', 'f', (84, 336, 72, 80),
         LN("M 122 380 Q 118 400 126 412", '#2f8f4e', 5) + ''.join(P("M 122 380 c %s" % d, '#3fae5e', 3.5) for d in ["-4 -10 -18 -14 -20 -4 c -2 8 10 8 20 4 Z", "4 -10 18 -14 20 -4 c 2 8 -10 8 -20 4 Z", "-12 -2 -20 6 -14 14 c 6 6 14 -4 14 -14 Z", "12 -2 20 6 14 14 c -6 6 -14 -4 -14 -14 Z"])),
    item('Szczotka kominiarska', 'szczotkę kominiarską', 'f', (226, 262, 132, 214),
         E(260, 300, 34, 20, 'none', 7, '#8a6a4a', 'transform="rotate(-20 260 300)"') + E(260, 300, 34, 20, 'none', 3, '#c8a07a', 'transform="rotate(-20 260 300)"') +
         LN("M 288 312 Q 310 360 300 410", '#8a6a4a', 5) + C(300, 420, 10, '#8a8a96', 4) +
         ''.join(LN("M 300 446 l %d %d" % (dx, dy), '#14141a', 5) for dx, dy in [(-32, 0), (32, 0), (0, -26), (0, 28), (-24, -18), (24, -18), (-24, 20), (24, 20)]) + C(300, 446, 12, '#14141a')),
    item('Drabinka', 'drabinkę', 'f', (40, 110, 150, 372),
         LN("M 56 476 L 140 120 M 102 476 L 182 126", O, 14) + LN("M 56 476 L 140 120 M 102 476 L 182 126", '#c8904a', 8) +
         ''.join(LN("M %d %d L %d %d" % (64 + k * 12.3, 442 - k * 52, 108 + k * 11.6, 446 - k * 52), O, 11) + LN("M %d %d L %d %d" % (64 + k * 12.3, 442 - k * 52, 108 + k * 11.6, 446 - k * 52), '#e0b070', 6) for k in range(7)), back=True),
    item('Świnka na szczęście', 'świnkę na szczęście', 'f', (286, 412, 116, 72),
         E(342, 452, 40, 26, '#ffb0c8', 4.5) + C(370, 438, 18, '#ffb0c8', 4.5) + P("M 358 424 L 360 410 L 370 420 Z", '#ff8aa8', 3) + E(384, 442, 8, 6, '#ff8aa8', 3) + C(382, 441, 1.8, O) + C(387, 441, 1.8, O) + C(368, 432, 2.6, O) +
         LN("M 318 470 v 10 M 336 474 v 8 M 350 474 v 8 M 364 468 v 10", O, 6) + LN("M 304 448 q -10 -6 -6 -14 q 8 0 2 8", O, 3) + P("M 330 436 Q 340 428 350 436", '#ffd23f', 3)),
    item('Czapka kominiarza', 'czapkę kominiarza', 'f', (116, 60, 176, 90),
         P("M 130 128 C 128 90, 160 70, 200 70 C 240 70, 272 90, 270 128 Z", '#1e1e26', 5) + P("M 126 124 H 274 V 138 H 126 Z", '#1e1e26', 4.5) + P("M 230 136 Q 270 136 288 148 Q 250 152 222 142 Z", '#14141a', 4) +
         C(200, 102, 13, '#ffd23f', 4) + P(star(200, 102, 7), '#e0a000', 1.5)),
]
CATS[80] = hero(80, 'Kominiarz', p80, out80, it80, 'Złoty Kominiarz', s80)

# ===================== 81 KAKAOWA BARISTKA (szkocka zwisłoucha kremowa) =====================
def out81(p):
    i = p['id']; s = lin('sw' + i, p['on1'], p['on2']) + P(TORSO_P, 'url(#sw%s)' % i)
    s += LN("M 140 420 H 260", p['rib'], 5) + LN("M 142 430 H 258", p['rib'], 3) + P("M 168 278 Q 200 300 232 278 L 228 290 Q 200 310 172 290 Z", p['rib'], 3)
    for x, y in [(162, 330), (238, 334), (182, 380), (222, 372), (200, 342)]: s += C(x, y, 4, p['dot'])
    return s, ''
p81 = dict(fur='#f3d2a2', fur2='#fbe8c8', marks=['tabby'], mark='#e2b47e', ears='fold', head='round', eyes='happy', mouth='open', muzc='#fff8ee',
           legc='#4a6aa8', shoe='boot', shoec='#6a3a2a', sleeve='#ff9ab8', sleeveshape=SLEEVE_P, pawc='#fbe8c8', cuff='#ffd0de', on1='#ffaac6', on2='#f080a8', rib='#ffd0de', dot='#ffffff',
           tailc='#f3d2a2', tailstripe='#e2b47e', tailw=15)
s81 = dict(p81, fur='#fff6f2', fur2='#ffffff', mark='#f8c8cc', muzc='#ffffff', on1='#ff5a62', on2='#d8343f', rib='#ffffff', dot='#ffe0e4', sleeve='#ff5a62', cuff='#ffffff', pawc='#ffffff', legc='#ffffff', shoec='#d8343f', tailc='#fff6f2', tailstripe='#f8c8cc')
it81 = [
    item('Fartuszek', 'fartuszek', 'm', (146, 292, 108, 154),
         P("M 170 300 H 230 V 340 Q 252 344 256 360 L 252 440 H 148 L 144 360 Q 148 344 170 340 Z", '#8a5a3a', 4.5) + P("M 176 380 H 224 V 412 H 176 Z", '#a87050', 3.5) +
         P("M 200 396 c -8 -5 -10 -12 -5 -15 c 3 -2 5 0 5 2 c 0 -2 2 -4 5 -2 c 5 3 3 10 -5 15 Z", '#ffffff', 2) + LN("M 170 300 L 160 286 M 230 300 L 240 286", '#8a5a3a', 5)),
    item('Tacka z ciasteczkami', 'tackę z ciasteczkami', 'f', (54, 340, 124, 64),
         E(116, 384, 58, 13, '#c8d0dc', 4.5) + E(116, 382, 50, 9, '#e8eef4') + P(star(92, 370, 14, 7), '#c07636', 3) + C(118, 368, 12, '#f2c890', 3) + C(118, 368, 3, '#e0343f') +
         P("M 146 374 c -10 -6 -12 -16 -6 -20 c 4 -2 6 0 6 3 c 0 -3 3 -5 6 -3 c 6 4 4 14 -6 20 Z", '#ff9ab8', 3)),
    item('Dzbanuszek mleka', 'dzbanuszek mleka', 'm', (256, 336, 76, 80),
         P("M 266 354 H 306 L 312 404 Q 288 414 262 404 Z", '#ffffff', 4.5) + LN("M 308 362 Q 326 366 322 384 Q 318 396 308 394", O, 5) + P("M 264 354 L 258 344 L 272 350 Z", '#ffffff', 3.5) + LN("M 268 376 H 308 M 266 388 H 310", '#5ab0ff', 3.5)),
    item('Garnuszek czekolady', 'garnuszek czekolady', 'm', (288, 380, 112, 104),
         P("M 300 424 H 372 V 470 Q 336 486 300 470 Z", '#e0343f', 4.5) + E(336, 424, 36, 9, '#6a3a1e', 4) + LN("M 372 436 H 392", O, 7) + LN("M 300 440 H 372", '#ffffff', 4) +
         LN("M 320 410 q -6 -8 0 -16 q 6 -8 0 -16 M 340 412 q -6 -8 0 -16 q 6 -8 0 -16 M 360 410 q -6 -8 0 -16", '#ffffff', 3.5, 'opacity=".85"') + C(326, 422, 4.5, '#ffffff') + C(344, 424, 4.5, '#ffffff')),
    item('Słoik pianek', 'słoik pianek', 'm', (14, 400, 84, 84),
         P("M 22 420 H 90 V 476 Q 56 486 22 476 Z", '#e8f4ff', 4.5, extra='fill-opacity=".9"') + P("M 20 406 H 92 V 420 H 20 Z", '#ff9ab8', 4) +
         ''.join(P("M %d %d h 14 v 12 h -14 Z" % (x, y), c, 2.5) for x, y, c in [(30, 452, '#ffffff'), (50, 456, '#ffd0de'), (68, 450, '#ffffff'), (38, 434, '#ffd0de'), (60, 432, '#ffffff')])),
    item('Opaska z piernikiem', 'opaskę z piernikiem', 'f', (104, 84, 192, 76),
         LN("M 112 150 Q 200 76 288 150", O, 13) + LN("M 112 150 Q 200 76 288 150", '#ff9ab8', 7) +
         P("M 236 100 l -30 -14 q -6 14 0 28 Z M 236 100 l 30 -14 q 6 14 0 28 Z", '#e0343f', 3.5) + C(236, 100, 10, '#c07636', 3.5) + C(233, 98, 1.8, O) + C(239, 98, 1.8, O) + LN("M 232 104 Q 236 107 240 104", '#ffffff', 2)),
]
CATS[81] = hero(81, 'Kakaowa Baristka', p81, out81, it81, 'Truskawkowa Baristka', s81)

# ===================== 82 LISEK POLARNY (syberyjski srebrny) =====================
def out82(p):
    i = p['id']; s = lin('pk' + i, p['on1'], p['on2']) + P(TORSO_P, 'url(#pk%s)' % i)
    s += LN("M 200 330 V 440", p['zip'], 4) + ''.join(C(140 + k * 12, 440 + (k % 2) * 3, 9, p['fluff'], 3) for k in range(11))
    return s, ''
p82 = dict(fur='#c4c8d2', fur2='#f2f4f8', marks=['tabby'], mark='#7a808e', ears='tall', tufts=True, tuftc='#c4c8d2', inear='#ffc6d2', head='long', eyes='iris', eyec='#6ad0f0', mouth='open',
           legc='#f4f6fa', shoe='fluffy', shoec='#a8b4c8', cuffc='#ffffff', sleeve='#f4f6fa', sleeveshape=SLEEVE_P, pawc='#f2f4f8', cuff='#ffffff', ruff='#ffffff', on1='#ffffff', on2='#dde6f2', zip='#a8b4c8', fluff='#ffffff',
           tailc='#c4c8d2', tailstripe='#7a808e', tailw=22)
s82 = dict(p82, fur='#e8843a', fur2='#ffb070', mark='#b85a1e', tuftc='#e8843a', eyec='#f0b030', inear='#ffb3a0', on1='#fff6e8', on2='#f2dcc0', legc='#fff6e8', sleeve='#fff6e8', shoec='#8a5a3a', zip='#c89060', tailc='#e8843a', tailstripe='#b85a1e')
it82 = [
    item('Puszysty ogon', 'puszysty ogon', 'm', (226, 296, 178, 190),
         P("M 250 440 C 300 470, 380 460, 392 400 C 402 350, 372 304, 336 308 C 360 330, 362 370, 340 396 C 316 420, 280 420, 256 404 Z", '#ffffff', 5) + P("M 336 308 C 350 300, 372 312, 380 334 C 366 326, 352 322, 340 326 Z", '#9aa4b8', 3.5) +
         LN("M 290 432 Q 330 436 356 410 M 300 418 Q 330 418 346 396", '#dfe6f0', 3), back=True),
    item('Szalik-komin', 'szalik-komin', 'm', (146, 278, 108, 48), P("M 150 288 Q 200 306 250 288 L 252 312 Q 200 330 148 312 Z", '#5ab0e8', 5) + LN("M 162 294 v 22 M 176 298 v 24 M 190 300 v 24 M 204 300 v 24 M 218 300 v 24 M 232 298 v 22", '#3a90c8', 2.5)),
    item('Gałązka jarzębiny', 'gałązkę jarzębiny', 'f', (66, 326, 88, 96),
         LN("M 128 414 Q 116 380 104 346", '#8a5a3a', 5) + P("M 112 370 Q 92 360 84 372 Q 98 380 112 370 Z", '#3fae5e', 3) + P("M 108 352 Q 90 336 80 344 Q 92 356 108 352 Z", '#3fae5e', 3) +
         ''.join(C(x, y, 6.5, '#ff5a3a', 2.5) for x, y in [(110, 338), (122, 342), (116, 330), (128, 332), (104, 328)])),
    item('Termos', 'termos', 'm', (260, 324, 52, 96),
         P("M 268 348 H 304 V 410 Q 286 418 268 410 Z", '#e0343f', 4.5) + P("M 266 334 H 306 V 348 H 266 Z", '#c8d0dc', 4) + LN("M 270 372 H 302", '#ffffff', 4) + P(star(286, 392, 7), '#ffffff', 1.5)),
    item('Ślady w śniegu', 'ślady w śniegu', 'p', (276, 444, 128, 40),
         E(340, 466, 60, 14, '#ffffff', 4) + ''.join(C(x, y, 4.5, '#b8cce0') + C(x - 5, y - 6, 2, '#b8cce0') + C(x, y - 8, 2, '#b8cce0') + C(x + 5, y - 6, 2, '#b8cce0') for x, y in [(304, 470), (328, 462), (352, 472), (376, 464)])),
    item('Kaptur liska', 'kaptur liska', 'm', (56, 0, 288, 320),
         P("M 96 150 C 84 100, 92 40, 118 10 C 146 40, 170 80, 182 116 Z", '#ffffff') + F("M 110 132 C 104 98, 108 58, 120 36 C 136 58, 150 84, 160 112 Z", '#ffc6d2') + P("M 118 10 C 124 18, 128 26, 132 34 L 110 40 C 112 30, 114 20, 118 10 Z", '#3a3a46', 3) +
         P("M 304 150 C 316 100, 308 40, 282 10 C 254 40, 230 80, 218 116 Z", '#ffffff') + F("M 290 132 C 296 98, 292 58, 280 36 C 264 58, 250 84, 240 112 Z", '#ffc6d2') + P("M 282 10 C 276 18, 272 26, 268 34 L 290 40 C 288 30, 286 20, 282 10 Z", '#3a3a46', 3) +
         hood('hd82', '#ffffff', O, '#ffffff', top=56) + ''.join(C(116 + k * 16.8, 286 + abs(k - 5) * -2 + 6, 10, '#ffffff', 3) for k in range(11)) + ''.join(C(116 + k * 16.8, 286 + abs(k - 5) * -2 + 6, 7.5, '#ffffff') for k in range(11))),
]
CATS[82] = hero(82, 'Lisek Polarny', p82, out82, it82, 'Rudy Lisek', s82)

# ===================== 83 SYLWESTROWA GWIAZDKA (liliowa, duże uszy) =====================
def out83(p):
    i = p['id']; s = lin('dr' + i, p['on1'], p['on2']) + P(DRESS, 'url(#dr%s)' % i)
    for x, y in [(140, 420), (168, 396), (196, 428), (224, 402), (252, 426), (176, 360), (230, 356), (204, 380), (150, 440), (262, 444)]: s += C(x, y, 3.5, p['seq'])
    for x, y in [(186, 414), (240, 380)]: s += P(star(x, y, 8), p['seq'], 2)
    s += P(BODICE, p['bod']) + LN("M 160 316 Q 200 326 240 316", p['seq'], 4)
    return s, ''
p83 = dict(fur='#c8b4dc', fur2='#eee2f8', marks=[], ears='big', inear='#ffb8d8', wisp='#ffffff', head='wedge', eyes='sparkle', eyec='#c46ae8', lashes=True, mouth='open', muzc='#f6eefc', cheek='#ff8ac0',
           legc='#c8b4dc', shoe='boot', shoec='#f2b632', sleeve='#c8b4dc', pawc='#eee2f8', on1='#8a4ae8', on2='#4a1a9a', seq='#ffe48a', bod='#f2b632',
           tailc='#c8b4dc', tailw=11, taild="M 30 126 C 30 96, 8 78, 16 48 C 22 26, 50 16, 52 36 C 54 50, 38 54, 36 44")
s83 = dict(p83, fur='#2e2a36', fur2='#4a4456', wisp='#8a8a9a', inear='#ff9ab8', eyec='#ffd23f', muzc='#4a4456', legc='#2e2a36', sleeve='#2e2a36', pawc='#4a4456', on1='#ffd860', on2='#d89a10', seq='#ffffff', bod='#2a2a34', shoec='#2a2a34', tailc='#2e2a36', cheek='#ff9aa8', whisk='#8a8a9a')
it83 = [
    item('Okulary-fajerwerki', 'okulary-fajerwerki', 'p', (122, 176, 156, 74),
         C(158, 213, 25, 'none', 6) + C(242, 213, 25, 'none', 6) + C(158, 213, 25, 'none', 3, '#ff5ab8') + C(242, 213, 25, 'none', 3, '#ff5ab8') + LN("M 183 210 Q 200 202 217 210", '#ff5ab8', 4) +
         ''.join(LN("M %d %d l %d %d" % (x, 186, dx, -10), c, 3.5) for x, dx, c in [(142, -6, '#ffd23f'), (158, 0, '#3ad0ff'), (174, 6, '#ffd23f'), (226, -6, '#3ad0ff'), (242, 0, '#ffd23f'), (258, 6, '#3ad0ff')])),
    item('Zimne ognie', 'zimne ognie', 'p', (250, 212, 132, 200),
         LN("M 282 400 L 318 258", O, 7) + LN("M 282 400 L 318 258", '#c8d0dc', 3.5) + ''.join(LN("M 320 252 l %d %d" % (dx, dy), c, 3.5) for dx, dy, c in [(0, -36, '#ffd23f'), (30, -22, '#ff8a3a'), (36, 8, '#ffd23f'), (22, 30, '#ff5ab8'), (-30, -22, '#ff8a3a'), (-34, 10, '#ffd23f'), (-18, 28, '#ff5ab8'), (14, -34, '#ffffff')]) + C(320, 252, 8, '#fff6c0')),
    item('Tuba z konfetti', 'tubę z konfetti', 'f', (34, 266, 134, 140),
         P("M 120 400 L 92 330 L 132 318 Z", '#3ad0ff', 4.5) + LN("M 100 352 L 128 344 M 108 372 L 126 366", '#ffffff', 4) +
         ''.join(P("M %d %d h 9 v 6 h -9 Z" % (x, y), c, 1.5, extra='transform="rotate(%d %d %d)"' % (r, x, y)) for x, y, c, r in [(92, 300, '#ff5ab8', 20), (116, 286, '#ffd23f', -30), (70, 296, '#3fae5e', 40), (54, 318, '#ff8a3a', -10), (132, 296, '#c46ae8', 15), (84, 276, '#3ad0ff', 60), (104, 304, '#ffd23f', -45)])),
    item('Serpentyny', 'serpentyny', 'p', (24, 196, 352, 268),
         LN("M 40 220 Q 70 250 50 290 Q 30 330 62 370 Q 90 410 70 450", '#ff5ab8', 8) + LN("M 360 210 Q 330 250 352 290 Q 372 330 340 370 Q 312 410 334 450", '#3ad0ff', 8) +
         LN("M 80 210 Q 104 236 92 266 Q 80 296 104 320", '#ffd23f', 7) + LN("M 320 206 Q 296 232 308 262 Q 320 292 296 316", '#3fae5e', 7), back=True),
    item('Zegar o północy', 'zegar o północy', 'm', (288, 378, 112, 106),
         C(344, 436, 40, '#ffffff', 5) + C(344, 436, 32, 'none', 3, '#c46ae8') + LN("M 344 436 V 410 M 344 436 V 414", O, 5) + C(344, 436, 4, O) +
         ''.join(C(344 + 26 * __import__('math').sin(k * 3.14159 / 6), 436 - 26 * __import__('math').cos(k * 3.14159 / 6), 2.4, O) for k in range(12)) +
         C(312, 400, 11, '#ffd23f', 4) + C(376, 400, 11, '#ffd23f', 4) + LN("M 318 476 l -8 8 M 370 476 l 8 8", O, 5)),
    item('Czapeczka imprezowa', 'czapeczkę imprezową', 'f', (184, -4, 120, 140),
         P("M 210 128 L 250 18 L 292 118 Q 252 136 210 128 Z", '#ff5ab8', 5) + LN("M 224 92 L 276 82 M 236 60 L 264 54", '#ffd23f', 6) + C(232, 110, 4, '#3ad0ff') + C(268, 104, 4, '#3ad0ff') + C(250, 74, 4, '#ffffff') +
         C(250, 16, 13, '#ffd23f', 4) + LN("M 212 130 Q 252 140 290 120", '#3ad0ff', 6)),
]
CATS[83] = hero(83, 'Sylwestrowa Gwiazdka', p83, out83, it83, 'Złota Północ', s83)

# ===================== 84 ŚWIĘTY MIKOŁAJ (maine coon rudy) =====================
def out84(p):
    i = p['id']; s = lin('mk' + i, p['on1'], p['on2']) + P(TORSO_P, 'url(#mk%s)' % i)
    s += ''.join(C(200 + ((k % 2) * 6 - 3), 300 + k * 14, 9, p['trim'], 3) for k in range(10))
    s += P("M 134 384 H 266 V 404 H 134 Z", '#2a2a32', 4.5) + P("M 186 380 H 214 V 408 H 186 Z", 'none', 4.5, p['buckle']) + P("M 186 380 H 214 V 408 H 186 Z", 'none', 2, O)
    s += ''.join(C(140 + k * 12, 442 + (k % 2) * 3, 9, p['trim'], 3) for k in range(11))
    return s, ''
p84 = dict(fur='#d07a3c', fur2='#f0aa68', marks=['tabby'], mark='#9a4c1e', ears='tall', tufts=True, tuftc='#d07a3c', inear='#ffb3a0', head='long', eyes='smile', mouth='open',
           legc='#c8202c', shoe='fluffy', shoec='#1e1e26', cuffc='#ffffff', sleeve='#e0343f', sleeveshape=SLEEVE_P, pawc='#f0aa68', cuff='#ffffff', ruff='#ffffff',
           on1='#ff4a52', on2='#c01e2a', trim='#ffffff', buckle='#ffd23f', tailc='#d07a3c', tailstripe='#9a4c1e', tailw=22)
s84 = dict(p84, fur='#f6f6f8', fur2='#ffffff', mark='#c8ccd8', tuftc='#f6f6f8', inear='#ffc6d2', legc='#2a4ab8', sleeve='#3a6ae0', pawc='#ffffff', on1='#4a7af0', on2='#2448b8', buckle='#c8d0e0', tailc='#f6f6f8', tailstripe='#c8ccd8')
it84 = [
    item('Broda Mikołaja', 'brodę Mikołaja', 'f', (126, 248, 148, 112),
         P("M 140 262 Q 200 284 260 262 Q 268 300 246 326 Q 230 352 200 354 Q 170 352 154 326 Q 132 300 140 262 Z", '#ffffff', 5) +
         LN("M 170 296 Q 176 318 172 336 M 200 300 Q 204 326 200 346 M 230 296 Q 224 318 228 336", '#dfe6f0', 3)),
    item('Worek z prezentami', 'worek z prezentami', 'm', (2, 176, 190, 250),
         P("M 30 300 C 10 360, 30 420, 90 420 C 150 420, 168 360, 148 300 Q 90 316 30 300 Z", '#a8784a', 5) + P("M 40 300 L 64 230 L 98 236 L 110 290 Z", '#e0343f', 4.5) + P("M 64 230 L 98 236 M 80 233 L 86 292", '#ffd23f', 3) +
         P("M 96 300 L 112 248 L 146 258 L 138 300 Z", '#3fae5e', 4.5) + LN("M 104 276 L 142 280", '#ffffff', 3.5) + P("M 30 300 Q 90 316 148 300 L 152 312 Q 90 330 28 312 Z", '#8a5a3a', 4) +
         LN("M 120 304 Q 150 290 180 240", '#8a5a3a', 8), back=True),
    item('Lista grzecznych dzieci', 'listę grzecznych dzieci', 'f', (250, 326, 92, 158),
         P("M 266 346 H 322 V 466 H 266 Z", '#fff6dc', 4.5) + P("M 260 340 Q 266 330 272 340 H 328 Q 334 350 328 352 H 260 Z", '#f2d898', 4) + P("M 262 460 H 326 Q 334 470 326 478 H 262 Q 254 470 262 460 Z", '#f2d898', 4) +
         ''.join(LN("M 276 %d h 28" % y, '#c0b090', 3) + LN("M 308 %d l 4 4 l 8 -9" % (y + 1), '#3fae5e', 3) for y in (368, 388, 408, 428, 448))),
    item('Okularki Mikołaja', 'okularki Mikołaja', 'p', (126, 214, 148, 40),
         C(166, 234, 14, 'none', 4.5, '#c89000') + C(234, 234, 14, 'none', 4.5, '#c89000') + LN("M 180 232 Q 200 226 220 232", '#c89000', 3.5) + E(162, 230, 5, 3, '#ffffff', extra='opacity=".7"') + E(230, 230, 5, 3, '#ffffff', extra='opacity=".7"')),
    item('Mleko i ciasteczka', 'mleko i ciasteczka', 'p', (286, 400, 116, 84),
         E(352, 470, 44, 10, '#ffffff', 4.5) + C(338, 462, 12, '#d8a060', 3) + C(362, 464, 12, '#c07636', 3) + C(334, 458, 2.4, '#5a3a22') + C(342, 466, 2.4, '#5a3a22') + C(362, 462, 2.4, '#ffffff') +
         P("M 296 416 H 324 L 320 476 H 300 Z", '#ffffff', 4, extra='fill-opacity=".95"') + P("M 298 432 H 322 L 320 474 H 300 Z", '#f4f8ff')),
    item('Czapka Mikołaja', 'czapkę Mikołaja', 'f', (92, -8, 250, 166),
         P("M 112 136 C 116 70, 160 24, 214 20 C 260 18, 300 40, 312 80 C 316 100, 312 110, 306 116 C 300 92, 288 76, 270 74 C 286 98, 292 120, 290 136 Z", '#e0343f', 5) +
         LN("M 150 60 Q 200 40 250 50", '#ff7a82', 6, 'opacity=".7"') + C(308, 120, 22, '#ffffff', 4.5) + P("M 100 126 Q 200 108 300 126 L 300 152 Q 200 136 100 152 Z", '#ffffff', 5) + LN("M 120 140 h 4 M 160 134 h 4 M 200 132 h 4 M 240 134 h 4 M 280 140 h 4", '#dfe6f0', 3)),
]
CATS[84] = hero(84, 'Święty Mikołaj', p84, out84, it84, 'Zimowy Mikołaj', s84)

if __name__ == '__main__':
    json.dump({str(k): v for k, v in CATS.items()}, open('/home/claude/gen/cats73.json', 'w'), ensure_ascii=False)
    print('ok', len(CATS))
