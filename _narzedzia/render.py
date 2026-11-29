# Renderuje koty-bohaterów (JSON jak HERO) do strony HTML z SVG – podgląd
import json,sys
def tu(x,y): return (x,y)
def compose(d, sec=False, items=True, only=None):
    body = d['sr']['cat'] if sec else d['cat']; tail = d['sr']['tail'] if sec else d['tail']; eyes = d['sr']['eyes'] if sec else d['eyes']
    tp = d.get('tp') or [150,174]; ta = d.get('ta',18)
    tpx, tpy = tp[0], tp[1]
    def it(i,x):
        vb=x['vb']; return '<g transform="translate(%s,%s) rotate(%s) scale(%s) translate(%s,%s)">%s</g>'%(x['x'],x['y'],x.get('ang',0),x['w']/vb[0],-vb[0]/2,-vb[1]/2,x['svg'])
    its = d['items'] if items else []
    back=''.join(it(i,x) for i,x in enumerate(its) if x.get('back') and (only is None or i in only))
    front=''.join(it(i,x) for i,x in enumerate(its) if not x.get('back') and (only is None or i in only))
    T='<g transform="translate(%s,%s) rotate(%s) scale(%s) translate(-30,%s)">%s</g>'%(tpx,tpy,ta,38/60,-130*0.92,tail)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="%d" height="%d">'+back+T+body+eyes+front+'</svg>')
def page(cats, size=220, cols=5):
    h='<html><body style="margin:0;background:#fdf6ee;font:14px sans-serif"><div style="display:flex;flex-wrap:wrap;width:%dpx">'%(cols*(size+10))
    for lab,d,sec,items in cats:
        s=compose(d,sec,items)
        h+='<div style="width:%dpx;margin:5px;text-align:center">'%size+s%(size,size)+'<br>'+lab+'</div>'
    return h+'</div></body></html>'
