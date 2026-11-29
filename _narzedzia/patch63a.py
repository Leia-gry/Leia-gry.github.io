import re
W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    assert n==cnt,(n,old[:90])
    s=s.replace(old,new)
xdecor=open('/home/claude/build/xdecor.js').read()
xroom=open('/home/claude/build/xroom.js').read()
# 1+2: wstawki po definicji okrągłej półki
i=s.index("  DECOR_SHELF.push({ n: 'Okrągła półka'"); j=s.index('\n',i)+1
s=s[:j]+xdecor+xroom+"  DECOR_BG.push({ n: 'Świąteczny pokój', t: 0, start: 1, draw: function (d) { xmasRoomDraw(d); } }); var XROOM = DECOR_BG.length - 1;\n"+s[j:]
# 3: pomocnicze rysowanie w bgDraw
rep("    d.floor = function (c1, c2) {",
"""    d.E = function (c, a, x, y, rx, ry) { g.fillStyle(c, a).fillEllipse(X + x * sx, Y + y * sy, 2 * rx * sx, 2 * ry * sy); };
    d.RR = function (c, a, x, y, w, h, r) { g.fillStyle(c, a).fillRoundedRect(X + x * sx, Y + y * sy, w * sx, h * sy, Math.max(1, r * Math.min(sx, sy))); };
    d.P = function (c, a, pts) { var q = []; for (var k = 0; k < pts.length; k += 2) q.push({ x: X + pts[k] * sx, y: Y + pts[k + 1] * sy }); g.fillStyle(c, a).fillPoints(q, true); };
    d.floor = function (c1, c2) {""")
# 4: efektywne tło
rep("    H.bgG.clear(); bgDraw(H.bgG, decorSel.bg, 0, 0, GW, GH);","    drawMainBg();")
rep("if (tab === 'bg') { decorSel.bg = id; H.bgG.clear(); bgDraw(H.bgG, id, 0, 0, GW, GH); later(); saveGame(); return; }",
    "if (tab === 'bg') { decorSel.bg = id; drawMainBg(); later(); saveGame(); return; }")
rep("H.cat = 'bg'; H.bgG = s.add.graphics().setDepth(-5); bgDraw(H.bgG, decorSel.bg, 0, 0, GW, GH); H.cat = 'ui';",
    "H.cat = 'bg'; H.bgG = s.add.graphics().setDepth(-5); drawMainBg(); H.cat = 'ui';")
rep("  function applyDecor(s) {",
"""  function bgEff() { return (XMAS && decorSel.bg === 0) ? XROOM : decorSel.bg; }   // Etap 63: w święta domyślny „Pokój” = Świąteczny pokój
  function xRoomOn() { return XMAS && bgEff() === XROOM; }
  function drawMainBg() { H.bgG.clear(); bgDraw(H.bgG, bgEff(), 0, 0, GW, GH); if (H.xRoomUpd) H.xRoomUpd(); }
  function applyDecor(s) {""")
# 5: openShelf z domkiem i ozdobą wiszącą
rep("""    var st = shelfStyle[i], post = s.add.graphics().setDepth(1);
    var sh = s.add.image(SX[i], SY[i], 'shelf' + st.shelf).setOrigin(0.5, 0.1).setDepth(2); sh.base = 196 / sh.width; sh.setScale(sh.base);
    var seat = null; if (DEC.seat[st.seat].svg) { seat = s.add.image(SX[i], SY[i] + 3, 'seat' + st.seat).setDepth(3); seat.base = 150 / seat.width; seat.setScale(seat.base); }
    shelfObjs[i] = { post: post, shelf: sh, seat: seat }; openCount = Math.max(openCount, i + 1); redrawPosts();
    if (anim) { sh.setScale(0); s.tweens.add({ targets: sh, scale: sh.base, duration: 550, ease: 'Back.easeOut' }); post.setAlpha(0); s.tweens.add({ targets: post, alpha: 1, duration: 400 }); if (seat) { seat.setScale(0); s.tweens.add({ targets: seat, scale: seat.base, duration: 550, delay: 150, ease: 'Back.easeOut' }); } }""",
"""    var st = effStyle(i), post = s.add.graphics().setDepth(1);
    var sh = s.add.image(SX[i], SY[i], 'shelf' + st.shelf).setOrigin(0.5, 0.1).setDepth(2); sh.base = 196 / sh.width; sh.setScale(sh.base);
    var seat = null; if (DEC.seat[st.seat].svg) { seat = s.add.image(SX[i], SY[i] + 3, 'seat' + st.seat).setDepth(3); seat.base = 150 / seat.width; seat.setScale(seat.base); }
    var pod = null, pk = DEC.shelf[st.shelf].pod; if (pk) { pod = s.add.image(SX[i], SY[i] + 14, pk).setOrigin(0.5, 1).setDepth(1.6); pod.base = 180 / pod.width; pod.setScale(pod.base); }   // Etap 63: domek za kotem
    var hang = null; if (st.hang) { hang = s.add.image(SX[i] + st.hang.side * 76, SY[i] + 44, 'xhang' + st.hang.k).setOrigin(0.5, 0).setDepth(2.5); hang.base = 40 / hang.width; hang.setScale(hang.base); s.tweens.add({ targets: hang, angle: { from: -5, to: 5 }, duration: 1500 + (i % 5) * 160, yoyo: true, repeat: -1, ease: 'Sine.easeInOut' }); }
    shelfObjs[i] = { post: post, shelf: sh, seat: seat, pod: pod, hang: hang }; openCount = Math.max(openCount, i + 1); redrawPosts();
    if (anim) { sh.setScale(0); s.tweens.add({ targets: sh, scale: sh.base, duration: 550, ease: 'Back.easeOut' }); post.setAlpha(0); s.tweens.add({ targets: post, alpha: 1, duration: 400 }); if (seat) { seat.setScale(0); s.tweens.add({ targets: seat, scale: seat.base, duration: 550, delay: 150, ease: 'Back.easeOut' }); }
      [pod, hang].forEach(function (o) { if (o) { o.setAlpha(0); s.tweens.add({ targets: o, alpha: 1, duration: 500, delay: 200 }); } }); }""")
