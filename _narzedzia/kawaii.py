# Generator kotów kawaii (styl Etap 60 „head4”) – przestrzeń 400x500, zawinięta w translate(20,-5.2) scale(0.4) => siatka 200x200
import re
O = '#3a2626'
T0 = '<g transform="translate(20,-5.2) scale(0.4)">'

def P(d, fill='none', sw=6, stroke=O, extra=''):
    return '<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round" %s/>' % (d, fill, stroke, sw, extra)
def F(d, fill, extra=''):  # wypełnienie bez obrysu
    return '<path d="%s" fill="%s" %s/>' % (d, fill, extra)
def LN(d, col=O, sw=4, extra=''):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round" %s/>' % (d, col, sw, extra)
def C(cx, cy, r, fill, sw=None, stroke=O, extra=''):
    s = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if sw else ''
    return '<circle cx="%s" cy="%s" r="%s" fill="%s"%s %s/>' % (cx, cy, r, fill, s, extra)
def E(cx, cy, rx, ry, fill, sw=None, stroke=O, extra=''):
    s = ' stroke="%s" stroke-width="%s"' % (stroke, sw) if sw else ''
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"%s %s/>' % (cx, cy, rx, ry, fill, s, extra)
def lin(id_, c1, c2, vert=True):
    return '<defs><linearGradient id="%s" x1="0" y1="0" x2="%s" y2="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (id_, 0 if vert else 1, 1 if vert else 0, c1, c2)
def rad(id_, c1, c2, cx=.35, cy=.3, r=.8):
    return '<defs><radialGradient id="%s" cx="%s" cy="%s" r="%s"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></radialGradient></defs>' % (id_, cx, cy, r, c1, c2)

# ---- lustro ścieżki względem x=200 (bezwzględne i względne polecenia) ----
def mir(d, cx=200):
    toks = re.findall(r'[A-Za-z]|-?\d*\.?\d+(?:e-?\d+)?', d)
    out = []; cmd = None; i = 0; nums = []
    def flush(cmd, nums):
        if cmd is None: return
        o = []
        U = cmd.upper(); rel = cmd.islower()
        if U in 'MLCQST':
            for k in range(0, len(nums), 2):
                x, y = nums[k], nums[k + 1]
                o += [(-x if rel else 2 * cx - x), y]
        elif U == 'H':
            o = [(-x if rel else 2 * cx - x) for x in nums]
        elif U == 'V':
            o = nums
        elif U == 'A':
            for k in range(0, len(nums), 7):
                rx, ry, rot, la, sw, x, y = nums[k:k + 7]
                o += [rx, ry, -rot, la, 1 - sw, (-x if rel else 2 * cx - x), y]
        out.append(cmd + ' ' + ' '.join(fmt(v) for v in o))
    for t in toks:
        if re.match(r'[A-Za-z]', t):
            if cmd is not None: flush(cmd, nums)
            cmd = t; nums = []
            if t in 'Zz': out.append('Z'); cmd = None
        else:
            nums.append(float(t))
    if cmd is not None: flush(cmd, nums)
    return ' '.join(out)
def fmt(v):
    v = round(v, 2)
    return str(int(v)) if v == int(v) else str(v)
def both(fn, d, *a, **k):  # rysuje kształt i jego lustro
    return fn(d, *a, **k) + fn(mir(d), *a, **k)

