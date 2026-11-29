// Bot grający w Weterynarza: przechodzi wszystkie etapy podanymi wariantami, prawdziwymi dotknięciami na kanwie
const L = require('./lib.js');
const combos = JSON.parse(process.argv[2] || '[["thorn","oint","treats",50]]');
(async () => {
  const sv = L.leiaSave(); for (let l = 58; l <= 84; l++) { sv.discovered[l] = 1; sv.owned[l] = [1, 1, 1, 1, 1, 1]; }
  const { b, p, errs } = await L.open({ save: sv });
  for (let i = 0; i < 4; i++) { await p.evaluate(() => { try { window.__t.closeModal() } catch (e) { } }); await p.waitForTimeout(150); }
  await p.evaluate(() => {
    const D = (a, b, c, d) => Math.hypot(a - c, b - d), H = window.__cc.H;
    const V = () => H.vet.V;
    function setTip(x, y) { const v = V(); v.fing = { x, y }; const nx = x, ny = y - 130, md = v.last ? D(v.last.x, v.last.y, nx, ny) : 0; v.tip = { x: nx, y: ny }; v.last = { x: nx, y: ny }; if (v.tool) v.tool.setPosition(nx, ny); return md; }
    window.__vb = {
      down(x, y) { const v = V(); v.down = true; v.last = null; setTip(x, y); if (v.downF) v.downF(v.tip, { x, y }); },
      mv(x, y) { const v = V(); if (!v.down) return; const md = setTip(x, y); if (v.move) v.move(v.tip, md, { x, y }); },
      up(x, y) { const v = V(); v.down = false; if (v.up) v.up(v.tip, { x: x || 0, y: y || 0 }); }
    };
  });
  const down = (x, y) => p.evaluate(([x, y]) => window.__vb.down(x, y), [x, y]);
  const mv = (x, y) => p.evaluate(([x, y]) => window.__vb.mv(x, y), [x, y]);
  const up = () => p.evaluate(() => window.__vb.up());
  const wait = ms => p.waitForTimeout(ms);
  const st = () => p.evaluate(() => { const H = window.__cc.H, v = H.vet; return v ? { hint: v.hint(), T: H.vetT, m: v.mouth, be: v.belly, B: v.B, dirt: (H.vetDirt || []).filter(d => d.visible && d.alpha > 0).map(d => [d.x, d.y]), tg: v.tangles.filter(t => !t.rmv && t.scene).map(t => [t.x, t.y]), wet: v.wetNow().map(d => [d.x, d.y]), fish: (H.vetFish || []).filter(f => f.alive && f.scene).map(f => [f.x, f.y]) } : null; });
  async function rub(x, y, ms, r = 34) { await down(x, y); const t0 = Date.now(); let a = 0; while (Date.now() - t0 < ms) { a += 0.9; await mv(x + Math.cos(a) * r, y + Math.sin(a) * r * 0.6); await wait(30); } await up(); }
  async function hold(x, y, ms) { await down(x, y); const t0 = Date.now(); let k = 0; while (Date.now() - t0 < ms) { await mv(x + (k++ % 2 ? 3 : -3), y); await wait(60); } await up(); }
  async function tap(x, y) { await down(x, y); await wait(60); await up(); await wait(120); }
  async function drag(x0, y0, x1, y1) { await down(x0, y0); for (let k = 1; k <= 12; k++) { await mv(x0 + (x1 - x0) * k / 12, y0 + (y1 - y0) * k / 12); await wait(25); } await wait(80); await up(); }
  const results = [];
  for (const [v1, v2, v4, lvl] of combos) {
    await p.evaluate(([a, c, d]) => { const H = window.__cc.H; H.vetForce1 = a; H.vetForce2 = c; H.vetForce4 = d; }, [v1, v2, v4]);
    await p.evaluate((l) => { window.__cc.openVet(window.__t.scene, false, { l: l, sec: false }); }, lvl);
    await wait(900);
    const log = []; let last = '', same = 0, ok = false, t0 = Date.now(), tCh = Date.now(); console.log('== ' + [v1, v2, v4, lvl].join(' '));
    for (let it = 0; it < 2000; it++) {
      const S = await st(); if (!S) { log.push('brak vet'); break; }
      const h = S.hint; if (h !== last) { const ln = ((Date.now() - t0) / 1000).toFixed(1) + 's ' + h; log.push(ln); console.log('  ' + ln); last = h; same = 0; tCh = Date.now(); } else same++;
      if (/zdrowy i szczęśliwy/.test(h)) { ok = true; break; }
      if (Date.now() - tCh > 30000) { log.push('UTKNĄŁ: ' + h); await p.screenshot({ path: '/home/claude/tests/vet_stuck_' + v1 + '_' + v2 + '_' + v4 + '.png' }); break; }
      const T = S.T || [];
      if (/kolce/.test(h)) { for (const q of T) await hold(q[0], q[1], 650); }
      else if (/guma/.test(h)) { for (const q of T) await drag(q[0], q[1], q[0] + 40, q[1] - 230); }
      else if (/Rzepy/.test(h)) { for (const q of T) { await tap(q[0], q[1]); await tap(q[0], q[1]); await tap(q[0], q[1]); } }
      else if (/uszka/.test(h)) { for (const q of T) await rub(q[0], q[1], 1400, 22); }
      else if (/pazurki/.test(h)) { for (const q of T) await tap(q[0], q[1]); }
      else if (/maścią/.test(h)) { for (const q of T) await rub(q[0], q[1], 1300, 30); }
      else if (/plasterki|plasterk/.test(h) && /stuknij|Przyklej/.test(h)) { for (const q of T) await tap(q[0], q[1]); }
      else if (/bandażem/.test(h)) { const c = S.be; await down(c.x + 150, c.y); for (let a = 0; a < Math.PI * 9; a += 0.25) { await mv(c.x + Math.cos(a) * 150, c.y + Math.sin(a) * 110); await wait(20); } await up(); }
      else if (/temperaturę/.test(h)) { await hold(S.m.x, S.m.y, 2700); }
      else if (/syropek/.test(h)) { await hold(S.m.x, S.m.y, 500); }
      else if (/okład|termofor/.test(h)) { await hold(T[0][0], T[0][1], 2300); }
      else if (/chusteczką/.test(h)) { await rub(T[0][0], T[0][1], 1500, 30); }
      else if (/kropelki do noska/.test(h)) { await hold(S.m.x, S.m.y - S.B.height * 0.04, 2000); }
      else if (/szalikiem/.test(h)) { await drag(360, 1150, T[0][0], T[0][1] + 110); }
      else if (/stetoskopem/.test(h)) { await hold(S.be.x, S.be.y, 2300); }
      else if (/tabletką/.test(h)) { await drag(360, 1150, S.m.x, S.m.y + 110); }
      else if (/gąbką/.test(h)) { for (const q of S.dirt) await rub(q[0], q[1], 500, 30); }
      else if (/prysznic/.test(h)) { const B = S.B; await down(B.x, B.y + B.height * 0.2 + 130); for (let row = 0; row < 7; row++) { const y = B.y + B.height * (0.15 + row * 0.13) + 130; for (let k = 0; k <= 10; k++) { await mv(B.x + B.width * (row % 2 ? 1 - k / 10 : k / 10), y); await wait(45); } } await up(); }
      else if (/suszarką|Mokry/.test(h)) { for (const q of S.wet) await hold(q[0], q[1], 900); }
      else if (/kołtuny/.test(h)) { for (const q of S.tg) await rub(q[0], q[1], 450, 30); }
      else if (/chrupek/.test(h)) { await hold(360, 1050, 2400); }
      else if (/Podsuń/.test(h)) { await drag(360, 1130, S.m.x, S.m.y + 140); await wait(2600); }
      else if (/butelkę/.test(h)) { await hold(S.m.x, S.m.y, 3000); }
      else if (/rybki/.test(h)) { for (const q of S.fish) await tap(q[0], q[1]); await wait(150); }
      else if (/jedzenie|Mniam/.test(h)) { const xs = [230, 360, 490]; for (const x of xs) { await drag(x, 1150, S.m.x, S.m.y + 110); await wait(350); } }
      else await wait(400);
      await wait(150);
    }
    results.push({ combo: [v1, v2, v4, lvl], ok, s: ((Date.now() - t0) / 1000).toFixed(1) }); console.log(ok ? 'OK ' + ((Date.now() - t0) / 1000).toFixed(1) + 's' : 'FAIL');
    await wait(3800);
    for (let i = 0; i < 3; i++) { await p.evaluate(() => { try { window.__t.closeModal() } catch (e) { } }); await wait(150); }
  }
  console.log(JSON.stringify(results)); console.log('ERR', JSON.stringify(errs)); await b.close();
})();
