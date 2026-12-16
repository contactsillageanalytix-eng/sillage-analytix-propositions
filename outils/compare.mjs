// Compare deux instantanés du garde-fou contenu. Code de sortie 1 si un écart est trouvé.
// Usage : node outils/compare.mjs instantanes/reference instantanes/courant
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const [a, b] = process.argv.slice(2);
let diffs = 0;
const keys = ['head', 'words', 'decor', 'attrs', 'links', 'forms', 'anchorTargets'];
for (const f of readdirSync(a).filter(f => f.endsWith('.json'))) {
  if (!existsSync(join(b, f))) { console.log(`MANQUANT : ${f}`); diffs++; continue; }
  const A = JSON.parse(readFileSync(join(a, f))), B = JSON.parse(readFileSync(join(b, f)));
  // La suite exacte des mots fait foi ; le découpage en blocs peut changer avec la mise en page.
  for (const X of [A, B]) X.words = X.texts.join(' ').split(' ');
  if (JSON.stringify(A.texts) !== JSON.stringify(B.texts) && JSON.stringify(A.words) === JSON.stringify(B.words)) console.log(`info ${f} : découpage en blocs modifié, mots identiques`);
  for (const k of keys) {
    const sa = JSON.stringify(A[k]), sb = JSON.stringify(B[k]);
    if (sa === sb) continue;
    diffs++;
    console.log(`ECART ${f} · ${k}`);
    if (Array.isArray(A[k]) && Array.isArray(B[k])) {
      const ja = A[k].map(x => JSON.stringify(x)), jb = B[k].map(x => JSON.stringify(x));
      const setB = new Set(jb), setA = new Set(ja);
      ja.filter(x => !setB.has(x)).slice(0, 15).forEach(x => console.log('  - ' + x.slice(0, 200)));
      jb.filter(x => !setA.has(x)).slice(0, 15).forEach(x => console.log('  + ' + x.slice(0, 200)));
      if (ja.length === jb.length && ja.every(x => setB.has(x))) console.log('  (même contenu, ordre différent)');
      if (k === 'words') { let i = 0; while (i < ja.length && ja[i] === jb[i]) i++; console.log('  premier écart au mot ' + i + ' : « ' + A[k].slice(Math.max(0, i - 6), i + 6).join(' ') + ' » devient « ' + B[k].slice(Math.max(0, i - 6), i + 6).join(' ') + ' »'); }
    } else console.log('  avant : ' + sa.slice(0, 300) + '\n  après : ' + sb.slice(0, 300));
  }
}
console.log(diffs ? `${diffs} écart(s) : régression à corriger.` : 'Zéro écart.');
process.exitCode = diffs ? 1 : 0;