# ---- kształty bazowe ----
HEAD = {
    'short': "M 92 202 C 92 140, 140 104, 200 104 C 260 104, 308 140, 308 198 C 318 206, 324 214, 314 222 C 322 232, 318 244, 306 248 C 294 278, 254 294, 200 294 C 146 294, 106 278, 94 248 C 82 244, 78 232, 86 222 C 76 214, 82 206, 92 202 Z",
    'long': "M 90 204 C 90 140, 140 102, 200 102 C 260 102, 310 140, 310 200 C 326 204, 334 214, 318 222 C 334 230, 330 246, 312 250 C 322 262, 306 272, 296 268 C 280 290, 248 298, 200 298 C 152 298, 120 290, 104 268 C 94 272, 78 262, 88 250 C 70 246, 66 230, 82 222 C 66 214, 74 204, 90 204 Z",
    'round': "M 84 208 C 82 146, 134 108, 200 108 C 266 108, 318 146, 316 208 C 316 264, 268 298, 200 298 C 132 298, 84 264, 84 208 Z",
    'wedge': "M 98 196 C 100 140, 144 104, 200 104 C 256 104, 300 140, 302 196 C 304 232, 280 262, 246 282 C 230 292, 216 298, 200 298 C 184 298, 170 292, 154 282 C 120 262, 96 232, 98 196 Z",
}
MUZZLE = "M 146 226 C 152 198, 248 198, 254 226 C 268 262, 238 296, 200 298 C 162 296, 132 262, 146 226 Z"
EARS = {  # lewe ucho: (zewnętrzne, wewnętrzne, kępki/kreski)
    'tall': ("M 106 172 C 98 124, 100 78, 118 52 C 144 64, 172 92, 190 118 Z", "M 120 152 C 116 118, 120 88, 128 74 C 146 86, 160 102, 172 118 Z", "M 128 124 L 138 108 M 140 128 L 152 114"),
    'big': ("M 96 194 C 66 152, 60 92, 80 54 C 118 64, 162 96, 186 122 Z", "M 108 178 C 86 146, 84 100, 96 76 C 126 88, 152 108, 168 126 Z", "M 112 140 L 124 124 M 126 148 L 140 132"),
    'round': ("M 102 168 C 94 140, 98 112, 116 98 Q 126 92 136 100 C 148 110, 160 120, 170 130 Z", "M 114 154 C 108 136, 112 118, 122 110 C 134 116, 146 124, 156 132 Z", ""),
    'point': ("M 110 166 C 104 120, 112 70, 128 38 C 150 62, 172 94, 188 120 Z", "M 122 148 C 118 112, 124 78, 132 60 C 148 80, 162 100, 172 120 Z", "M 132 118 L 140 102 M 142 124 L 152 108"),
    'fold': ("M 112 140 C 108 112, 126 96, 150 98 C 168 100, 176 112, 170 124 C 156 130, 130 136, 112 140 Z", None, None),
}
TUFT = "M 116 58 Q 112 30 124 14 Q 126 36 128 54 Z"
TUFT_B = "M 82 60 Q 74 30 88 12 Q 92 36 94 56 Z"

def ears(p, front=False):
    k = p['ears']; o, i, w = EARS[k]
    if k == 'fold':
        return both(P, o, p['fur']) if front else ''
    if front: return ''
    s = P(o, p.get('earc', p['fur'])) + P(mir(o), p.get('earcR', p.get('earc', p['fur'])))
    s += both(F, i, p.get('inear', '#ffb3c6'))
    if w: s += both(LN, w, p.get('wisp', '#ffffff'), 3)
    if p.get('tufts'):
        s += both(P, TUFT_B if k == 'big' else TUFT, p.get('tuftc', p['fur']), 3)
    return s

