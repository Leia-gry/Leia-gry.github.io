W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("""    var g = s.add.graphics().setDepth(-4), FL = SCR_FLOOR - 40;
    // girlanda lampek u góry
    g.lineStyle(4, 0x2f6b3a, 1); g.beginPath(); for (var x = 0; x <= GW; x += 10) g.lineTo(x, 300 + Math.sin(x / 60) * 18); g.strokePath();
    var bulbs = [], cols = [0xff4a5a, 0xffd23f, 0x3ecf6b, 0x3fa7ff, 0xff8fd0];
    for (var k = 0; k < 16; k++) { var bx = 22 + k * 45, b = s.add.ellipse(bx, 312 + Math.sin(bx / 60) * 18, 16, 22, cols[k % 5]).setDepth(-3); bulbs.push(b); }
    s.time.addEvent({ delay: 650, loop: true, callback: function () { var ph = Math.floor(Date.now() / 650); bulbs.forEach(function (b, i) { b.setAlpha((i + ph) % 3 === 0 ? 0.35 : 1); }); } });
    // zaspy śniegu na podłodze
    g.fillStyle(0xffffff, 0.95); g.fillEllipse(70, FL + 6, 220, 60); g.fillEllipse(660, FL + 6, 220, 60); g.fillStyle(0xe8f4ff, 1); g.fillEllipse(50, FL + 12, 120, 26);""",
"""    var g = s.add.graphics().setDepth(-4), FL = SCR_FLOOR - 40;
    // girlanda lampek u góry (Etap 63: w Świątecznym pokoju – na girlandzie z jedliny pod sufitem)
    var bulbs = [], cols = [0xff4a5a, 0xffd23f, 0x3ecf6b, 0x3fa7ff, 0xff8fd0];
    for (var k = 0; k < 16; k++) { var b = s.add.ellipse(0, 0, 16, 22, cols[k % 5]).setDepth(-3); bulbs.push(b); }
    s.time.addEvent({ delay: 650, loop: true, callback: function () { var ph = Math.floor(Date.now() / 650); bulbs.forEach(function (b, i) { b.setAlpha((i + ph) % 3 === 0 ? 0.35 : 1); }); } });
    // śnieg za oknem (tylko w Świątecznym pokoju) – maska = szyba
    var wm = s.make.graphics({ add: false }); wm.fillStyle(0xffffff).fillRect(XWIN.x, XWIN.y, XWIN.w, XWIN.h);
    var wsnow = s.add.particles(0, XWIN.y - 8, 'xFlake', { x: { min: XWIN.x, max: XWIN.x + XWIN.w }, speedY: { min: 22, max: 48 }, speedX: { min: -8, max: 8 }, lifespan: 15000, scale: { min: 0.18, max: 0.42 }, alpha: { min: 0.6, max: 1 }, frequency: 240, quantity: 1 }).setDepth(-4.5);
    wsnow.setMask(wm.createGeometryMask());""")
rep("""    // bałwanek (lewo)
    var sm = s.add.container(70, FL - 4).setDepth(-3), sg = s.add.graphics(); sm.add(sg);""",
"""    // bałwanek (lewo; w Świątecznym pokoju – za oknem, w ogródku)
    var sm = s.add.container(70, FL - 4).setDepth(-3), sg = s.add.graphics(); sm.add(sg);""")
rep("""    sm.on('pointerup', function () { if (modalObjs.length) return; sfx('pop'); s.tweens.add({ targets: sm, angle: { from: -10, to: 10 }, duration: 120, yoyo: true, repeat: 2, onComplete: function () { sm.setAngle(0); } }); floatText(s, 70, FL - 190, 'Brrr! ❄️', '#3a7ad8', '#ffffff', 34, 1100); });
    H.cat = 'ui';""",
"""    sm.on('pointerup', function () { if (modalObjs.length) return; sfx('pop'); s.tweens.add({ targets: sm, angle: { from: -10, to: 10 }, duration: 120, yoyo: true, repeat: 2, onComplete: function () { sm.setAngle(0); } }); floatText(s, sm.x, sm.y - 120 * sm.scaleY - 50, 'Brrr! ❄️', '#3a7ad8', '#ffffff', 34, 1100); });
    var piles = s.add.graphics().setDepth(-4); piles.fillStyle(0xffffff, 0.95); piles.fillEllipse(70, FL + 6, 220, 60); piles.fillEllipse(660, FL + 6, 220, 60); piles.fillStyle(0xe8f4ff, 1); piles.fillEllipse(50, FL + 12, 120, 26);
    var wire = s.add.graphics().setDepth(-4);
    H.xRoomUpd = function () {   // Etap 63: układ zależny od tła (Świąteczny pokój / inne tło)
      var room = xRoomOn(); wire.clear(); piles.setVisible(!room); wsnow.setVisible(room); if (room) wsnow.start(); else wsnow.stop();
      if (!room) { wire.lineStyle(4, 0x2f6b3a, 1); wire.beginPath(); for (var x = 0; x <= GW; x += 10) wire.lineTo(x, 300 + Math.sin(x / 60) * 18); wire.strokePath(); }
      bulbs.forEach(function (b, k) { var bx = room ? 22 + k * 45.5 : 22 + k * 45; b.setPosition(bx, room ? xGarY(bx) + 16 : 312 + Math.sin(bx / 60) * 18); });
      if (room) sm.setPosition(XWIN.x + 92, XWIN.y + XWIN.h + 4).setScale(0.55); else sm.setPosition(70, FL - 4).setScale(1);
    };
    H.xRoomUpd();
    H.cat = 'ui';""")
rep("frequency: 220, quantity: 1 }).setDepth(14);","frequency: 300, quantity: 1 }).setDepth(14);")
open(W,'w').write(s); print('ok')
