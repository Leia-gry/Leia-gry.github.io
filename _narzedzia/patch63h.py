W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new):
    global s
    assert s.count(old)==1, old[:90]; s=s.replace(old,new)
# tekstury elfika (laleczka z filcu)
O="#2a3a30"; G="#1e6a45"; G2="#2a8458"; WH="#f7f7f2"; SK="#f9c9a0"
body = ('<path d="M86 232 L80 284 M114 232 L120 284" fill="none" stroke="%s" stroke-width="24" stroke-linecap="round"/>' % O +
 '<path d="M86 232 L80 284 M114 232 L120 284" fill="none" stroke="%s" stroke-width="17" stroke-linecap="round"/>' % G +
 '<path d="M66 284 Q64 298 80 296 Q92 296 94 286 Z M134 284 Q136 298 120 296 Q108 296 106 286 Z" fill="%s" stroke="%s" stroke-width="3" stroke-linejoin="round"/>' % (G, O) +
 '<path d="M66 182 L52 230" fill="none" stroke="%s" stroke-width="22" stroke-linecap="round"/><path d="M66 182 L52 230" fill="none" stroke="%s" stroke-width="15" stroke-linecap="round"/>' % (O, G) +
 '<ellipse cx="49" cy="240" rx="11" ry="13" fill="%s" stroke="%s" stroke-width="3"/>' % (WH, O) +
 '<path d="M62 172 Q56 238 76 246 L124 246 Q144 238 138 172 Z" fill="%s" stroke="%s" stroke-width="3.5" stroke-linejoin="round"/>' % (G, O) +
 '<path d="M74 190 Q72 220 80 238 M126 190 Q128 220 120 238" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="3 4"/>' % G2 +
 '<path d="M54 168 L72 194 L86 178 L100 204 L114 178 L128 194 L146 168 Q100 152 54 168 Z" fill="%s" stroke="#9aa8a0" stroke-width="3" stroke-linejoin="round"/>' % WH +
 '<path d="M56 114 Q24 96 14 74 Q26 120 60 136 Z" fill="%s" stroke="#c8906a" stroke-width="3" stroke-linejoin="round"/><path d="M144 114 Q176 96 186 74 Q174 120 140 136 Z" fill="%s" stroke="#c8906a" stroke-width="3" stroke-linejoin="round"/>' % (SK, SK) +
 '<defs><radialGradient id="xef" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#ffe2c8"/><stop offset="1" stop-color="%s"/></radialGradient></defs>' % SK +
 '<circle cx="100" cy="114" r="48" fill="url(#xef)" stroke="#c8906a" stroke-width="3"/>' +
 '<ellipse cx="72" cy="130" rx="11" ry="8" fill="#f59a88" opacity=".7"/><ellipse cx="128" cy="130" rx="11" ry="8" fill="#f59a88" opacity=".7"/>' +
 '<path d="M54 104 C52 66, 148 66, 146 104 C138 90, 124 86, 116 96 C110 82, 92 80, 86 94 C78 84, 62 90, 54 104 Z" fill="#7a3a1e" stroke="#4a220e" stroke-width="3" stroke-linejoin="round"/><path d="M70 86 Q86 74 104 78" fill="none" stroke="#c87a50" stroke-width="4" stroke-linecap="round" opacity=".8"/>' +
 ''.join('<ellipse cx="%d" cy="114" rx="9" ry="11" fill="#ffffff" stroke="%s" stroke-width="2"/><circle cx="%d" cy="116" r="6.5" fill="#3a8ee0"/><circle cx="%d" cy="116" r="3.5" fill="#1a2030"/><circle cx="%d" cy="113" r="2" fill="#ffffff"/>' % (x, O, x, x, x - 2) for x in (84, 116)) +
 '<path d="M74 104 Q84 98 94 104 M106 104 Q116 98 126 104" fill="none" stroke="#4a220e" stroke-width="2.5" stroke-linecap="round"/><path d="M75 108 l -4 -4 M125 108 l 4 -4" stroke="#1a2030" stroke-width="2" stroke-linecap="round"/>' +
 '<ellipse cx="100" cy="126" rx="5" ry="4" fill="#f0a888"/><path d="M88 134 Q100 152 112 134 Z" fill="#e85a6a" stroke="#a83040" stroke-width="2.5" stroke-linejoin="round"/><path d="M93 142 Q100 148 107 142" fill="#ffb0b8"/>' +
 '<path d="M58 86 C62 42, 98 14, 130 8 C128 32, 138 62, 144 86 Z" fill="%s" stroke="%s" stroke-width="3.5" stroke-linejoin="round"/>' % (G, O) +
 '<path d="M48 88 Q100 66 152 88 L152 102 Q100 82 48 102 Z" fill="%s" stroke="#9aa8a0" stroke-width="3" stroke-linejoin="round"/><circle cx="130" cy="10" r="11" fill="%s" stroke="#9aa8a0" stroke-width="3"/>' % (WH, WH))