def head(p):
    L = p['id']; hp = HEAD[p.get('head', 'short')]
    s = rad('h4' + L, p.get('fur2', p['fur']), p['fur'])
    s += P(hp, 'url(#h4%s)' % L)
    s += '<defs><clipPath id="c4%s"><path d="%s"/></clipPath></defs><g clip-path="url(#c4%s)">' % (L, hp, L)
    s += marks(p)
    if p.get('muzzle', True): s += F(MUZZLE, p.get('muzc', '#ffffff'))
    s += marks(p, after=True)
    s += '</g>'
    s += P(hp, 'none')
    s += ears(p, front=True)
    # policzki, nos, pyszczek, wąsy
    ck = p.get('cheek', '#ff9aa8')
    s += E(140, 238, 15, 8, ck, extra='opacity="0.55"') + E(260, 238, 15, 8, ck, extra='opacity="0.55"')
    s += P("M 193 228 Q 200 224 207 228 Q 204 234 200 235 Q 196 234 193 228 Z", p.get('nose', '#ff8fa0'), 3.5)
    m = p.get('mouth', 'open')
    if m == 'open':
        s += P("M 189 244 Q 200 268 211 244 Z", '#ff7a8e', 4)
    elif m == 'tongue':
        s += P("M 189 244 Q 200 270 211 244 Z", '#ff7a8e', 4) + F("M 194 254 Q 200 266 206 254 Q 200 250 194 254 Z", '#ffb3c0')
    s += LN("M 200 235 v5 M 184 240 Q 192 248 200 240 Q 208 248 216 240", O, 4.5)
    s += LN("M 96 226 L 54 218 M 96 238 L 56 242 M 304 226 L 346 218 M 304 238 L 344 242", p.get('whisk', O), 3.5)
    return s

def marks(p, after=False):
    s = ''; mk = p.get('marks', []); c = p.get('mark', '#000')
    for m in mk:
        if after != (m in ('blaze', 'soot', 'freckle')): continue
        if m == 'tabby':
            s += LN("M 200 108 Q 202 124 200 142", c, 11, 'opacity=".9"') + LN("M 178 112 Q 180 124 178 136", c, 9, 'opacity=".9"') + LN("M 222 112 Q 220 124 222 136", c, 9, 'opacity=".9"')
            s += both(LN, "M 92 186 Q 108 184 124 190", c, 10, 'opacity=".9"') + both(LN, "M 96 206 Q 110 204 122 208", c, 8, 'opacity=".9"')
        elif m == 'ticked':
            s += LN("M 188 110 Q 190 128 186 146 M 200 106 Q 201 128 200 150 M 212 110 Q 210 128 214 146", c, 5, 'opacity=".65"')
        elif m == 'mask':
            s += rad('ms' + p['id'], c, c, .5, .45, .5).replace('<stop offset="1" stop-color="%s"/>' % c, '<stop offset=".75" stop-color="%s"/><stop offset="1" stop-color="%s" stop-opacity="0"/>' % (c, c))
            s += E(200, 222, 92, 66, 'url(#ms%s)' % p['id'])
        elif m == 'calico':
            s += F("M 80 120 C 110 96, 168 100, 178 150 C 180 176, 150 194, 120 190 C 94 186, 76 160, 80 120 Z", p.get('mark2', '#f0a050'))
            s += F("M 230 100 C 270 96, 320 120, 322 170 C 318 190, 290 196, 262 180 C 240 166, 226 130, 230 100 Z", c)
        elif m == 'tux':
            s += F("M 150 200 C 168 180, 232 180, 250 200 C 272 240, 260 300, 200 304 C 140 300, 128 240, 150 200 Z", '#ffffff')
        elif m == 'blaze':
            s += F("M 200 150 C 192 176, 180 206, 172 240 L 228 240 C 220 206, 208 176, 200 150 Z", p.get('blazec', '#ffffff'))
        elif m == 'spots':
            for (x, y, r) in [(126, 170, 10), (152, 140, 9), (180, 122, 7), (222, 124, 8), (250, 142, 9), (276, 170, 10), (108, 204, 8), (292, 204, 8), (200, 140, 6)]:
                s += C(x, y, r * 0.6, p.get('spotin', '#d89a48')) + C(x, y, r, 'none', 4.5, c, 'stroke-dasharray="%s %s"' % (round(r * 1.5, 1), round(r * 0.7, 1)))
        elif m == 'soot':
            s += E(252, 254, 16, 8, '#5a4a4a', extra='opacity=".45"') + C(240, 248, 3, '#4a3a3a', extra='opacity=".5"')
        elif m == 'freckle':
            s += C(132, 236, 2.6, '#c0785a') + C(140, 242, 2.6, '#c0785a') + C(148, 236, 2.6, '#c0785a') + C(252, 236, 2.6, '#c0785a') + C(260, 242, 2.6, '#c0785a') + C(268, 236, 2.6, '#c0785a')
        elif m == 'cream':  # jaśniejsze czoło
            s += E(200, 150, 70, 40, p.get('fur2', '#fff'), extra='opacity=".6"')
    return s

