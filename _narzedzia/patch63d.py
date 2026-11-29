W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
# maść: cele dla testu
rep("""      wounds.forEach(function (w) { w.ring = tmp(s.add.circle(w.x, w.y, 34, 0xffffff, 0).setStrokeStyle(4, 0xffb02e), 1006); s.tweens.add({ targets: w.ring, scale: 1.3, alpha: 0.3, duration: 600, yoyo: true, repeat: -1 }); });
      V.move = function (t, md) { wounds.forEach(function (w) { if (w.oint""",
"""      wounds.forEach(function (w) { w.ring = tmp(s.add.circle(w.x, w.y, 34, 0xffffff, 0).setStrokeStyle(4, 0xffb02e), 1006); s.tweens.add({ targets: w.ring, scale: 1.3, alpha: 0.3, duration: 600, yoyo: true, repeat: -1 }); });
      H.vetT = wounds.map(function (w) { return [w.x, w.y]; });
      V.move = function (t, md) { wounds.forEach(function (w) { if (w.oint""")
rep("      var band = tmp(s.add.graphics(), 1006), total = 0, lastA = null, quarter = 0, bw = B.width * 0.36;",
    "      var band = tmp(s.add.graphics(), 1006), total = 0, lastA = null, quarter = 0, bw = B.width * 0.36; H.vetT = [[belly.x, belly.y]];")
rep("      var mz = tmp(s.add.circle(mouth.x, mouth.y, 60, 0xffffff, 0).setStrokeStyle(5, 0xffb02e), 1007); s.tweens.add({ targets: mz, scale: 1.25, alpha: 0.4, duration: 600, yoyo: true, repeat: -1 });\n      V.tick = function () { if (!V.down || DT(V.tip, mouth.x, mouth.y) > 70) return; var l0 = lvl;",
    "      var mz = tmp(s.add.circle(mouth.x, mouth.y, 60, 0xffffff, 0).setStrokeStyle(5, 0xffb02e), 1007); s.tweens.add({ targets: mz, scale: 1.25, alpha: 0.4, duration: 600, yoyo: true, repeat: -1 }); H.vetT = [[mouth.x, mouth.y]];\n      V.tick = function () { if (!V.down || DT(V.tip, mouth.x, mouth.y) > 70) return; var l0 = lvl;")
# syrop: łyżeczka przy pyszczku – liczy się i łyżeczka, i palec (jak przy innych narzędziach)
rep("        V.tick = function () { if (!V.down || D(V.tip.x, V.tip.y - 20, mouth.x, mouth.y) > 70) return; V.tick = null;",
    "        H.vetT = [[mouth.x, mouth.y]];\n        V.tick = function () { if (!V.down || DT({ x: V.tip.x, y: V.tip.y - 20 }, mouth.x, mouth.y) > 75) return; V.tick = null;")
rep("H.vetDirt = dirt; H.vet = { tangles: tangles, hint: function () { return hint.text; },",
    "H.vetDirt = dirt; H.vet = { tangles: tangles, mouth: mouth, belly: belly, B: B, wet: function () { return wet; }, hint: function () { return hint.text; },")
open(W,'w').write(s); print('ok')
