import re
W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
# --- mowa (głos telefonu, po polsku)
rep("  function sfx(n, p) { if (!muted && SFX[n]) SFX[n](p); }",
r"""  function sfx(n, p) { if (!muted && SFX[n]) SFX[n](p); }
  // Etap 63f: postacie MÓWIĄ (synteza mowy telefonu, polski głos) – Leia jeszcze słabo czyta
  var PL_VOICE = null;
  function plVoice() { try { if (!PL_VOICE) { var vs = window.speechSynthesis.getVoices() || []; PL_VOICE = vs.filter(function (v) { return /^pl/i.test(v.lang) && /female|zosia|ewa|paulina|kobieta|google/i.test(v.name); })[0] || vs.filter(function (v) { return /^pl/i.test(v.lang); })[0] || null; } } catch (e) { } return PL_VOICE; }
  try { if (window.speechSynthesis) { window.speechSynthesis.onvoiceschanged = function () { PL_VOICE = null; plVoice(); }; plVoice(); } } catch (e) { }
  function speak(str, pitch, rate) {
    if (muted || !window.speechSynthesis || !str) return;
    try { var t = String(str).replace(/[\u{1F000}-\u{1FFFF}\u{2600}-\u{27BF}\u{2B00}-\u{2BFF}️‍]/gu, '').replace(/\s*\d+\s*\/\s*\d+\s*$/, '').replace(/\s+/g, ' ').trim(); if (!t) return;
      var u = new SpeechSynthesisUtterance(t); u.lang = 'pl-PL'; var v = plVoice(); if (v) u.voice = v; u.pitch = pitch || 1.3; u.rate = rate || 0.95; u.volume = 1;
      window.speechSynthesis.cancel(); window.speechSynthesis.speak(u); } catch (e) { }
  }
  function brawo() { if (XMAS) speak('Brawo, Leia! Wesołych Świąt!', 1.3); else speak('Brawo, Leia!', 1.3); return XMAS ? 'Brawo, Leia! 🎄' : 'Brawo, Leia!'; }
  function xHatOn(cat) {   // czapka Mikołaja na kotku w minigrach (święta)
    if (!XMAS || !cat || cat.level >= 73 || !cat.outer || !cat.outer.scene) return; try { var sp = crownSpot(cat), im = cat.outer.scene.add.image(sp.x, sp.y, 'toyCrown'); im.setOrigin(0.5, 1).setScale(sp.w / im.width); cat.inner.add(im); } catch (e) { }
  }""")
# Brawo, Leia! -> brawo()
n=s.count("txt(s, GW / 2, 330, 'Brawo, Leia!'")+s.count("txt(s, GW / 2, 640, 'Brawo, Leia!'")+s.count("txt(s, GW / 2, 980, 'Brawo, Leia!'")+s.count("txt(s, GW / 2, 560, 'Brawo, Leia!'")
s=re.sub(r"txt\(s, GW / 2, (\d+), 'Brawo, Leia!'", r"txt(s, GW / 2, \1, brawo()", s); print('brawo', n)
# elfik mówi
rep("e.on('pointerup', function () { if (leaving || modalObjs.length) return; sfx('twinkle'); wave(5); say(elfLine()); keep(9000);",
    "e.on('pointerup', function () { if (leaving || modalObjs.length) return; sfx('twinkle'); wave(5); var ln = elfLine(); say(ln); speak(ln, 1.6, 0.95); keep(9000);")
rep("function goAway() { if (leaving) return; leaving = true; wave(2); say('Pa pa, Leia! 👋');",
    "function goAway() { if (leaving) return; leaving = true; wave(2); say('Pa pa, Leia! 👋'); if (gave) speak('Pa pa, Leia!', 1.6);")
# goście mówią
rep("floatText(s, c.outer.x, y - 190, GUEST[L][1], '#ffffff', '#c8203a', 30, 1600); if (!tapped)",
    "floatText(s, c.outer.x, y - 190, GUEST[L][1], '#ffffff', '#c8203a', 30, 1600); speak(GUEST[L][1], gPitch(L)); if (!tapped)")
rep("  function guestCat(s, L, scale) {",
    "  function gPitch(L) { return L === 74 ? 0.75 : (L === 82 || L === 80 ? 0.9 : (L === 81 ? 1.15 : 1.45)); }\n  function guestCat(s, L, scale) {")