def eyes(p):
    k = p.get('eyes', 'oval'); col = p.get('eyec', '#4aa8ff'); s = ''
    xs = (158, 242) if p.get('head') != 'round' else (156, 244)
    for i, x in enumerate(xs):
        kk = k
        if k == 'wink': kk = 'oval' if i == 0 else 'happy'
        if kk == 'oval':
            s += E(x, 212, 11, 14, O) + C(x - 3, 207, 4, '#ffffff')
        elif kk == 'iris':
            s += C(x, 212, 16, col, 4) + E(x, 213, 6, 10, O) + C(x - 5, 206, 4.5, '#ffffff')
        elif kk == 'sparkle':
            s += E(x, 212, 17, 19, col, 4) + E(x, 216, 9, 11, O) + C(x - 6, 205, 5.5, '#ffffff') + C(x + 6, 222, 2.6, '#ffffff')
        elif kk == 'happy':
            s += LN('M %d 216 Q %d 200 %d 216' % (x - 15, x, x + 15), O, 6)
        elif kk == 'smile':  # półksiężyce w dół (uśmiechnięte oczy z rzęsą)
            s += LN('M %d 210 Q %d 222 %d 210' % (x - 14, x, x + 14), O, 6)
        elif kk == 'round':
            s += C(x, 212, 12, O) + C(x - 4, 207, 4.5, '#ffffff') + C(x + 4, 217, 2, '#ffffff')
    if p.get('lashes'):
        for i, x in enumerate(xs):
            d = -1 if i == 0 else 1
            s += LN('M %d 202 l %d -7 M %d 206 l %d -5' % (x + d * 14, d * 6, x + d * 17, d * 7), O, 3)
    return T0 + s + '</g>'

def tail(p):
    d = p.get('taild', "M 30 126 C 30 96, 8 78, 16 48 C 22 26, 36 16, 46 10")
    w = p.get('tailw', 13); s = LN(d, O, w + 8) + LN(d, p.get('tailc', p['fur']), w)
    if p.get('tailstripe'): s += LN(d, p['tailstripe'], w, 'stroke-dasharray="7 13" stroke-dashoffset="4"').replace('stroke-linecap="round"', 'stroke-linecap="butt"')
    if p.get('tailtip'): s += C(46, 10, w / 2, p['tailtip'])
    return s

# ---- tułów, nogi, ręce ----
TORSO = "M 150 278 C 138 330, 134 400, 140 436 L 260 436 C 266 400, 262 330, 250 278 Q 200 292 150 278 Z"
TORSO_P = "M 146 278 C 128 330, 124 400, 132 444 L 268 444 C 276 400, 272 330, 254 278 Q 200 294 146 278 Z"
DRESS = "M 156 296 C 132 356, 112 420, 108 448 Q 200 468 292 448 C 288 420, 268 356, 244 296 Z"
BODICE = "M 162 280 C 156 296, 156 306, 160 316 L 240 316 C 244 306, 244 296, 238 280 Q 200 294 162 280 Z"
SLEEVE = "M 158 288 C 134 304, 118 344, 112 372 Q 126 384 142 376 C 148 350, 158 326, 174 306 Z"
SLEEVE_P = "M 160 286 C 128 300, 108 344, 102 374 Q 124 394 150 378 C 152 350, 162 326, 178 306 Z"

