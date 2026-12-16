#!/usr/bin/env python3
"""Ecrit les fichiers du logo officiel dans assets/logo/, a partir de outils/logo/traces.json.

Les traces viennent des quatre PDF officiels (outils/logo/sources/), lus par extraire-traces.py.
Rien n'est redessine ici : le script ne fait que composer les variantes et leurs couleurs.
Couleurs : celles des PDF, l'encre Nuit ramenee a la valeur de la palette (#1E1B4B ; le PDF
donne #1E1A4D, simple ecart de conversion).

Usage, depuis la racine :
  python3 outils/logo/extraire-traces.py   (seulement si les PDF changent)
  python3 outils/logo/construire-logo.py
"""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
OUT = ICI.parent.parent / 'assets' / 'logo'
T = json.loads((ICI / 'traces.json').read_text(encoding='utf8'))
NUIT = '#1E1B4B'

# couleur par role : a = le A de l'icone, tHaut / tMilieu / tBas = les trois trainees,
# ink = SILLAGE, acc = le I, lam = le A sans barre (trace), sub = ANALYTI, spk = l'etincelle
CLAIR = {'a': NUIT, 'tHaut': '#A78BFA', 'tMilieu': '#7C3AED', 'tBas': '#C4B5FD',
         'ink': NUIT, 'acc': '#7C3AED', 'lam': '#7C3AED', 'sub': NUIT, 'spk': '#7C3AED'}
SOMBRE = {'a': '#FFFFFF', 'tHaut': '#C4B5FD', 'tMilieu': '#A78BFA', 'tBas': '#C4B5FD',
          'ink': '#FFFFFF', 'acc': '#A78BFA', 'lam': '#A78BFA', 'sub': '#FFFFFF', 'spk': '#A78BFA'}
# symbole du sprite des pages : couleurs pilotees par CSS
# currentColor = encre, --wm-acc = I, A, etincelle et trainee du milieu,
# --wm-t1 / --wm-t3 = trainees du haut et du bas, --wm-sub = ANALYTI
CSS = {'a': 'currentColor', 'tHaut': 'var(--wm-t1,#A78BFA)', 'tMilieu': 'var(--wm-acc,#7C3AED)',
       'tBas': 'var(--wm-t3,#C4B5FD)', 'ink': 'currentColor', 'acc': 'var(--wm-acc,#7C3AED)',
       'lam': 'var(--wm-acc,#7C3AED)', 'sub': 'var(--wm-sub,currentColor)', 'spk': 'var(--wm-acc,#7C3AED)'}
ICONE_VIOLET = {'fond': '#7C3AED', 'a': '#FFFFFF', 'tHaut': '#E9E3FF', 'tMilieu': '#FFFFFF', 'tBas': '#DDD3FF'}
ICONE_INDIGO = {'fond': NUIT, 'a': '#FFFFFF', 'tHaut': '#C4B5FD', 'tMilieu': '#A78BFA', 'tBas': '#C4B5FD'}


def vb(v):
    return ' '.join(('%g' % x) for x in v)


def formes(parts, c):
    out = ''
    for p in parts:
        if p['role'] == 'lam':
            out += f'<path d="{p["d"]}" fill="none" stroke="{c["lam"]}" stroke-width="{p["sw"]}" stroke-miterlimit="10"/>'
        else:
            ev = ' fill-rule="evenodd"' if p.get('evenodd') else ''
            out += f'<path d="{p["d"]}"{ev} fill="{c[p["role"]]}"/>'
    return out


def logo(c):
    L = T['logo']
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb(L["viewBox"])}" role="img" '
            f'aria-label="Sillage-Analytix">{formes(L["parts"], c)}</svg>\n')


def icone(c):
    I = T['icone']
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img" aria-label="Sillage-Analytix">'
            f'<rect width="120" height="120" rx="{I["rayon"]}" fill="{c["fond"]}"/>{formes(I["parts"], c)}</svg>\n')


fichiers = {
    'sillage-analytix-logo-clair.svg': logo(CLAIR),      # sur fond clair
    'sillage-analytix-logo-sombre.svg': logo(SOMBRE),    # sur fond sombre (fond transparent)
    'sillage-analytix-icone.svg': icone(ICONE_VIOLET),   # icone du site (onglet) : version violette
    'sillage-analytix-icone-indigo.svg': icone(ICONE_INDIGO),
    'symbole-logo.svg.txt': (f'<symbol id="wordmark" viewBox="{vb(T["logo"]["viewBox"])}">'
                             + formes(T['logo']['parts'], CSS) + '</symbol>\n'),
}
OUT.mkdir(parents=True, exist_ok=True)
for nom, contenu in fichiers.items():
    (OUT / nom).write_text(contenu, encoding='utf8')
    print(f'{nom:38s} {len(contenu.encode()):6d} octets')