rep("var line = mAdd(txt(s, GW / 2, 990, GUEST[L][1], 34, '#ffffff', '#2f8f4e'), 1006).setScale(0);",
    "var line = mAdd(txt(s, GW / 2, 990, GUEST[L][1], 34, '#ffffff', '#2f8f4e'), 1006).setScale(0); s.time.delayedCall(500, function () { speak(name + ' przychodzi w gości! ' + GUEST[L][1], gPitch(L)); });")
rep("line.setText(GUEST[L][1]); });","line.setText(GUEST[L][1]); speak(GUEST[L][1], gPitch(L)); });")
rep("var hint = mAdd(txt(s, GW / 2, 980, 'Stuknij prezent!', 36, '#fff3a8', '#3a1a6a'), 1004);",
    "var hint = mAdd(txt(s, GW / 2, 980, 'Stuknij prezent!', 36, '#fff3a8', '#3a1a6a'), 1004); speak('Świąteczny gość! Stuknij prezent trzy razy!');")
rep("overlay(s); mAdd(txt(s, GW / 2, 330, 'Czapki Mikołaja!', 64, '#ffffff', '#c8203a'), 1003);",
    "overlay(s); mAdd(txt(s, GW / 2, 330, 'Czapki Mikołaja!', 64, '#ffffff', '#c8203a'), 1003); speak('Czapki Mikołaja! Dzisiaj wszystkie kotki je noszą!');")
rep("mAdd(txt(s, GW / 2, 200, 'Deszcz prezentów!', 60, '#ffffff', '#c8203a'), 1003);",
    "mAdd(txt(s, GW / 2, 200, 'Deszcz prezentów!', 60, '#ffffff', '#c8203a'), 1003); speak('Deszcz prezentów! Łap prezenty!');")
rep("mAdd(txt(s, GW / 2, 640, 'Brawo! Złapane: ' + got, 52, '#ffffff', '#c8203a'), 1006);",
    "mAdd(txt(s, GW / 2, 640, 'Brawo! Złapane: ' + got, 52, '#ffffff', '#c8203a'), 1006); speak('Brawo, Leia! Złapałaś ' + got + ' prezentów!');")
rep("mAdd(txt(s, GW / 2, 230, '🎄 Kalendarz adwentowy 🎄', 40, '#ffffff', '#c8203a'), 1002);",
    "mAdd(txt(s, GW / 2, 230, '🎄 Kalendarz adwentowy 🎄', 40, '#ffffff', '#c8203a'), 1002); speak(av.length ? 'Kalendarz adwentowy! Otwórz świecące okienko!' : 'Kalendarz adwentowy! Jutro kolejna niespodzianka!');")
# minigry – głos + świąteczne dodatki
rep("    add(txt(s, GW / 2, 295, XMAS ? 'Świąteczne minigry' : 'Minigry',",
    "    if (XMAS) speak('Świąteczne minigry! Wybierz zabawę!');\n    add(txt(s, GW / 2, 295, XMAS ? 'Świąteczne minigry' : 'Minigry',")
rep("    mAdd(txt(s, GW / 2, 195, XMAS ? 'Świąteczne pary!' : 'Znajdź pary!',",
    """    if (XMAS) { speak('Świąteczne pary! Znajdź dwa takie same obrazki!'); var mb = []; for (var bk = 0; bk < 13; bk++) mb.push(mAdd(s.add.ellipse(80 + bk * 47, 140 + Math.sin((80 + bk * 47) / 40) * 5, 12, 17, [0xff4a5a, 0xffd23f, 0x3ecf6b, 0x3fa7ff, 0xff8fd0][bk % 5]), 1003)); s.tweens.add({ targets: mb, alpha: { from: 1, to: 0.35 }, duration: 520, yoyo: true, repeat: -1, delay: function (t, k, v, i) { return (i % 3) * 260; } });
      [[90, 1050, '🎄'], [630, 1050, '⛄'], [200, 1065, '🎁'], [520, 1065, '🎁']].forEach(function (q) { mAdd(txt(s, q[0], q[1], q[2], 60, '#000000'), 1002); }); }
    mAdd(txt(s, GW / 2, 195, XMAS ? 'Świąteczne pary!' : 'Znajdź pary!',""")
rep("    mAdd(txt(s, GW / 2 - 20, 165, XMAS ? 'Zaprowadź do prezentu!'",
    "    if (XMAS) speak('Zaprowadź kotka do prezentu! Przeciągaj go palcem.');\n    mAdd(txt(s, GW / 2 - 20, 165, XMAS ? 'Zaprowadź do prezentu!'")
