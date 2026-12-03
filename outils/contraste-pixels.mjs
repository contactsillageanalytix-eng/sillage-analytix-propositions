// Contraste réel du texte sur son fond (vidéo, dégradés) : mesure au pixel, pire cas.
// Usage : node outils/contraste-pixels.mjs <page> [largeur] [attente-ms]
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
const items = await p.evaluate(() => {
  const out = [];
  document.querySelectorAll('main *').forEach(el => {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) return;
    if (el.closest('[aria-hidden="true"]')) return;
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (!r.width || r.bottom < 0 || r.top > innerHeight) return;
    if (cs.visibility === 'hidden') return;
    let color = cs.color.match(/[\d.]+/g).map(Number);
    if (cs.webkitTextFillColor && cs.webkitTextFillColor.includes('0)')) color = null; // texte en dégradé : mesuré à part
    // zones réellement couvertes par les lignes de texte (pas le cadre de l'élément ni ses coins arrondis)
    const rects = [];
    [...el.childNodes].filter(n => n.nodeType === 3 && n.nodeValue.trim()).forEach(n => {
      const rg = document.createRange(); rg.selectNodeContents(n);
      [...rg.getClientRects()].forEach(q => { if (q.width > 2 && q.bottom > 0 && q.top < innerHeight) rects.push({ x: Math.max(0, q.x), y: Math.max(0, q.y), w: Math.min(q.width, innerWidth - q.x), h: Math.min(q.height, innerHeight - q.y) }); });
    });
    out.push({ text: el.textContent.trim().slice(0, 40), color, size: parseFloat(cs.fontSize), weight: +cs.fontWeight, rects });
  });
  return out;
});
// fond seul : texte rendu transparent
await p.addStyleTag({ content: 'main *, main *::before, main *::after { color: transparent !important; -webkit-text-fill-color: transparent !important; text-shadow: none !important; } main svg { opacity: 0 !important; }' });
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
  let min = Infinity;
  for (const { x, y, w, h } of it.rects)
  for (let yy = Math.floor(y); yy < y + h; yy += 2) for (let xx = Math.floor(x); xx < x + w; xx += 2) {
    const i = (yy * img.width + xx) * 4; const bg = [img.data[i], img.data[i + 1], img.data[i + 2]];
    const fg = it.color.length > 3 && it.color[3] < 1 ? it.color.slice(0, 3).map((c, k) => c * it.color[3] + bg[k] * (1 - it.color[3])) : it.color.slice(0, 3);
    min = Math.min(min, ratio(fg, bg));
  }
  const large = it.size >= 24 || (it.size >= 18.66 && it.weight >= 700);
  const need = large ? 3 : 4.5, ok = min >= need;
  if (!ok) fails++;
  worst = Math.min(worst, min);
  console.log(`${ok ? 'ok ' : 'KO '} ${min.toFixed(2)}:1 (min ${need}) ${it.size}px « ${it.text} »`);
}
console.log(`${page} @${width} : pire contraste ${worst.toFixed(2)}:1 · ${fails} échec(s)`);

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
