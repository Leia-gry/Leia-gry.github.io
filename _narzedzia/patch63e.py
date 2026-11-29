W='/home/claude/work/index.html'
s=open(W).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("  function drawMainBg() { H.bgG.clear(); bgDraw(H.bgG, bgEff(), 0, 0, GW, GH); if (H.xRoomUpd) H.xRoomUpd(); }",
"""  // Etap 63: tło rysowane RAZ na płótnie (obrazek), a nie co klatkę z setek kształtów – lżej dla telefonu
  function canvasG(ctx) {
    var st = { f: '#000', l: '#000', lw: 1, g: null };
    function col(c, a) { return 'rgba(' + (c >> 16 & 255) + ',' + (c >> 8 & 255) + ',' + (c & 255) + ',' + (a === undefined ? 1 : a) + ')'; }
    var o = {
      fillStyle: function (c, a) { st.f = col(c, a); st.g = null; return o; },
      lineStyle: function (w, c, a) { st.lw = w; st.l = col(c, a); return o; },
      fillGradientStyle: function (tl, tr, bl, br, a) { st.g = [col(tl, a), col(bl, a)]; return o; },
      fillRect: function (x, y, w, h) { if (st.g) { var gr = ctx.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, st.g[0]); gr.addColorStop(1, st.g[1]); ctx.fillStyle = gr; } else ctx.fillStyle = st.f; ctx.fillRect(x, y, w, h); return o; },
      fillEllipse: function (x, y, w, h) { ctx.fillStyle = st.f; ctx.beginPath(); ctx.ellipse(x, y, Math.abs(w / 2), Math.abs(h / 2), 0, 0, Math.PI * 2); ctx.fill(); return o; },
      strokeEllipse: function (x, y, w, h) { ctx.strokeStyle = st.l; ctx.lineWidth = st.lw; ctx.beginPath(); ctx.ellipse(x, y, Math.abs(w / 2), Math.abs(h / 2), 0, 0, Math.PI * 2); ctx.stroke(); return o; },
      fillTriangle: function (a, b, c, d, e, f) { ctx.fillStyle = st.f; ctx.beginPath(); ctx.moveTo(a, b); ctx.lineTo(c, d); ctx.lineTo(e, f); ctx.closePath(); ctx.fill(); return o; },
      fillRoundedRect: function (x, y, w, h, r) { ctx.fillStyle = st.f; ctx.beginPath(); if (ctx.roundRect) ctx.roundRect(x, y, w, h, r); else ctx.rect(x, y, w, h); ctx.fill(); return o; },
      fillPoints: function (pts) { ctx.fillStyle = st.f; ctx.beginPath(); pts.forEach(function (p, i) { if (i) ctx.lineTo(p.x, p.y); else ctx.moveTo(p.x, p.y); }); ctx.closePath(); ctx.fill(); return o; },
      beginPath: function () { ctx.beginPath(); return o; }, arc: function (x, y, r, a0, a1, ac) { ctx.arc(x, y, r, a0, a1, ac); return o; },
      strokePath: function () { ctx.strokeStyle = st.l; ctx.lineWidth = st.lw; ctx.stroke(); return o; }, clear: function () { return o; }
    };
    return o;
  }
  var BG_RES = 1.5;
  function drawMainBg() {
    var s = H.scene; H.bgG.clear();
    try {
      var tex = s.textures.exists('bgMain') ? s.textures.get('bgMain') : s.textures.createCanvas('bgMain', Math.round(GW * BG_RES), Math.round(GH * BG_RES)), ctx = tex.getContext();
      ctx.clearRect(0, 0, tex.width, tex.height); bgDraw(canvasG(ctx), bgEff(), 0, 0, tex.width, tex.height); tex.refresh();
      if (!H.bgImg || !H.bgImg.scene) { var _p = H.cat; H.cat = 'bg'; H.bgImg = s.add.image(0, 0, 'bgMain').setOrigin(0, 0).setDepth(-5.1).setScale(1 / BG_RES); H.cat = _p; }
    } catch (e) { if (H.bgImg && H.bgImg.scene) H.bgImg.setVisible(false); bgDraw(H.bgG, bgEff(), 0, 0, GW, GH); }   // awaryjnie – jak dawniej
    if (H.xRoomUpd) H.xRoomUpd();
  }""")
open(W,'w').write(s); print('ok')