rep("    mAdd(txt(s, 330, 140, XMAS ? 'Ciachanie słodyczy!'",
    "    if (XMAS) speak('Ciachanie słodyczy! Przeciągnij palcem przez słodycze!');\n    mAdd(txt(s, 330, 140, XMAS ? 'Ciachanie słodyczy!'")
rep("mAdd(txt(s, GW / 2, 140, XMAS ? 'Śnieżne Bańki!' : 'Kocie Bańki!',",
    "if (XMAS) speak('Śnieżne bańki! Złap piętnaście baniek!'); mAdd(txt(s, GW / 2, 140, XMAS ? 'Śnieżne Bańki!' : 'Kocie Bańki!',")
# taniec: tekst, choinki, lampki, czapka
i=s.index("mAdd(txt(s, GW / 2, 205, 'Stuknij, gdy łapk"); j=s.index("'",i+30)
seg=s[i:s.index(";",i)]
print(seg)
rep(seg, seg.replace("'Stuknij, gdy łapka jest w kółku!'","XMAS ? 'Stuknij, gdy dzwoneczek jest w kółku!' : 'Stuknij, gdy łapka jest w kółku!'") if "'Stuknij, gdy łapka jest w kółku!'" in seg else seg)
rep("    m.cnt = mAdd(txt(s, GW / 2, 262, '🐾 0', 34, '#ffe14d', '#a86b00'), 1011);",
    """    m.cnt = mAdd(txt(s, GW / 2, 262, XMAS ? '🔔 0' : '🐾 0', 34, '#ffe14d', '#a86b00'), 1011);
    if (XMAS) { speak('Świąteczny taniec! Stukaj, gdy dzwoneczek jest w kółku!'); var tg2 = mAdd(s.add.graphics(), 1002); [[70, 760], [650, 760]].forEach(function (q) { var x = q[0], y = q[1]; tg2.fillStyle(0x1f7a3a, 1).fillTriangle(x - 60, y, x + 60, y, x, y - 110).fillTriangle(x - 48, y - 70, x + 48, y - 70, x, y - 170).fillTriangle(x - 34, y - 135, x + 34, y - 135, x, y - 220); tg2.fillStyle(0x7a4a2c, 1).fillRect(x - 10, y, 20, 24); [[-30, -20, 0xff4a5a], [26, -40, 0xffd23f], [-14, -96, 0x3fa7ff], [16, -150, 0xff8fd0]].forEach(function (b) { tg2.fillStyle(b[2], 1).fillCircle(x + b[0], y + b[1], 8); }); mAdd(txt(s, x, y - 236, '⭐', 40), 1002); });
      var db = []; for (var bk = 0; bk < 16; bk++) db.push(mAdd(s.add.ellipse(22 + bk * 45.5, 30 + Math.sin(bk / 2) * 10, 14, 20, [0xff4a5a, 0xffd23f, 0x3ecf6b, 0x3fa7ff, 0xff8fd0][bk % 5]), 1003)); s.tweens.add({ targets: db, alpha: { from: 1, to: 0.3 }, duration: 520, yoyo: true, repeat: -1, delay: function (t, k, v, i) { return (i % 3) * 260; } }); }""")
rep("cat.outer.setPosition(GW / 2, 690).setScale(1.25); mAdd(cat.outer, 1005);","cat.outer.setPosition(GW / 2, 690).setScale(1.25); mAdd(cat.outer, 1005); xHatOn(cat);")
rep("cat.outer.setScale(0.42).setPosition(sx0, sy0 + 9); mAdd(cat.outer, 1005);","cat.outer.setScale(0.42).setPosition(sx0, sy0 + 9); mAdd(cat.outer, 1005); xHatOn(cat);")
rep("cat = buildCat(s, lv, { anim: false, ignoreHidden: true }); cat.outer.setScale(0.72).setPosition(0, -18);","cat = buildCat(s, lv, { anim: false, ignoreHidden: true }); xHatOn(cat); cat.outer.setScale(0.72).setPosition(0, -18);")
# weterynarz: podpowiedzi czytane na głos (bez powtarzania liczników)
rep("    function say(t) { hint.setText(t).setScale(0.8); s.tweens.add({ targets: hint, scale: 1, duration: 260, ease: 'Back.easeOut' }); }",
    "    var lastSaid = '';\n    function say(t) { hint.setText(t).setScale(0.8); s.tweens.add({ targets: hint, scale: 1, duration: 260, ease: 'Back.easeOut' }); var base = String(t).replace(/\\s*\\d+\\s*\\/\\s*\\d+\\s*$/, ''); if (base !== lastSaid) { lastSaid = base; speak(base); } }")
open(W,'w').write(s); print('ok')
