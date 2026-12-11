// Contraste réel du texte sur son fond (vidéo, dégradés) : mesure au pixel, pire cas.
// Usage : node outils/contraste-pixels.mjs <page> [largeur] [attente-ms]
// SECTIONS=id1,id2 : mesure aussi chaque section, apres defilement jusqu'a elle (fond reel : video, particules)
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const zlibPng = require('node:zlib');

const [page, width = '1440', wait = '6000'] = process.argv.slice(2);
const H = { 375: 812, 768: 1024, 1280: 800, 1440: 900 }[width] || 900;
const lum = ([r, g, b]) => { const f = c => { c /= 255; return c <= .03928 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; }; return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
const ratio = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + .05) / (y + .05); };

const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: +width, height: H } });
const p = await ctx.newPage();
await p.goto('http://127.0.0.1:8080/' + page, { waitUntil: 'load' });
await p.waitForTimeout(+wait);
const SECTIONS = (process.env.SECTIONS || '').split(',').filter(Boolean);
let grandWorst = Infinity, grandFails = 0;
for (const sec of [null, ...SECTIONS]) {
if (sec) {
  await p.evaluate(id => { const el = document.getElementById(id) || document.querySelector(id); const pin = el.closest('[data-pin]'); const y = pin ? pin.offsetTop + pin.offsetHeight - innerHeight + 2 : el.getBoundingClientRect().top + scrollY - 80; window.scrollTo(0, y); }, sec);
  await p.waitForTimeout(2200);
  await p.evaluate(() => document.querySelectorAll('[data-r],.split').forEach(e => { const r = e.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0) e.classList.add('in'); }));
  await p.waitForTimeout(1200);
}
const items = await p.evaluate(() => {
  const out = [];
  /* barres fixes (navigation, bouton mobile) : le texte qu'elles recouvrent n'est pas visible, on ne le mesure pas */
  const bars = [...document.querySelectorAll('body *')].filter(e => { const c = getComputedStyle(e); return c.position === 'fixed' && +c.opacity > .05 && c.visibility !== 'hidden' && e.getBoundingClientRect().height < innerHeight * .5; }).map(e => e.getBoundingClientRect()).filter(r => r.width > 0);
  const covered = q => bars.some(r => q.x < r.right && q.right > r.left && q.y < r.bottom && q.bottom > r.top);
  document.querySelectorAll('main *, #top *, footer *, .ibeats *, .itop *').forEach(el => {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) return;
    if (el.closest('[aria-hidden="true"]')) return;
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (!r.width || r.bottom < 0 || r.top > innerHeight) return;
    if (cs.visibility === 'hidden') return;
    { let op = 1; for (let e = el; e; e = e.parentElement) op *= +getComputedStyle(e).opacity; if (op < .95) return; }
    let color = cs.color.match(/[\d.]+/g).map(Number);
    if (cs.webkitTextFillColor && cs.webkitTextFillColor.includes('0)')) color = null; // texte en dégradé : mesuré à part
    // zones réellement couvertes par les lignes de texte (pas le cadre de l'élément ni ses coins arrondis)
    const rects = [];
    /* parties masquees par un parent (overflow hidden, ex. demi-volets des tuiles) : invisibles, donc non mesurees */
    const clips = []; for (let e = el.parentElement; e && e !== document.body; e = e.parentElement) { const o = getComputedStyle(e); if (o.overflow !== 'visible' || o.overflowX !== 'visible') clips.push(e.getBoundingClientRect()); }
    const clip = q => { let x0 = q.left, y0 = q.top, x1 = q.right, y1 = q.bottom; for (const c of clips) { x0 = Math.max(x0, c.left); y0 = Math.max(y0, c.top); x1 = Math.min(x1, c.right); y1 = Math.min(y1, c.bottom); } return x1 - x0 > 2 && y1 - y0 > 2 ? { x: x0, y: y0, width: x1 - x0, height: y1 - y0, top: y0, bottom: y1, left: x0, right: x1 } : null; };
    [...el.childNodes].filter(n => n.nodeType === 3 && n.nodeValue.trim()).forEach(n => {
      const rg = document.createRange(); rg.selectNodeContents(n);
      [...rg.getClientRects()].map(clip).filter(Boolean).forEach(q => { const top = q.width > 2 && document.elementFromPoint(Math.min(innerWidth - 1, q.x + q.width / 2), Math.min(innerHeight - 1, Math.max(0, q.y + q.height / 2))); if (q.width > 2 && q.bottom > 0 && q.top < innerHeight && !covered(q) && top && (top === el || el.contains(top) || top.contains(el))) rects.push({ x: Math.max(0, q.x), y: Math.max(0, q.y), w: Math.min(q.width, innerWidth - q.x), h: Math.min(q.height, innerHeight - q.y) }); });
    });
    if (!rects.length) return;
    out.push({ text: el.textContent.trim().slice(0, 40), color, size: parseFloat(cs.fontSize), weight: +cs.fontWeight, rects });
  });
  return out;
});
// fond seul : texte rendu transparent
const tag = await p.addStyleTag({ content: 'main *, main *::before, main *::after, #top *, #top *::before, footer *, footer *::before, .ibeats *, .itop * { color: transparent !important; -webkit-text-fill-color: transparent !important; text-shadow: none !important; } main svg, #top svg, footer svg { opacity: 0 !important; }' });
await p.evaluate(() => document.querySelectorAll('video').forEach(v => v.pause()));
await p.waitForTimeout(400);
const shot = await p.screenshot();
const { PNG } = await (async () => { try { return require('pngjs'); } catch { return {}; } })();
let img;
if (PNG) img = PNG.sync.read(shot);
else {
  // décodage via le navigateur si pngjs est absent
  img = await p.evaluate(async b64 => {
    const i = new Image(); i.src = 'data:image/png;base64,' + b64; await i.decode();
    const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const g = c.getContext('2d'); g.drawImage(i, 0, 0);
    return { width: i.width, height: i.height, data: Array.from(g.getImageData(0, 0, i.width, i.height).data) };
  }, shot.toString('base64'));
}
let worst = Infinity, fails = 0;
for (const it of items) {
  if (!it.color) { console.log(`  (dégradé) « ${it.text} »`); continue; }
  let min = Infinity; const all = [];
  for (const { x, y, w, h } of it.rects)
  for (let yy = Math.floor(y); yy < y + h; yy += 2) for (let xx = Math.floor(x); xx < x + w; xx += 2) {
    const i = (yy * img.width + xx) * 4; const bg = [img.data[i], img.data[i + 1], img.data[i + 2]];
    const fg = it.color.length > 3 && it.color[3] < 1 ? it.color.slice(0, 3).map((c, k) => c * it.color[3] + bg[k] * (1 - it.color[3])) : it.color.slice(0, 3);
    const rr = ratio(fg, bg); all.push(rr); min = Math.min(min, rr);
  }
  const large = it.size >= 24 || (it.size >= 18.66 && it.weight >= 700);
  all.sort((m, n) => m - n); const p5 = all.length ? all[Math.floor(all.length * .05)] : Infinity;
  /* fond uni : pire pixel ; fond texture (particules, video) : 95 % des pixels au-dessus du seuil */
  const need = large ? 3 : 4.5, ok = (process.env.STRICT ? min : p5) >= need;
  if (!ok) fails++;
  worst = Math.min(worst, process.env.STRICT ? min : p5);
  console.log(`${ok ? 'ok ' : 'KO '} ${p5.toFixed(2)}:1 [pire pixel ${min.toFixed(2)}] (min ${need}) ${it.size}px « ${it.text} »`);
}
console.log(`${page} @${width}${sec ? ' #' + sec : ''} : pire contraste ${worst.toFixed(2)}:1 · ${fails} échec(s)`);
grandWorst = Math.min(grandWorst, worst); grandFails += fails;
await tag.evaluate(t => t.remove());
await p.evaluate(() => document.querySelectorAll('video').forEach(v => v.play().catch(() => {})));
}
if (SECTIONS.length) console.log(`TOTAL ${page} @${width} : pire ${grandWorst.toFixed(2)}:1 · ${grandFails} échec(s)`);

// menu mobile au clavier
if (+width < 1024) {
  await p.reload({ waitUntil: 'load' }); await p.waitForTimeout(500);
  await p.focus('#burger'); await p.keyboard.press('Enter'); await p.waitForTimeout(400);
  const opened = await p.evaluate(() => ({ open: document.getElementById('menu').classList.contains('is-open'), focus: document.activeElement.className || document.activeElement.tagName, inert: document.getElementById('menu').inert }));
  await p.keyboard.press('Escape'); await p.waitForTimeout(400);
  const closed = await p.evaluate(() => ({ open: document.getElementById('menu').classList.contains('is-open'), focus: document.activeElement.id, inert: document.getElementById('menu').inert }));
  console.log('menu clavier :', JSON.stringify({ opened, closed }));
}
await b.close();