def legs(p):
    lc = p.get('legc', p['fur']); sh = p.get('shoe', 'boot'); sc = p.get('shoec', '#3a2a1a'); s = ''
    for x0 in (160, 208):
        s += P("M %d 430 L %d 456 L %d 456 L %d 430 Z" % (x0, x0, x0 + 32, x0 + 32), lc)
        cx = x0 + 16
        if sh == 'boot':
            s += P("M %d 440 L %d 460 Q %d 480 %d 478 Q %d 480 %d 460 L %d 440 Z" % (x0 - 2, x0 - 8, x0 - 8, cx, cx + 30, cx + 26, x0 + 34), sc)
        elif sh == 'paw':
            s += E(cx, 464, 26, 14, sc, 6) + LN('M %d 458 v8 M %d 458 v8' % (cx - 8, cx + 8), O, 4)
        elif sh == 'fluffy':
            s += P("M %d 446 L %d 462 Q %d 480 %d 478 Q %d 480 %d 462 L %d 446 Z" % (x0 - 4, x0 - 8, x0 - 8, cx, cx + 30, cx + 26, x0 + 36), sc)
            for k in range(5): s += C(x0 - 4 + k * 10, 444 + (k % 2) * 2, 7, p.get('cuffc', '#ffffff'), 3)
        elif sh == 'flipper':
            s += P("M %d 452 Q %d 486 %d 480 Q %d 486 %d 452 Z" % (cx - 12, cx - 30, cx, cx + 30, cx + 12), sc)
        elif sh == 'skate':
            s += P("M %d 438 L %d 466 Q %d 476 %d 474 L %d 474 L %d 438 Z" % (x0 - 2, x0 - 6, x0 - 4, x0 + 10, x0 + 36, x0 + 34), sc)
    return s

def arms(p, sleeve=SLEEVE):
    sc = p.get('sleeve', p['fur']); s = both(P, sleeve, sc)
    if p.get('cuff'):
        for cx in (124, 276):
            for k in range(4): s += C(cx - 15 + k * 10, 372 + (k % 2) * 2, 8, p['cuff'], 3)
    pc = p.get('pawc', '#ffffff')
    for cx in (124, 276):
        s += C(cx, 388, 19, pc, 6) + LN('M %d 396 v6 M %d 396 v6' % (cx - 6, cx + 6), O, 3.5)
    return s

def ruff(p):
    if not p.get('ruff'): return ''
    c = p['ruff']; pts = [(124, 286, 26), (150, 304, 28), (178, 314, 28), (200, 318, 28), (222, 314, 28), (250, 304, 28), (276, 286, 26)]
    return ''.join(C(x, y, r, c, 5) for x, y, r in pts) + ''.join(C(x, y, r - 3, c) for x, y, r in pts)

def cat(p, outfit):
    """outfit(p) -> (tułów pod rękami, nad rękami) ; zwraca SVG ciała"""
    under, over = outfit(p)
    s = T0 + legs(p) + under + arms(p, p.get('sleeveshape', SLEEVE)) + over + ruff(p) + ears(p) + head(p) + '</g>'
    return s

# ---- przedmioty: rysowane w przestrzeni bohatera, box = (x0,y0,w,h) ----
def item(n, a, g, box, svg, back=False, ang=0):
    x0, y0, w, h = box
    return {'n': n, 'a': a, 'g': g, 'vb': [w, h], 'x': round(20 + (x0 + w / 2) * 0.4, 2), 'y': round(-5.2 + (y0 + h / 2) * 0.4, 2), 'w': round(w * 0.4, 2), 'ang': ang,
            'svg': '<g transform="translate(%s,%s)">%s</g>' % (fmt(-x0), fmt(-y0), svg), **({'back': True} if back else {})}

def hero(L, theme, p, outfit, items, sr_name, p_sr, outfit_sr=None, tp=(124, 166), ta=24, crown=(100, 46, 60)):
    p = dict(p, id=str(L)); q = dict(p_sr, id=str(L) + 's')
    return {'theme': theme, 'cat': cat(p, outfit), 'tail': tail(p), 'eyes': eyes(p), 'ey': 80, 'tp': list(tp), 'ta': ta, 'crown': list(crown),
            'items': items, 'sr': {'name': sr_name, 'cat': cat(q, outfit_sr or outfit), 'tail': tail(q), 'eyes': eyes(q)}}
