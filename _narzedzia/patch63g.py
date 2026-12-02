W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:110]); s=s.replace(old,new)
start=s.index("  function openAdvent(s) {")
end=s.index("  // ================= EXP / poziom / półka =================")
NEW = r'''  // Etap 63c: kalendarz z prawdziwymi niespodziankami – świąteczni goście, tęczowe skrzynki, czapki dla kotków, deszcz prezentów, kule
  var ADV_PLAN = { 1: 'gems', 2: 'g73', 3: 'rainbow', 4: 'hats', 5: 'g78', 6: 'g74', 7: 'ball', 8: 'g76', 9: 'rain', 10: 'g77', 11: 'hats', 12: 'g75',
    13: 'rainbow', 14: 'g79', 15: 'rain', 16: 'g80', 17: 'ball', 18: 'g83', 19: 'hats', 20: 'g81', 21: 'rain', 22: 'g82', 23: 'rainbow', 24: 'g84' };
  var GUEST = { 73: ['🧝', 'Hej! Pomagam Mikołajowi! 🎁'], 74: ['🎅', 'Ho ho ho! Wesołych Świąt!'], 75: ['🦌', 'Lecę z saniami! 🛷'], 76: ['⛄', 'Brrr, ale fajny śnieg! ❄️'],
    77: ['🍪', 'Pachnę piernikiem! 🍪'], 78: ['🐧', 'Ślizgam się po lodzie! 🐧'], 79: ['👼', 'Niech świeci gwiazdka! ⭐'], 80: ['🐻‍❄️', 'Kakao dla wszystkich! ☕'],
    81: ['🤶', 'Upiekłam ciasteczka! 🍪'], 82: ['🥜', 'Chrup, chrup – orzeszki!'], 83: ['🦊', 'Hop do zaspy! ❄️'], 84: ['🎄', 'Udekoruj mnie! ✨'] };
  var ADV_ICON = { gems: '💎', rainbow: '🌈', hats: '🎩', rain: '🎁', ball: '🔮' };
  function advKind(n, st) { var v = st[n]; if (typeof v === 'string') return v; if (v === 2) return 'ball'; if (v) return 'gems'; return ADV_PLAN[n] || 'gems'; }
  function advGuests() { var st = advState(), out = []; Object.keys(st).forEach(function (n) { var k = advKind(+n, st); if (/^g\d+$/.test(k)) out.push(+k.slice(1)); }); return out.sort(); }
  function todayKey() { var d = new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); }
  function hatsOn() { try { return localStorage.getItem('cc_xhats') === todayKey(); } catch (e) { return false; } }
  function guestCat(s, L, scale) {   // gość = postać świąteczna (nie trafia na drapak ani do albumu), zawsze ze wszystkimi dodatkami
    var c = buildCat(s, L, { anim: true, secret: false }); c.acc.forEach(function (a) { a.setVisible(true).setScale(a.base); }); c.outer.setScale(scale || 1); return c;
  }
  function openAdvent(s) {
    if (modalObjs.length) return; overlay(s); var st = advState(), av = adventAvail();
    var g = mAdd(s.add.graphics(), 1001); g.fillStyle(0x1c4a2c, 1).fillRoundedRect(40, 170, 640, 960, 40); g.lineStyle(10, 0xffd23f, 1).strokeRoundedRect(40, 170, 640, 960, 40);
    mAdd(txt(s, GW / 2, 230, '🎄 Kalendarz adwentowy 🎄', 40, '#ffffff', '#c8203a'), 1002);
    var _d = new Date(), _pre = _d.getMonth() === 10; mAdd(txt(s, GW / 2, 280, _pre ? 'Pierwsze okienko: wtorek, 1 grudnia!' : 'Codziennie w grudniu nowa niespodzianka!', 24, '#fff3a8'), 1002);
    var gs = advGuests(); mAdd(txt(s, GW / 2, 1075, gs.length ? 'Goście: ' + gs.map(function (l) { return GUEST[l][0]; }).join(' ') : 'W okienkach czekają świąteczni goście!', 28, '#ffffff'), 1002);
    var cols2 = [0xe8323c, 0x2f9a4a, 0x3fa7ff, 0xffb02e, 0xb36bff];
    for (var n = 1; n <= 24; n++) (function (n) {
      var cx = 110 + ((n - 1) % 6) * 100, cy = 360 + Math.floor((n - 1) / 6) * 140;
      var open = !!st[n], can = av.indexOf(n) >= 0, k = advKind(n, st);
      var b = mAdd(s.add.rectangle(cx, cy, 86, 110, open ? 0x0e2a18 : cols2[n % 5]).setStrokeStyle(5, can ? 0xffffff : 0x0e2a18).setInteractive(), 1003);
      var t = mAdd(txt(s, cx, cy, open ? (/^g/.test(k) ? GUEST[+k.slice(1)][0] : ADV_ICON[k] || '💎') : '' + n, 40, '#ffffff', '#000000'), 1004);
      if (can) s.tweens.add({ targets: [b, t], scale: 1.07, duration: 500, yoyo: true, repeat: -1 });
      b.on('pointerup', function () { if (!can || st[n]) { if (!st[n]) { sfx('nope'); s.tweens.add({ targets: b, angle: { from: -6, to: 6 }, duration: 80, yoyo: true, repeat: 2 }); } return; }
        var kind = ADV_PLAN[n] || 'gems'; st[n] = kind; s.tweens.killTweensOf([b, t]); b.setScale(1); t.setScale(1); b.setFillStyle(0x0e2a18); sfx('fan1'); bells(); confetti(s);
        try { localStorage.setItem(ADV_KEY, JSON.stringify(st)); } catch (e) { }
        if (kind === 'hats') { try { localStorage.setItem('cc_xhats', todayKey()); } catch (e) { } }
        var bonus = kind === 'gems' ? Phaser.Math.Between(25, 60) : (n === 24 ? 150 : (n === 6 ? 100 : 30)); gems += bonus; updateHUD(); saveGame(); if (H.advUpd) H.advUpd();
        t.setText(/^g/.test(kind) ? GUEST[+kind.slice(1)][0] : ADV_ICON[kind]); s.tweens.add({ targets: t, scale: { from: 2.2, to: 1 }, duration: 500, ease: 'Back.easeOut' });
        s.time.delayedCall(kind === 'gems' ? 0 : 700, function () {
          if (kind === 'gems') { flyGems(s, cx, cy, bonus, bonus); var msg = mAdd(txt(s, GW / 2, 1010, '+' + bonus + ' 💎', 40, '#ffffff', '#c8203a'), 1005); msg.setScale(0); s.tweens.add({ targets: msg, scale: 1, duration: 400, ease: 'Back.easeOut' }); return; }
          closeModal(); advSurprise(s, kind, bonus, n);
        });
      });
    })(n);
    var cl = mAdd(s.add.circle(640, 200, 34, 0xff8fa3).setStrokeStyle(6, 0xffffff).setInteractive(), 1005); mAdd(txt(s, 640, 200, '✕', 36, '#ffffff'), 1006); cl.on('pointerup', function () { closeModal(); });
  }
  function advSurprise(s, kind, bonus, n) {
    flyGems(s, GW / 2, 300, bonus, bonus);
    if (/^g\d+$/.test(kind)) return guestReveal(s, +kind.slice(1), n === 24);
    if (kind === 'rainbow') { var free = -1; for (var i = 0; i < openCount; i++) if (!cells[i]) { free = i; break; } if (free >= 0) return openRainbow(s, free); floatText(s, GW / 2, 520, 'Zrób miejsce na półce – dostajesz kulę!', '#ffffff', '#c8203a', 32, 2200); return revealBall(s, 1, null); }
    if (kind === 'ball') return revealBall(s, 1, null);
    if (kind === 'hats') return hatsReveal(s);
    if (kind === 'rain') return giftRain(s);
  }
  function guestReveal(s, L, finale) {   // prezent trzęsie się, wybucha i wyskakuje świąteczny gość
    overlay(s); var name = FIXED_NAMES[L] || themeOf(L).name;
    var gl = mAdd(s.add.circle(GW / 2, 720, 260, 0xfff3a8, 0.25), 1001); s.tweens.add({ targets: gl, scale: 1.15, alpha: 0.4, duration: 900, yoyo: true, repeat: -1 });
    for (var k = 0; k < 14; k++) { var st0 = mAdd(txt(s, Phaser.Math.Between(60, 660), Phaser.Math.Between(200, 1100), '✨', Phaser.Math.Between(22, 40)), 1001); s.tweens.add({ targets: st0, alpha: 0.2, duration: Phaser.Math.Between(500, 1100), yoyo: true, repeat: -1 }); }
    var title = mAdd(txt(s, GW / 2, 250, 'Świąteczny gość!', 60, '#ffffff', '#c8203a'), 1003);
    var box = mAdd(s.add.image(GW / 2, 760, 'crate'), 1004); box.setScale(240 / box.width);
    var hint = mAdd(txt(s, GW / 2, 980, 'Stuknij prezent!', 36, '#fff3a8', '#3a1a6a'), 1004); s.tweens.add({ targets: hint, alpha: 0.4, duration: 500, yoyo: true, repeat: -1 });
    var taps = 0, done = false; box.setInteractive();
    s.tweens.add({ targets: box, angle: { from: -4, to: 4 }, duration: 160, yoyo: true, repeat: -1 });
    function burst() {
      done = true; hint.destroy(); sfx('fan1'); bells(); confetti(s); sparks(s, GW / 2, 700, 30);
      s.tweens.killTweensOf(box); s.tweens.add({ targets: box, scale: box.scale * 1.6, alpha: 0, duration: 350, onComplete: function () { box.setVisible(false); } });
      var c = guestCat(s, L, 0.01); var _p = H.cat; mAdd(c.outer, 1005); H.cat = _p; c.outer.setPosition(GW / 2, 880);
      s.tweens.add({ targets: c.outer, scale: 2.1, duration: 650, ease: 'Back.easeOut' });
      s.tweens.add({ targets: c.hopper, y: -40, duration: 300, yoyo: true, repeat: 2, delay: 650, ease: 'Sine.easeOut' });
      title.setText(name + ' przychodzi w gości!'); title.setFontSize(name.length > 9 ? 44 : 52);
      var line = mAdd(txt(s, GW / 2, 960, GUEST[L][1], 34, '#ffffff', '#2f8f4e'), 1006).setScale(0); s.tweens.add({ targets: line, scale: 1, delay: 700, duration: 400, ease: 'Back.easeOut' });
      mAdd(txt(s, GW / 2, 1030, finale ? 'Wszyscy goście przyjdą na Wigilię! 🎄' : 'Będzie odwiedzać Twój pokój! 🎄', 28, '#fff3a8'), 1006);
      c.outer.setSize(200, 260); c.outer.setInteractive(); c.outer.on('pointerup', function () { sfx('pop'); s.tweens.add({ targets: c.hopper, y: -50, duration: 220, yoyo: true }); line.setText(GUEST[L][1]); });
      var ok = mAdd(s.add.rectangle(GW / 2, 1140, 300, 96, 0x2f9a4a).setStrokeStyle(6, 0xffffff).setInteractive(), 1006); mAdd(txt(s, GW / 2, 1140, 'Hurra!', 44, '#ffffff'), 1007);
      ok.on('pointerup', function () { closeModal(); if (finale && H.xParade) H.xParade(); else if (H.xGuestVisit) s.time.delayedCall(1500, function () { H.xGuestVisit(L); }); });
    }
    box.on('pointerup', function () { if (done) return; taps++; sfx('pop'); sparks(s, GW / 2, 720, 6); s.tweens.add({ targets: box, scaleY: box.scaleY * 0.85, duration: 90, yoyo: true }); if (taps >= 3) burst(); });
  }
  function hatsReveal(s) {
    overlay(s); mAdd(txt(s, GW / 2, 330, 'Czapki Mikołaja!', 64, '#ffffff', '#c8203a'), 1003);
    mAdd(txt(s, GW / 2, 410, 'Dzisiaj wszystkie kotki je noszą! 🎅', 32, '#fff3a8'), 1003);
    for (var k = 0; k < 16; k++) (function (k) { var h = mAdd(s.add.image(Phaser.Math.Between(60, 660), -80, 'toyCrown'), 1004); h.setScale(Phaser.Math.FloatBetween(0.5, 1) * 110 / h.width).setAngle(Phaser.Math.Between(-30, 30));
      s.tweens.add({ targets: h, y: Phaser.Math.Between(500, 1050), angle: h.angle + Phaser.Math.Between(-90, 90), delay: k * 140, duration: 1300, ease: 'Bounce.easeOut' }); })(k);
    sfx('fan1'); bells();
    var ok = mAdd(s.add.rectangle(GW / 2, 1140, 300, 96, 0x2f9a4a).setStrokeStyle(6, 0xffffff).setInteractive(), 1006); mAdd(txt(s, GW / 2, 1140, 'Super!', 44, '#ffffff'), 1007);
    ok.on('pointerup', function () { closeModal(); if (H.xHatsUpd) H.xHatsUpd(true); });
  }
  function giftRain(s) {   // 15 sekund łapania spadających prezentów
    overlay(s); var got = 0, left = 15, over = false;
    mAdd(txt(s, GW / 2, 200, 'Deszcz prezentów!', 60, '#ffffff', '#c8203a'), 1003); var info = mAdd(txt(s, GW / 2, 275, 'Łap prezenty! 🎁 0', 34, '#fff3a8'), 1003);
    var tt = mAdd(txt(s, GW / 2, 330, '15', 34, '#ffffff'), 1003); xSnowFx(s, 1002, 260);
    var E = ['🎁', '🎁', '🍬', '⭐', '🔔', '🍪'];
    var ev = s.time.addEvent({ delay: 420, loop: true, callback: function () { if (over) return;
      var x = Phaser.Math.Between(70, 650), e = mAdd(txt(s, x, 380, E[Phaser.Math.Between(0, E.length - 1)], 76), 1004); e.setInteractive(new Phaser.Geom.Circle(e.width / 2, e.height / 2, 70), Phaser.Geom.Circle.Contains);
      var tw = s.tweens.add({ targets: e, y: 1280, angle: Phaser.Math.Between(-60, 60), duration: Phaser.Math.Between(2600, 3800), onComplete: function () { e.destroy(); } });
      e.on('pointerdown', function () { if (over || !e.active) return; tw.remove(); got++; gems += 3; sfx('pop'); sparks(s, e.x, e.y, 8); floatText(s, e.x, e.y - 40, '+3 💎', '#9fe8ff', '#2a4fb0', 30, 700); info.setText('Łap prezenty! 🎁 ' + got); e.destroy(); updateHUD(); });
    } }); modalObjs.push({ scene: s, destroy: function () { ev.remove(false); } });
    var tick = s.time.addEvent({ delay: 1000, repeat: 14, callback: function () { left--; tt.setText('' + left); if (left <= 0) end(); } }); modalObjs.push({ scene: s, destroy: function () { tick.remove(false); } });
    function end() { over = true; saveGame(); bells(); confetti(s); mAdd(txt(s, GW / 2, 640, 'Brawo! Złapane: ' + got, 52, '#ffffff', '#c8203a'), 1006); mAdd(txt(s, GW / 2, 720, '+' + got * 3 + ' 💎', 60, '#9fe8ff', '#2a4fb0'), 1006);
      var ok = mAdd(s.add.rectangle(GW / 2, 1140, 300, 96, 0x2f9a4a).setStrokeStyle(6, 0xffffff).setInteractive(), 1006); mAdd(txt(s, GW / 2, 1140, 'Super!', 44, '#ffffff'), 1007); ok.on('pointerup', function () { closeModal(); }); }
  }

'''
s=s[:start]+NEW+s[end:]
# wizyty gości i czapki w pokoju (w xmasScene, przed H.cat = _p końcowym)
rep("""    var dot = s.add.circle(700, 288, 10, 0xff4a5a).setDepth(23); H.advDot = dot;""",
"""    // Etap 63c: goście z kalendarza odwiedzają pokój (przechodzą po podłodze, stuknięcie = zabawa + 3 💎)
    var visiting = false;
    function visit(L, xStart, xStop, delay) {
      var _q = H.cat; H.cat = 'ui'; var c = guestCat(s, L, 0.72); H.cat = _q; var left = xStart < 0, y = 1070; c.outer.setPosition(xStart, y).setDepth(28); c.outer.scaleX *= left ? 1 : -1;
      var hop = s.tweens.add({ targets: c.hopper, y: -18, duration: 220, yoyo: true, repeat: -1 }), tapped = false;
      c.outer.setSize(170, 220); c.outer.setInteractive(); c.outer.on('pointerup', function () { if (modalObjs.length) return; sfx('pop'); s.tweens.add({ targets: c.inner, scaleY: c.inner.scaleY * 1.15, duration: 120, yoyo: true }); floatText(s, c.outer.x, y - 190, GUEST[L][1], '#ffffff', '#c8203a', 30, 1600); if (!tapped) { tapped = true; gems += 3; flyGems(s, c.outer.x, y - 100, 3, 3); updateHUD(); saveGame(); } });
      s.tweens.add({ targets: c.outer, x: xStop, delay: delay || 0, duration: Math.abs(xStop - xStart) * 7, onComplete: function () {
        hop.pause(); c.hopper.y = 0; if (!c.outer.scene) return; floatText(s, xStop, y - 190, GUEST[L][1], '#ffffff', '#2f8f4e', 30, 1800);
        s.time.delayedCall(4200, function () { if (!c.outer.scene) return; hop.resume(); c.outer.scaleX *= -1; var xe = left ? 820 : -100;
          s.tweens.add({ targets: c.outer, x: xe, duration: Math.abs(xe - xStop) * 7, onComplete: function () { killDestroy(c.outer); visiting = false; } }); });
      } });
    }
    H.xGuestVisit = function (L) { if (visiting) return; var gs = advGuests(); if (!gs.length) return; L = L || gs[Phaser.Math.Between(0, gs.length - 1)]; visiting = true; var left = Math.random() < 0.5; visit(L, left ? -100 : 820, Phaser.Math.Between(250, 470)); };
    H.xParade = function () { var gs = advGuests(); visiting = true; gs.forEach(function (L, k) { visit(L, -100 - k * 140, 120 + (k % 5) * 120, 0); }); s.time.delayedCall(16000, function () { visiting = false; }); };
    (function loopV() { s.time.delayedCall(Phaser.Math.Between(35000, 70000), function () { if (!modalObjs.length && !H.building) H.xGuestVisit(); loopV(); }); })();
    s.time.delayedCall(12000, function () { if (!modalObjs.length) H.xGuestVisit(); });
    // Etap 63c: dzień czapek Mikołaja – każdy kotek na drapaku dostaje czapkę (na cały dzień)
    H.xHatsUpd = function (pop) { var on = hatsOn(); cells.forEach(function (c) { if (!c || c.type !== 'cat') return; [c, c.buddy].forEach(function (x) { if (!x || !x.outer || !x.outer.scene) return;
        if (on && !x.crown && !x.xhat) { var sp = crownSpot(x), im = inWorld(function () { return s.add.image(sp.x, sp.y, 'toyCrown'); }); im.setOrigin(0.5, 1).setScale(sp.w / im.width); x.inner.add(im); x.xhat = im; if (pop) { var k0 = im.scale; im.setScale(0); s.tweens.add({ targets: im, scale: k0, duration: 400, ease: 'Back.easeOut', delay: Phaser.Math.Between(0, 600) }); } }
        else if ((!on || x.crown) && x.xhat) { x.xhat.destroy(); x.xhat = null; } }); }); };
    s.time.addEvent({ delay: 1500, loop: true, callback: function () { H.xHatsUpd(false); } });
    var dot = s.add.circle(700, 288, 10, 0xff4a5a).setDepth(23); H.advDot = dot;""")
open(W,'w').write(s); print('ok')
