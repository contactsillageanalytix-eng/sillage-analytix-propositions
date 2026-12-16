// Captures et contrôles responsive des pages, aux 4 largeurs.
// Usage : node outils/captures.mjs <dossier-sortie> [url-de-base]
// PAGES=a.html,b.html  LIBS=<node_modules contenant three et lenis> (remplace unpkg si le CDN est inaccessible)
import { createRequire } from 'node:module';
import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');

const out = process.argv[2] || 'captures/courant';
const base = process.argv[3] || 'http://127.0.0.1:8080/';
const pages = (process.env.PAGES || 'proposition-2-nuit-cinematique.html,proposition-3-eclaircie.html').split(',');
const libs = process.env.LIBS || '';
const WIDTHS = (process.env.WIDTHS || '375,768,1280,1440').split(',').map(Number);
const HEIGHT = { 375: 812, 768: 1024, 1280: 800, 1440: 900 };
const SECTIONS = ['top', 'diagnostic', 'sillage', 'approche', 'solutions', 'exemple', 'formation', 'engagements', 'secteurs', 'questions', 'contact', 'footer'];

const browser = await chromium.launch();
const report = {};
for (const p of pages) {
  const name = p.replace(/\.html$/, '');
  report[name] = {};
  for (const w of WIDTHS) {
    const dir = join(out, name, String(w));
    mkdirSync(dir, { recursive: true });
    const ctx = await browser.newContext({ viewport: { width: w, height: HEIGHT[w] || 900 }, deviceScaleFactor: 1, hasTouch: w < 1024, isMobile: w < 768 });
    if (libs) await ctx.route(/^https:\/\/unpkg\.com\//, route => {
      const m = route.request().url().match(/^https:\/\/unpkg\.com\/(three|lenis)@[^/]+\/(.*)$/);
      const f = m && join(libs, m[1], m[2]);
      if (f && existsSync(f)) return route.fulfill({ body: readFileSync(f), contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } });
      return route.abort();
    });
    const page = await ctx.newPage();
    const errors = [];
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    page.on('pageerror', e => errors.push(String(e)));
    await page.goto(base + p, { waitUntil: 'load', timeout: 60000 });
    await page.waitForTimeout(3000);
    let n = 0;
    const shot = async label => { await page.screenshot({ path: join(dir, `${String(n++).padStart(2, '0')}-${label}.png`) }); };
    const scrollTo = async y => {
      await page.evaluate(y => { if (window.SA && SA.lenis) SA.lenis.scrollTo(y, { immediate: true }); else window.scrollTo(0, y); }, y);
    };
    await shot('arrivee');
    const intro = await page.evaluate(() => { const el = document.getElementById('intro'); if (!el || getComputedStyle(el).display === 'none') return null; return { top: el.offsetTop, len: el.offsetHeight - innerHeight }; });
    if (intro) {
      for (const f of [0.3, 0.6, 0.85, 1]) {
        // défilement progressif pour laisser l'intro calculer ses phases
        const from = await page.evaluate(() => scrollY), to = intro.top + intro.len * f;
        for (let i = 1; i <= 8; i++) { await scrollTo(from + (to - from) * i / 8); await page.waitForTimeout(80); }
        await page.waitForTimeout(f >= 0.85 ? 3500 : 1200);
        await shot(`intro-${Math.round(f * 100)}`);
      }
    }
    for (const id of SECTIONS) {
      const y = await page.evaluate(id => { const el = id === 'footer' ? document.querySelector('footer') : document.getElementById(id); if (!el) return null; return el.getBoundingClientRect().top + scrollY - (id === 'top' ? 0 : 70); }, id);
      if (y === null) continue;
      const from = await page.evaluate(() => scrollY);
      for (let i = 1; i <= 6; i++) { await scrollTo(from + (y - from) * i / 6); await page.waitForTimeout(60); }
      await page.waitForTimeout(1600);
      await shot(id);
    }
    // contrôles responsive
    const checks = await page.evaluate(() => {
      const doc = document.documentElement;
      const overflowX = doc.scrollWidth - doc.clientWidth;
      const wide = [...document.querySelectorAll('body *')].filter(el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 0 && r.right > doc.clientWidth + 1 && cs.position !== 'fixed' && !el.closest('[aria-hidden="true"],canvas,video'); }).slice(0, 8).map(el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ')[0] : '') + ' →' + Math.round(el.getBoundingClientRect().right));
      const small = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[role=tab],summary,label.chip,[tabindex]:not([tabindex="-1"])')].filter(el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && (r.width < 44 || r.height < 44); }).map(el => { const r = el.getBoundingClientRect(); return `${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}${typeof el.className === 'string' && el.className ? '.' + el.className.split(' ')[0] : ''} « ${(el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 30)} » ${Math.round(r.width)}x${Math.round(r.height)}`; });
      const fontSizes = {};
      document.querySelectorAll('body *').forEach(el => { if ([...el.childNodes].some(c => c.nodeType === 3 && c.nodeValue.trim())) { const s = getComputedStyle(el).fontSize; fontSizes[s] = (fontSizes[s] || 0) + 1; } });
      const tiny = [...document.querySelectorAll('body *')].filter(el => [...el.childNodes].some(c => c.nodeType === 3 && c.nodeValue.trim()) && parseFloat(getComputedStyle(el).fontSize) < 12 && el.getBoundingClientRect().width > 0).slice(0, 10).map(el => `${el.tagName.toLowerCase()}.${typeof el.className === 'string' ? el.className.split(' ')[0] : ''} ${getComputedStyle(el).fontSize} « ${el.textContent.trim().slice(0, 30)} »`);
      return { overflowX, wide, smallTargets: small, fontSizes, tiny, docHeight: doc.scrollHeight };
    });
    checks.consoleErrors = errors;
    report[name][w] = checks;
    console.log(`${name} @${w} : ${n} captures · débord ${checks.overflowX}px · cibles <44px : ${checks.smallTargets.length} · erreurs console : ${errors.length} · hauteur ${checks.docHeight}px`);
    await ctx.close();
  }
  // version calme (prefers-reduced-motion) en pleine page
  for (const w of [375, 1280]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: HEIGHT[w] }, reducedMotion: 'reduce' });
    if (libs) await ctx.route(/^https:\/\/unpkg\.com\//, route => { const m = route.request().url().match(/^https:\/\/unpkg\.com\/(three|lenis)@[^/]+\/(.*)$/); const f = m && join(libs, m[1], m[2]); return f && existsSync(f) ? route.fulfill({ body: readFileSync(f), contentType: 'text/javascript' }) : route.abort(); });
    const page = await ctx.newPage();
    await page.goto(base + p, { waitUntil: 'load' }); await page.waitForTimeout(2500);
    await page.screenshot({ path: join(out, name, `calme-${w}-pleine-page.png`), fullPage: true });
    await ctx.close();
  }
}
writeFileSync(join(out, 'controles.json'), JSON.stringify(report, null, 1));
await browser.close();