arm = ('<path d="M20 8 L20 74" fill="none" stroke="%s" stroke-width="22" stroke-linecap="round"/><path d="M20 8 L20 74" fill="none" stroke="%s" stroke-width="15" stroke-linecap="round"/>' % (O, G) +
 '<ellipse cx="20" cy="84" rx="12" ry="14" fill="%s" stroke="%s" stroke-width="3"/><ellipse cx="31" cy="78" rx="5" ry="7" fill="%s" stroke="%s" stroke-width="2.5"/>' % (WH, O, WH, O))
rep("  Object.keys(XPODS).forEach(function (k) { reg(k, 180, 180, XPODS[k]); });",
    "  reg('xElfDoll', 200, 300, '%s'); reg('xElfArm', 40, 100, '%s');   // Etap 63d: elfik-laleczka Lei\n  Object.keys(XPODS).forEach(function (k) { reg(k, 180, 180, XPODS[k]); });" % (body.replace("'", "\\'"), arm.replace("'", "\\'")))
a=s.index("    // elf z lizakiem – czasem wychyla się zza krawędzi ekranu")
b=s.index("    function elfLater() {")
NEW=r'''    // Etap 63d: elfik (jak laleczka Lei) – od czasu do czasu wygląda zza krawędzi; dotknięty macha i mówi miłe rzeczy
    var ELF_LINES = ['Hej kochana Leia! 💚', 'Kocham Cię! ❤️', 'Jesteś najkochańsza! 🥰', 'Uściski od elfika! 🤗', 'Mikołaj przesyła buziaki! 😘', 'Jesteś super, Leia! ⭐',
      'Pilnuję Twoich kotków! 🐱', 'Wesołych Świąt, Leia! 🎄', 'Ale pięknie się bawisz! 🎉', 'Daj piątkę! ✋', 'Jesteś moją przyjaciółką! 💛', 'Mrugnij do mnie! 😉'], elfBag = [];
    function elfLine() { if (!elfBag.length) { elfBag = ELF_LINES.slice(2); Phaser.Utils.Array.Shuffle(elfBag); elfBag.unshift(ELF_LINES[0], ELF_LINES[1]); } return elfBag.shift(); }
    function elf() {
      if (modalObjs.length || H.building || document.hidden) return elfLater();
      var left = Math.random() < 0.5, dir = left ? 1 : -1, y0 = R(560, 1010), k = 0.82;
      var e = s.add.container(left ? -150 : GW + 150, y0).setDepth(16);
      var bd = s.add.image(0, 0, 'xElfDoll').setOrigin(0.5, 1); bd.setScale(200 * k / bd.width);
      var arm = s.add.image(34 * k, -120 * k, 'xElfArm').setOrigin(0.5, 0.08); arm.setScale(40 * k / arm.width).setAngle(-10);
      e.add([bd, arm]); e.setScale(dir, 1); e.setSize(170, 260); e.setInteractive(new Phaser.Geom.Rectangle(0, 0, 170, 260), Phaser.Geom.Rectangle.Contains);
      var bubble = null, gave = false, leaving = false, stay = null;
      function wave(n) { s.tweens.killTweensOf(arm); arm.setAngle(-140); s.tweens.add({ targets: arm, angle: -175, duration: 170, yoyo: true, repeat: n || 4, onComplete: function () { s.tweens.add({ targets: arm, angle: -10, duration: 250 }); } }); }
      function say(str) {
        if (bubble) bubble.destroy(); var t = txt(s, 0, 0, str, 30, '#1e6a45'), w = t.width + 40, h = 64, bx = Phaser.Math.Clamp(e.x + dir * 10, w / 2 + 12, GW - w / 2 - 12), by = Math.max(150, y0 - 270);
        var g = s.add.graphics(); g.fillStyle(0xffffff, 1).fillRoundedRect(-w / 2, -h / 2, w, h, 26); g.lineStyle(5, 0x2f9a4a, 1).strokeRoundedRect(-w / 2, -h / 2, w, h, 26);
        var tx = Phaser.Math.Clamp(e.x - bx, -w / 2 + 30, w / 2 - 30); g.fillStyle(0xffffff, 1).fillTriangle(tx - 14, h / 2 - 3, tx + 14, h / 2 - 3, tx, h / 2 + 22); g.lineStyle(5, 0x2f9a4a, 1).lineBetween(tx - 14, h / 2, tx, h / 2 + 22).lineBetween(tx, h / 2 + 22, tx + 14, h / 2);
        bubble = s.add.container(bx, by, [g, t]).setDepth(17).setScale(0); s.tweens.add({ targets: bubble, scale: 1, duration: 300, ease: 'Back.easeOut' });
        var b0 = bubble; s.time.delayedCall(3200, function () { if (b0.scene) s.tweens.add({ targets: b0, alpha: 0, duration: 300, onComplete: function () { b0.destroy(); } }); });
      }
      function goAway() { if (leaving) return; leaving = true; wave(2); say('Pa pa, Leia! 👋'); s.time.delayedCall(1300, function () { s.tweens.add({ targets: e, x: left ? -170 : GW + 170, duration: 450, ease: 'Back.easeIn', onComplete: function () { e.destroy(); elfLater(); } }); }); }
      function keep(ms) { if (stay) stay.remove(false); stay = s.time.delayedCall(ms, goAway); }
      sfx('mew'); s.tweens.add({ targets: e, x: left ? 72 : GW - 72, duration: 600, ease: 'Back.easeOut', onComplete: function () { wave(3); } });
      s.tweens.add({ targets: bd, angle: { from: -3, to: 3 }, duration: 900, yoyo: true, repeat: -1, ease: 'Sine.easeInOut' });
      keep(15000);
      e.on('pointerup', function () { if (leaving || modalObjs.length) return; sfx('twinkle'); wave(5); say(elfLine()); keep(9000);
        s.tweens.add({ targets: e, y: y0 - 24, duration: 160, yoyo: true, ease: 'Sine.easeOut' });
        for (var q = 0; q < 4; q++) floatText(s, e.x + dir * R(-30, 60), y0 - R(150, 250), ['❤️', '💚', '✨', '💖'][q], '#ffffff', '#ffffff', R(28, 40), 1200);
        if (!gave) { gave = true; gems += 5; flyGems(s, e.x, y0 - 120, 5, 5); updateHUD(); saveGame(); } });
    }
'''
s=s[:a]+NEW+s[b:]
rep("    function elfLater() { s.time.delayedCall(R(80000, 150000), elf); }\n    s.time.delayedCall(R(40000, 70000), elf); H.xElf = elf;",
    "    function elfLater() { s.time.delayedCall(R(50000, 100000), elf); }\n    s.time.delayedCall(R(20000, 35000), elf); H.xElf = elf;")
open(W,'w').write(s); print('ok')
