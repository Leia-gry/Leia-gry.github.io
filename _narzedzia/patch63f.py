W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:110]); s=s.replace(old,new)
# wspólny śnieg w minigrach
rep("  function renderMg(s) {",
"""  function xSnowFx(s, d, freq) {   // Etap 63b: padający śnieg w oknach minigier (święta)
    if (!XMAS) return; try { xmasTextures(s); var em = s.add.particles(0, 0, 'xFlake', { x: { min: 0, max: GW }, y: -10, speedY: { min: 40, max: 90 }, speedX: { min: -15, max: 15 }, lifespan: 16000, scale: { min: 0.2, max: 0.5 }, alpha: { min: 0.55, max: 0.95 }, frequency: freq || 260, quantity: 1 }); mAdd(em, d || 1002); } catch (e) { }
  }
  function renderMg(s) {""")
# --- menu minigier
rep("""    var g = add(s.add.graphics(), 1001); g.fillStyle(0xfff7fb, 1).fillRoundedRect(36, 230, 648, 760, 44); g.lineStyle(8, 0xe2c4ff, 1).strokeRoundedRect(36, 230, 648, 760, 44);
    add(txt(s, GW / 2, 295, 'Minigry', 56, '#5a3d5c'));""",
"""    var g = add(s.add.graphics(), 1001); g.fillStyle(XMAS ? 0xfff8ee : 0xfff7fb, 1).fillRoundedRect(36, 230, 648, 760, 44); g.lineStyle(8, XMAS ? 0xe0343f : 0xe2c4ff, 1).strokeRoundedRect(36, 230, 648, 760, 44);
    if (XMAS) { for (var gx = 60; gx <= 660; gx += 12) g.fillStyle((gx / 12 | 0) % 2 ? 0x2f8f4e : 0x3fae5e, 1).fillCircle(gx, 236 + Math.sin(gx / 40) * 5, 11); [[90, '🎄'], [630, '🎁']].forEach(function (q) { add(txt(s, q[0], 295, q[1], 44, '#000000')); }); }
    add(txt(s, GW / 2, 295, XMAS ? 'Świąteczne minigry' : 'Minigry', XMAS ? 46 : 56, XMAS ? '#c8203a' : '#5a3d5c'));""")
rep("      cg.fillStyle(0xf3e9ff, 1).fillRoundedRect(cx - 58, 350, 116, 520, 24); add(txt(s, cx, 400, title, 21, '#6a3dbf'));",
    "      cg.fillStyle(XMAS ? 0xe8f6ec : 0xf3e9ff, 1).fillRoundedRect(cx - 58, 350, 116, 520, 24); add(txt(s, cx, 400, title, 21, XMAS ? '#1f7a3a' : '#6a3dbf'));")
rep("      ['🐭', '🐟', '🧶'].forEach(function (e, i) {","      (XMAS ? ['🎅', '🦌', '🎁'] : ['🐭', '🐟', '🧶']).forEach(function (e, i) {")
rep("add(txt(s, cx + 27, 520, '🥣', 24, '#000000'));","add(txt(s, cx + 27, 520, XMAS ? '🎁' : '🥣', 24, '#000000'));")
rep("    card(616, 'Owoce', fnReady(),","    card(616, XMAS ? 'Słodycze' : 'Owoce', fnReady(),")
rep("      ['🍉', '🍊'].forEach(function (e, i) {","      (XMAS ? ['🍪', '🍭'] : ['🍉', '🍊']).forEach(function (e, i) {")
rep("add(txt(s, cx - 20, 525, '🐾', 22, '#000000')); add(txt(s, cx + 24, 500, '♪', 34, '#b36bff'));","add(txt(s, cx - 20, 525, XMAS ? '🔔' : '🐾', 22, '#000000')); add(txt(s, cx + 24, 500, '♪', 34, '#b36bff'));")
# --- memory
rep("MEM_EMOJI = ['🐭', '🐟', '🧶', '📦', '🐾', '🍖'],","MEM_EMOJI = XMAS ? ['🎅', '🦌', '⛄', '🎁', '🎄', '🍪'] : ['🐭', '🐟', '🧶', '📦', '🐾', '🍖'],")
rep("""    var g = mAdd(s.add.graphics(), 1001); g.fillStyle(0xfff3fb, 1).fillRoundedRect(40, 120, 640, 1000, 44); g.lineStyle(8, 0xffc4dd, 1).strokeRoundedRect(40, 120, 640, 1000, 44);
    mAdd(txt(s, GW / 2, 195, 'Znajdź pary!', 58, '#5a3d5c'), 1002);""",
"""    var g = mAdd(s.add.graphics(), 1001); g.fillStyle(XMAS ? 0xeef7ff : 0xfff3fb, 1).fillRoundedRect(40, 120, 640, 1000, 44); g.lineStyle(8, XMAS ? 0xe0343f : 0xffc4dd, 1).strokeRoundedRect(40, 120, 640, 1000, 44);
    if (XMAS) { for (var gx = 64; gx <= 656; gx += 12) g.fillStyle((gx / 12 | 0) % 2 ? 0x2f8f4e : 0x3fae5e, 1).fillCircle(gx, 126 + Math.sin(gx / 40) * 5, 11); xSnowFx(s, 1002, 420); }
    mAdd(txt(s, GW / 2, 195, XMAS ? 'Świąteczne pary!' : 'Znajdź pary!', 58, XMAS ? '#c8203a' : '#5a3d5c'), 1002);""")