rep("drawPost(o.post, SX[i], top, bottom - top, shelfStyle[i].post);","drawPost(o.post, SX[i], top, bottom - top, effStyle(i).post);")
rep("function rebuildShelf(s, i) { var o = shelfObjs[i]; if (o) ['post', 'shelf', 'seat'].forEach(function (k) { if (o[k] && o[k].scene) o[k].destroy(); });",
    "function rebuildShelf(s, i) { var o = shelfObjs[i]; if (o) ['post', 'shelf', 'seat', 'pod', 'hang'].forEach(function (k) { if (o[k] && o[k].scene) { s.tweens.killTweensOf(o[k]); o[k].destroy(); } });")
rep("if (!o) return; var parts = ['post', 'shelf', 'seat'].map(","if (!o) return; var parts = ['post', 'shelf', 'seat', 'pod', 'hang'].map(")
# 6: nowe rodzaje pni
rep("""    } else if (kind === 'cloud') {""",
"""    } else if (kind === 'candy') {   // Etap 63: laska cukrowa
      g.fillStyle(0xfff6ee, 1).fillRect(x - 17, top, 34, h); g.fillStyle(0xe0343f, 1);
      for (y = top - 20; y < top + h; y += 30) { var y0 = Math.max(top, y), y1 = Math.min(top + h, y + 34); if (y1 - y0 > 2) g.fillPoints([{ x: x - 17, y: Math.min(y1, y + 14) }, { x: x + 17, y: Math.max(y0, y) }, { x: x + 17, y: Math.min(y1, y + 12) }, { x: x - 17, y: Math.min(y1, y + 26) }], true); }
      g.fillStyle(0xffffff, 0.45).fillRect(x - 13, top, 6, h); g.fillStyle(0x000000, 0.1).fillRect(x + 10, top, 7, h);
    } else if (kind === 'birch') {   // brzoza
      g.fillStyle(0xf4f1ea, 1).fillRect(x - 20, top, 40, h); g.fillStyle(0x3a3434, 0.85);
      for (y = top + 10, i = 0; y < top + h - 6; y += 22, i++) { var bx = x - 20 + ((i * 17) % 26); g.fillRoundedRect(bx, y, 10 + (i % 3) * 4, 4, 2); if (i % 2) g.fillRoundedRect(x + 8 - (i % 3) * 3, y + 10, 9, 3, 1.5); }
      g.fillStyle(0xffffff, 0.5).fillRect(x - 16, top, 5, h); g.fillStyle(0x000000, 0.08).fillRect(x + 12, top, 8, h);
    } else if (kind === 'fir') {   // drewniany pień owinięty girlandą z lampkami
      g.fillStyle(0xc9925a, 1).fillRect(x - 18, top, 36, h); g.fillStyle(0x000000, 0.12).fillRect(x + 10, top, 8, h);
      var bc = [0xff4a5a, 0xffd23f, 0x3fa7ff, 0xff8fd0];
      for (y = top + 4, i = 0; y < top + h - 2; y += 7, i++) { var ox = Math.sin((y - top) / 16) * 15; g.fillStyle(i % 2 ? 0x2f8f4e : 0x3fae5e, 1).fillCircle(x + ox, y, 8); if (i % 6 === 3) g.fillStyle(bc[(i / 6 | 0) % 4], 1).fillCircle(x + ox * 1.15, y + 2, 4); }
    } else if (kind === 'ginger') {   // piernik z lukrem
      g.fillStyle(0xc07636, 1).fillRect(x - 20, top, 40, h); g.fillStyle(0x000000, 0.12).fillRect(x + 12, top, 8, h); g.fillStyle(0xffffff, 0.2).fillRect(x - 16, top, 6, h);
      g.lineStyle(4, 0xffffff, 1); for (y = top + 20; y < top + h - 8; y += 40) { g.beginPath(); g.moveTo(x - 20, y); for (var q = 1; q <= 8; q++) g.lineTo(x - 20 + q * 5, y + (q % 2 ? 5 : 0)); g.strokePath(); }
    } else if (kind === 'cloud') {""")
# 7: rejestracja tekstur domków i ozdób
rep("  DEC.seat.forEach(function (d, i) { if (d.svg) reg('seat' + i, 160, 40, d.svg); });",
    "  DEC.seat.forEach(function (d, i) { if (d.svg) reg('seat' + i, 160, 40, d.svg); });\n  Object.keys(XPODS).forEach(function (k) { reg(k, 180, 180, XPODS[k]); }); XHANG.forEach(function (svg, i) { reg('xhang' + i, 40, 80, svg); });   // Etap 63")
# 8: miniatura półki z domkiem
rep("    var sh = add(s.add.image(cx, cy - 20 * sc, 'shelf' + st.shelf).setOrigin(0.5, 0.1)); sh.setScale(196 * F / sh.width);",
    "    if (DEC.shelf[st.shelf].pod) { var pd = add(s.add.image(cx, cy - 20 * sc + 14 * F, DEC.shelf[st.shelf].pod).setOrigin(0.5, 1)); pd.setScale(180 * F / pd.width); }\n    var sh = add(s.add.image(cx, cy - 20 * sc, 'shelf' + st.shelf).setOrigin(0.5, 0.1)); sh.setScale(196 * F / sh.width);")
open(W,'w').write(s)
print('ok')
