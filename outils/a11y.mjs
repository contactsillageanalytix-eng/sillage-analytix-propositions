// Contrôles accessibilité : axe-core (WCAG 2.1 AA) et parcours clavier avec visibilité du focus.
// Usage : LIBS=<node_modules avec three, lenis, axe-core> node outils/a11y.mjs <sortie.json> [url-de-base]
import { createRequire } from 'node:module';
import { writeFileSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');

const outFile = process.argv[2] || 'audit/a11y.json';
const base = process.argv[3] || 'http://127.0.0.1:8080/';
const libs = process.env.LIBS || '';
const pages = (process.env.PAGES || 'proposition-2-nuit-cinematique.html,proposition-3-eclaircie.html,proposition-4-cap.html,proposition-4-cap-clair.html').split(',');
const axeSrc = readFileSync(join(libs, 'axe-core/axe.min.js'), 'utf8');

const browser = await chromium.launch();
const result = {};
for (const p of pages) {
  result[p] = {};
  for (const [w, h] of [[375, 812], [1280, 800]]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h } });
    await ctx.route(/^https:\/\/unpkg\.com\//, route => { const m = route.request().url().match(/^https:\/\/unpkg\.com\/(three|lenis)@[^/]+\/(.*)$/); const f = m && join(libs, m[1], m[2]); return f && existsSync(f) ? route.fulfill({ body: readFileSync(f), contentType: 'text/javascript' }) : route.abort(); });
    const page = await ctx.newPage();
    await page.goto(base + p, { waitUntil: 'load' });
    await page.waitForTimeout(2500);
    // passer l'intro pour que le contenu soit révélé
    await page.evaluate(() => { const el = document.getElementById('intro'); const y = el && getComputedStyle(el).display !== 'none' ? el.offsetTop + el.offsetHeight : 0; if (window.SA && SA.lenis) SA.lenis.scrollTo(y, { immediate: true }); else scrollTo(0, y); });
    await page.waitForTimeout(4000);
    await page.addScriptTag({ content: axeSrc });
    const axe = await page.evaluate(async () => {
      const r = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21aa', 'best-practice'] } });
      const pick = v => ({ id: v.id, impact: v.impact, help: v.help, n: v.nodes.length, nodes: v.nodes.slice(0, 6).map(n => (n.target.join(' ') + ' · ' + (n.any[0]?.message || n.all[0]?.message || '')).slice(0, 220)) });
      return { violations: r.violations.map(pick), incomplete: r.incomplete.filter(v => v.id === 'color-contrast').map(pick) };
    });
    // parcours clavier : 60 tabulations depuis le haut
    await page.evaluate(() => { if (window.SA && SA.lenis) SA.lenis.scrollTo(0, { immediate: true }); scrollTo(0, 0); document.activeElement?.blur(); });
    await page.waitForTimeout(800);
    const tabs = [];
    for (let i = 0; i < 60; i++) {
      await page.keyboard.press('Tab');
      await page.waitForTimeout(120);
      tabs.push(await page.evaluate(() => {
        const el = document.activeElement; if (!el || el === document.body) return null;
        const cs = getComputedStyle(el), r = el.getBoundingClientRect();
        const outline = cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) > 0;
        const ring = cs.boxShadow && cs.boxShadow !== 'none';
        let op = 1; for (let e = el; e; e = e.parentElement) op *= +getComputedStyle(e).opacity;
        const inView = r.bottom > 0 && r.top < innerHeight && r.width > 0;
        return { el: el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (typeof el.className === 'string' && el.className ? '.' + el.className.split(' ')[0] : ''), text: (el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 40), focusStyle: outline ? 'outline ' + cs.outlineColor + ' ' + cs.outlineWidth : ring ? 'box-shadow' : 'AUCUN', opacity: +op.toFixed(2), inView, size: Math.round(r.width) + 'x' + Math.round(r.height) };
      }));
    }
    result[p][w] = { axe, tabs };
    const v = axe.violations.map(x => `${x.id}(${x.n})`).join(', ');
    const noFocus = tabs.filter(t => t && t.focusStyle === 'AUCUN').length, hidden = tabs.filter(t => t && (t.opacity < 0.5 || !t.inView)).length;
    console.log(`${p} @${w} : axe ${v || 'aucune violation'} · contraste à vérifier ${axe.incomplete[0]?.n || 0} · focus sans style ${noFocus}/60 · focus invisible ou hors écran ${hidden}/60`);
    await ctx.close();
  }
}
writeFileSync(outFile, JSON.stringify(result, null, 1));
await browser.close();