rep("""      back.fillStyle(0xff8fb8, 1).fillRoundedRect(-65, -85, 130, 170, 22); back.lineStyle(6, 0xffffff, 1).strokeRoundedRect(-65, -85, 130, 170, 22); back.fillStyle(0xffffff, 0.35).fillRoundedRect(-52, -72, 104, 30, 14);""",
"""      back.fillStyle(XMAS ? (i % 2 ? 0xe0343f : 0x2f8f4e) : 0xff8fb8, 1).fillRoundedRect(-65, -85, 130, 170, 22); back.lineStyle(6, XMAS ? 0xffd23f : 0xffffff, 1).strokeRoundedRect(-65, -85, 130, 170, 22); back.fillStyle(0xffffff, 0.35).fillRoundedRect(-52, -72, 104, 30, 14);""")
rep("      var qm = txt(s, 0, 4, '🐾', 60, '#ffffff'),","      var qm = txt(s, 0, 4, XMAS ? '❄️' : '🐾', 60, '#ffffff'),")
# --- labirynt
rep("""    var g = mAdd(s.add.graphics(), 1001); g.fillStyle(0xfff3fb, 1).fillRoundedRect(20, 100, 680, 1060, 44); g.lineStyle(8, 0xffc4dd, 1).strokeRoundedRect(20, 100, 680, 1060, 44);
    mAdd(txt(s, GW / 2 - 20, 165, 'Zaprowadź kotka do miski!', 38, '#5a3d5c'), 1002);""",
"""    var g = mAdd(s.add.graphics(), 1001); g.fillStyle(XMAS ? 0xeef7ff : 0xfff3fb, 1).fillRoundedRect(20, 100, 680, 1060, 44); g.lineStyle(8, XMAS ? 0xe0343f : 0xffc4dd, 1).strokeRoundedRect(20, 100, 680, 1060, 44); if (XMAS) xSnowFx(s, 1003, 500);
    mAdd(txt(s, GW / 2 - 20, 165, XMAS ? 'Zaprowadź do prezentu!' : 'Zaprowadź kotka do miski!', 38, XMAS ? '#c8203a' : '#5a3d5c'), 1002);""")
rep("""    var T = MZ_T, bd = mAdd(s.add.graphics(), 1002); bd.fillStyle(0x9bd37f, 1).fillRoundedRect(MZ_X - 12, MZ_Y - 12, MZ_C * T + 24, MZ_R * T + 24, 28);""",
"""    var T = MZ_T, bd = mAdd(s.add.graphics(), 1002); bd.fillStyle(XMAS ? 0xb8d8f0 : 0x9bd37f, 1).fillRoundedRect(MZ_X - 12, MZ_Y - 12, MZ_C * T + 24, MZ_R * T + 24, 28);""")
rep("""      if (floor[y][x]) { bd.fillStyle(0xfff1d6, 1).fillRoundedRect(X + 1, Y + 1, T - 2, T - 2, 10); bd.lineStyle(2, 0xf0d9a8, 1).strokeRoundedRect(X + 1, Y + 1, T - 2, T - 2, 10); }""",
"""      if (floor[y][x]) { bd.fillStyle(XMAS ? 0xffffff : 0xfff1d6, 1).fillRoundedRect(X + 1, Y + 1, T - 2, T - 2, 10); bd.lineStyle(2, XMAS ? 0xd6e8f8 : 0xf0d9a8, 1).strokeRoundedRect(X + 1, Y + 1, T - 2, T - 2, 10); }
      else if (XMAS) {   // Etap 63b: ośnieżone choinki zamiast krzaczków
        var cx0 = X + T / 2; bd.fillStyle(0x1f6a36, 1).fillTriangle(cx0 - 32, Y + T - 10, cx0 + 32, Y + T - 10, cx0, Y + 12); bd.fillStyle(0x2f8f4e, 1).fillTriangle(cx0 - 26, Y + T - 16, cx0 + 26, Y + T - 16, cx0, Y + 8);
        bd.fillStyle(0xffffff, 1).fillTriangle(cx0 - 11, Y + 26, cx0 + 11, Y + 26, cx0, Y + 8); bd.fillCircle(cx0 - 16, Y + T - 18, 6).fillCircle(cx0 + 15, Y + T - 20, 5); bd.fillStyle(0x7a4a2c, 1).fillRect(cx0 - 5, Y + T - 12, 10, 8);
        if ((x + y) % 3 === 0) bd.fillStyle([0xff4a5a, 0xffd23f, 0x3fa7ff][(x * 7 + y) % 3], 1).fillCircle(cx0 + 6, Y + 42, 4);
      }""")
