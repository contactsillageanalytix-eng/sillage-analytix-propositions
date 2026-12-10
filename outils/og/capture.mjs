// Image de partage (og:image) 1200 x 630 avec le nouveau logo.
// Usage, depuis la racine : node outils/og/capture.mjs
// puis, pour l'alleger (environ 300 Ko) :
// python3 -c "from PIL import Image; Image.open('assets/og/og-image.png').convert('RGB').save('assets/og/og-image.png', optimize=True)"
// Source : outils/og/og-image-source.html (logo inverse officiel, ciel de P4). Sortie : assets/og/og-image.png
import { createRequire } from 'node:module';
import { resolve } from 'node:path';
const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.goto('file://' + resolve('outils/og/og-image-source.html')); await p.waitForTimeout(300);
await p.screenshot({ path: 'assets/og/og-image.png' });
await b.close();
console.log('assets/og/og-image.png');
