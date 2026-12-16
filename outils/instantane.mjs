// Garde-fou contenu Sillage-Analytix
// Enregistre, pour chaque page, le texte visible, les liens, les champs de formulaire et les meta.
// Usage : node outils/instantane.mjs <dossier-sortie> [url-de-base]
// Comparer : node outils/compare.mjs <instantane-avant> <instantane-apres>
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const out = process.argv[2] || 'instantanes/courant';
const base = process.argv[3] || 'http://127.0.0.1:8080/';
// LIBS : dossier node_modules contenant three@0.143.0 et lenis@1.3.23, servi à la place d'unpkg si le CDN est inaccessible
const libs = process.env.LIBS || '';
const pages = (process.env.PAGES || 'proposition-2-nuit-cinematique.html,proposition-3-eclaircie.html,proposition-4-cap.html,proposition-4-cap-clair.html').split(',');

mkdirSync(out, { recursive: true });
const browser = await chromium.launch();
let errors = 0;
for (const p of pages) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: 'reduce' });
  if (libs) await ctx.route(/^https:\/\/unpkg\.com\//, route => {
    const m = route.request().url().match(/^https:\/\/unpkg\.com\/(three|lenis)@[^/]+\/(.*)$/);
    const f = m && join(libs, m[1], m[2]);
    if (f && existsSync(f)) return route.fulfill({ body: readFileSync(f), contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } });
    return route.abort();
  });
  const page = await ctx.newPage();
  const consoleErrors = [];
  page.on('console', m => { if (m.type() === 'error') consoleErrors.push(m.text()); });
  page.on('pageerror', e => consoleErrors.push(String(e)));
  await page.goto(base + p, { waitUntil: 'networkidle', timeout: 60000 }).catch(e => consoleErrors.push('goto: ' + e.message));
  await page.waitForTimeout(1500);
  const snap = await page.evaluate(() => {
    const norm = s => (s || '').replace(/\s+/g, ' ').trim();
    // Texte : tout le contenu du DOM (masqué ou non), reconstitué bloc par bloc puis découpé en mots,
    // pour ne pas dépendre du découpage en <span> fait par les animations.
    // Les tuiles décoratives (.tiles) sont ignorées ici : leur texte est suivi via data-word et aria-label.
    const DECOR = '.tiles,.ftiles,[aria-hidden="true"]';
    const blockOf = el => { while (el && el !== document.body) { const d = getComputedStyle(el).display; if (!d.startsWith('inline') && d !== 'contents') return el; el = el.parentElement; } return document.body; };
    let stream = '', lastBlock = null;
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
      acceptNode(n) {
        const el = n.parentElement;
        if (!el || el.closest('script,style,noscript,template') || el.closest(DECOR)) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    while (walker.nextNode()) {
      const n = walker.currentNode, b = blockOf(n.parentElement);
      if (b !== lastBlock) { stream += '\n'; lastBlock = b; }
      stream += n.nodeValue;
    }
    const texts = stream.split('\n').map(norm).filter(Boolean);
    const decor = [...document.querySelectorAll('[data-word]')].map(e => e.id + '=' + e.dataset.word + '|' + (e.getAttribute('aria-label') || ''));
    const attrs = [];
    document.querySelectorAll('[aria-label],[alt],[placeholder],[title]').forEach(el => {
      for (const a of ['aria-label', 'alt', 'placeholder', 'title']) {
        if (el.hasAttribute(a) && norm(el.getAttribute(a))) attrs.push(a + '=' + norm(el.getAttribute(a)));
      }
    });
    const links = [...document.querySelectorAll('a[href]')].map(a => norm(a.getAttribute('href')) + ' | ' + norm(a.textContent || a.getAttribute('aria-label')));
    const forms = [...document.forms].map(f => ({
      action: f.getAttribute('action'), method: f.getAttribute('method'), id: f.id,
      fields: [...f.querySelectorAll('input,textarea,select,button')].map(i => [i.tagName.toLowerCase(), i.getAttribute('type'), i.getAttribute('name'), i.id, i.getAttribute('autocomplete'), i.hasAttribute('required'), i.type === 'hidden' ? i.getAttribute('value') : null].join('|'))
    }));
    const head = {
      title: document.title,
      lang: document.documentElement.lang,
      meta: [...document.querySelectorAll('meta[name],meta[property]')].map(m => (m.getAttribute('name') || m.getAttribute('property')) + '=' + m.getAttribute('content')),
      canonical: document.querySelector('link[rel=canonical]')?.href || null,
      ldjson: [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => norm(s.textContent))
    };
    const ids = [...document.querySelectorAll('[id]')].map(e => e.id).filter(id => document.querySelector(`a[href="#${CSS.escape(id)}"]`));
    return { head, texts, decor, attrs, links, forms, anchorTargets: ids };
  });
  snap.consoleErrors = consoleErrors;
  if (consoleErrors.length) errors++;
  writeFileSync(join(out, p.replace(/\.html$/, '.json')), JSON.stringify(snap, null, 1));
  console.log(`${p} : ${snap.texts.length} blocs de texte, ${snap.links.length} liens, ${snap.forms.length} formulaire(s), ${consoleErrors.length} erreur(s) console`);
  consoleErrors.forEach(e => console.log('   console : ' + e.slice(0, 200)));
  await ctx.close();
}
await browser.close();
process.exitCode = errors ? 2 : 0;