rep("""    var bowl = mAdd(s.add.image(bx0, by0 + 4, 'bowl'), 1004); bowl.setScale(66 / bowl.width);""",
"""    var bowl = mAdd(s.add.image(bx0, by0 + 4, XMAS && s.textures.exists('crate') ? 'crate' : 'bowl'), 1004); bowl.setScale(66 / bowl.width);""")
# --- owoce -> słodycze
rep("FN_FRUITS = ['🍎', '🍌', '🍉', '🍊', '🍓', '🍇', '🍐'], FN_COL = [0xff4d4d, 0xffe14d, 0x7ee05a, 0xffa63d, 0xff6b8b, 0xa66bff, 0xb8e04d];",
    "FN_FRUITS = XMAS ? ['🍪', '🍬', '🍭', '🎁', '🔔', '🧦', '⭐'] : ['🍎', '🍌', '🍉', '🍊', '🍓', '🍇', '🍐'], FN_COL = XMAS ? [0xc97a3a, 0xff5a9a, 0xff8fd0, 0xe0343f, 0xffd23f, 0xe0343f, 0xffe14d] : [0xff4d4d, 0xffe14d, 0x7ee05a, 0xffa63d, 0xff6b8b, 0xa66bff, 0xb8e04d];")
rep("""    mAdd(s.add.rectangle(GW / 2, GH / 2, GW, GH, 0xffe3b8), 1001); mAdd(s.add.rectangle(GW / 2, GH - 160, GW, 320, 0xf7c98b, 0.8), 1001);
    mAdd(txt(s, 330, 140, 'Ciachanie owoców!', 50, '#ffffff', '#c9682a'), 1011); mAdd(txt(s, GW / 2, 215, 'Przeciągnij palcem przez owoce!', 28, '#8a4b2d'), 1011);""",
"""    mAdd(s.add.rectangle(GW / 2, GH / 2, GW, GH, XMAS ? 0x1c2c5e : 0xffe3b8), 1001); mAdd(s.add.rectangle(GW / 2, GH - 160, GW, 320, XMAS ? 0xeaf4ff : 0xf7c98b, XMAS ? 1 : 0.8), 1001);
    if (XMAS) { var sg = mAdd(s.add.graphics(), 1001); for (var sx = -20; sx < GW + 40; sx += 60) sg.fillStyle(0xeaf4ff, 1).fillCircle(sx, GH - 320, 44); [[80, 'n'], [640, 'm']].forEach(function (q) { var tg = sg, x = q[0], y = GH - 300; tg.fillStyle(0x1f6a36, 1).fillTriangle(x - 50, y, x + 50, y, x, y - 130); tg.fillStyle(0xffffff, 1).fillTriangle(x - 16, y - 82, x + 16, y - 82, x, y - 130); }); xSnowFx(s, 1002, 300); }
    mAdd(txt(s, 330, 140, XMAS ? 'Ciachanie słodyczy!' : 'Ciachanie owoców!', 50, '#ffffff', XMAS ? '#c8203a' : '#c9682a'), 1011); mAdd(txt(s, GW / 2, 215, XMAS ? 'Przeciągnij palcem przez słodycze!' : 'Przeciągnij palcem przez owoce!', 28, XMAS ? '#ffffff' : '#8a4b2d'), 1011);""")
# --- taniec: nuty-dzwoneczki
rep("beats.forEach(function (b, k) { var c = s.add.container(DN_X0, DN_RY, [s.add.circle(0, 0, 46, cols[k % 5]).setStrokeStyle(6, 0xffffff), txt(s, 0, 2, '🐾', 44)]).setVisible(false);",
    "beats.forEach(function (b, k) { var c = s.add.container(DN_X0, DN_RY, [s.add.circle(0, 0, 46, cols[k % 5]).setStrokeStyle(6, 0xffffff), txt(s, 0, 2, XMAS ? ['🔔', '🎁', '⭐', '🍬', '🎄'][k % 5] : '🐾', 44)]).setVisible(false);")
# --- bańki (przygoda)
rep("""    mAdd(s.add.rectangle(GW / 2, GH / 2, GW, GH, 0xbfe8ff), 1001); mAdd(s.add.rectangle(GW / 2, GH * 0.8, GW, GH * 0.6, 0xd9f3ff, 0.7), 1001);""",
"""    mAdd(s.add.rectangle(GW / 2, GH / 2, GW, GH, XMAS ? 0x2a3f7a : 0xbfe8ff), 1001); mAdd(s.add.rectangle(GW / 2, GH * 0.8, GW, GH * 0.6, XMAS ? 0x4a64a8 : 0xd9f3ff, 0.7), 1001); if (XMAS) xSnowFx(s, 1002, 300);""")
rep("mAdd(txt(s, GW / 2, 140, 'Kocie Bańki!', 64, '#ffffff', '#2a5a7a'), 1011);","mAdd(txt(s, GW / 2, 140, XMAS ? 'Śnieżne Bańki!' : 'Kocie Bańki!', 64, '#ffffff', XMAS ? '#c8203a' : '#2a5a7a'), 1011);")
open(W,'w').write(s); print('ok')
