#!/usr/bin/env python3
"""Lit les quatre PDF officiels (outils/logo/sources/) et ecrit leurs traces dans outils/logo/traces.json.

Rien n'est redessine : chaque forme vient du PDF, convertie par pdftocairo (poppler), puis
- remise dans un repere simple (logo : boite serree autour du dessin ; icone : carre de 120) ;
- les formes faites de petits segments (le A, les trainees) sont allegees a 0,1 unite pres
  (algorithme de Douglas-Peucker), invisible a l'oeil, dix fois moins de points ;
- les lettres gardent leurs courbes telles quelles.
Les couleurs servent seulement a reconnaitre le role de chaque forme (encre, accent, trainees).

Usage, depuis la racine : python3 outils/logo/extraire-traces.py
Il faut pdftocairo (paquet poppler-utils).
"""
import json, re, subprocess, tempfile
from pathlib import Path

ICI = Path(__file__).resolve().parent
SRC = ICI / 'sources'


def svg_du_pdf(nom):
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / 'x.svg'
        subprocess.run(['pdftocairo', '-svg', str(SRC / nom), str(out)], check=True)
        return out.read_text(encoding='utf8')


def couleur(v):
    m = re.match(r'rgb\(([\d.]+)%, ([\d.]+)%, ([\d.]+)%\)', v or '')
    return '#%02X%02X%02X' % tuple(round(float(x) * 2.55) for x in m.groups()) if m else None


def trajets(svg):
    """Chaque <path> : couleur de fond ou de trait, regle, epaisseur, sous-trajets en segments absolus."""
    res = []
    for m in re.finditer(r'<path([^>]*)/>', svg):
        a = m.group(1)
        g = lambda k: (re.search(k + r'="([^"]*)"', a) or [None, None])[1]
        mat = [1, 0, 0, 1, 0, 0]
        if g('transform'):
            mat = [float(v) for v in re.findall(r'-?[\d.]+', g('transform'))]
        tf = lambda x, y: (mat[0] * x + mat[2] * y + mat[4], mat[1] * x + mat[3] * y + mat[5])
        t = re.findall(r'[MLCZ]|-?\d*\.?\d+', g(' d') or re.search(r' d="([^"]*)"', a).group(1))
        subs, i = [], 0
        while i < len(t):
            c = t[i]; i += 1
            if c == 'M':
                subs.append([('M',) + tf(float(t[i]), float(t[i + 1]))]); i += 2
            elif c == 'L':
                subs[-1].append(('L',) + tf(float(t[i]), float(t[i + 1]))); i += 2
            elif c == 'C':
                v = [float(x) for x in t[i:i + 6]]; i += 6
                subs[-1].append(('C',) + tf(v[0], v[1]) + tf(v[2], v[3]) + tf(v[4], v[5]))
        subs = [s for s in subs if len(s) > 1]  # pdftocairo ajoute un « M » isole apres chaque Z
        sw = g('stroke-width')
        res.append({'fill': couleur(g('fill')), 'stroke': couleur(g('stroke')), 'rule': g('fill-rule'),
                    'sw': float(sw) * mat[0] if sw else None, 'subs': subs})
    return res


def boite(subs):
    xs = [v for s in subs for seg in s for v in seg[1::2]]
    ys = [v for s in subs for seg in s for v in seg[2::2]]
    return min(xs), min(ys), max(xs), max(ys)


def rdp(pts, tol):
    if len(pts) < 3:
        return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]
    dx, dy = bx - ax, by - ay; n = (dx * dx + dy * dy) ** .5 or 1e-9
    k, dm = 0, -1
    for j in range(1, len(pts) - 1):
        d = abs(dy * (pts[j][0] - ax) - dx * (pts[j][1] - ay)) / n
        if d > dm:
            k, dm = j, d
    if dm <= tol:
        return [pts[0], pts[-1]]
    return rdp(pts[:k + 1], tol)[:-1] + rdp(pts[k:], tol)


def chemin(subs, f, tol, ferme=True):
    """Sous-trajets -> attribut d, dans le repere f(x, y). Polygones alleges, courbes gardees."""
    r = lambda v: ('%.2f' % v).rstrip('0').rstrip('.')
    out = []
    for s in subs:
        if all(seg[0] in 'ML' for seg in s):
            pts = [f(seg[1], seg[2]) for seg in s]
            if ferme and len(pts) > 3:
                # boucle fermee : on coupe au point le plus eloigne du depart pour garder les angles
                far = max(range(len(pts)), key=lambda j: (pts[j][0] - pts[0][0]) ** 2 + (pts[j][1] - pts[0][1]) ** 2)
                pts = rdp(pts[:far + 1], tol)[:-1] + rdp(pts[far:] + [pts[0]], tol)[:-1]
            else:
                pts = rdp(pts, tol)
            d = 'M' + ' L'.join(r(x) + ' ' + r(y) for x, y in pts)
        else:
            d = ''
            for seg in s:
                p = [f(seg[j], seg[j + 1]) for j in range(1, len(seg), 2)]
                d += seg[0] + ' '.join(r(x) + ' ' + r(y) for x, y in p)
        out.append(d + ('Z' if ferme else ''))
    return ''.join(out)


def polygones(subs, f, tol):
    """Pour le logo en particules : listes de points [x, y, x, y...] a 0,1 pres."""
    res = []
    for s in subs:
        pts = rdp([f(seg[1], seg[2]) for seg in s], tol)
        res.append([round(v, 1) for p in pts for v in p])
    return res


# ---------- logo (version claire : encre Nuit, accent Violet) ----------
P = [p for p in trajets(svg_du_pdf('sillage-analytix-logo-clair.pdf')) if p['fill'] or p['stroke']]
P = [p for p in P if p['fill'] not in ('#FFFFFF',)]  # la page
NUIT, VIOLET, LAV, PALE = '#1E1A4D', '#7C3AED', '#A78BFA', '#C4B5FD'
roles = []
for p in P:
    x0, y0, x1, y1 = boite(p['subs'])
    if p['stroke']:
        roles.append(('lam', p)); continue
    if x1 < 200:  # icone
        roles.append(({NUIT: 'a', LAV: 'tHaut', VIOLET: 'tMilieu', PALE: 'tBas'}[p['fill']], p)); continue
    if p['fill'] == VIOLET:
        roles.append(('spk' if x0 > 500 else 'acc', p)); continue
    roles.append(('ink' if y1 < 160 else 'sub', p))
assert [r for r, _ in roles].count('ink') == 5 and [r for r, _ in roles].count('sub') == 7, [r for r, _ in roles]

# boite serree autour du dessin (le trait du lambda compte pour sa demi-epaisseur)
lam = [p for r, p in roles if r == 'lam'][0]
bx = [boite(p['subs']) for _, p in roles]
X0 = min(b[0] for b in bx) - .5; Y0 = min(min(b[1] for b in bx), boite(lam['subs'])[1] - lam['sw']) - .5
X1 = max(b[2] for b in bx) + .5; Y1 = max(b[3] for b in bx) + .5
fl = lambda x, y: (x - X0, y - Y0)
logo = {'viewBox': [0, 0, round(X1 - X0, 2), round(Y1 - Y0, 2)], 'parts': []}
for r, p in roles:
    if r == 'lam':
        logo['parts'].append({'role': r, 'd': chemin(p['subs'], fl, .1, ferme=False), 'sw': round(p['sw'], 2)})
    else:
        logo['parts'].append({'role': r, 'd': chemin(p['subs'], fl, .1), 'evenodd': p['rule'] == 'evenodd'})

# meme dessin dans la version sombre ? (seules les couleurs changent)
S = [p for p in trajets(svg_du_pdf('sillage-analytix-logo-sombre.pdf')) if (p['fill'] or p['stroke'])]
S = [p for p in S if not (p['fill'] in ('#FFFFFF', NUIT) and boite(p['subs'])[2] - boite(p['subs'])[0] > 400)]
assert len(S) == len(P), (len(S), len(P))
for a, b in zip(P, S):
    assert all(abs(u - v) < .05 for u, v in zip(boite(a['subs']), boite(b['subs']))), 'logos clair et sombre differents'
couleurs_sombre = {r: (q['fill'] or q['stroke']) for (r, _), q in zip(roles, S)}

# ---------- icone (carre de 120) ----------
def icone(nom):
    T = [p for p in trajets(svg_du_pdf(nom)) if p['fill'] and p['fill'] != '#FFFFFF' or p['rule'] == 'evenodd']
    fond = [p for p in T if boite(p['subs'])[2] - boite(p['subs'])[0] > 400][0]
    fx0, fy0, fx1, fy1 = boite(fond['subs'])
    k = 120 / (fx1 - fx0)
    f = lambda x, y: ((x - fx0) * k, (y - fy0) * k)
    rayon = (fond['subs'][0][0][1] - fx0) * k  # depart du trajet : fin du coin arrondi, sur le cote haut
    reste = [p for p in trajets(svg_du_pdf(nom)) if p is not fond and boite(p['subs'])[2] - boite(p['subs'])[0] < 400]
    trainees = sorted([p for p in reste if p['rule'] != 'evenodd'], key=lambda p: boite(p['subs'])[3])
    a = [p for p in reste if p['rule'] == 'evenodd'][0]
    parts = [('a', a)] + list(zip(['tHaut', 'tMilieu', 'tBas'], trainees))
    return {'fond': fond['fill'], 'rayon': round(rayon, 2), 'f': f,
            'parts': [(r, p) for r, p in parts], 'couleurs': {r: p['fill'] for r, p in parts}}

iv, ii = icone('sillage-analytix-icone-violet.pdf'), icone('sillage-analytix-icone-indigo.pdf')
for (r1, a), (r2, b) in zip(iv['parts'], ii['parts']):
    assert r1 == r2 and all(abs(u - v) < .05 for u, v in zip(boite(a['subs']), boite(b['subs']))), 'icones differentes'
ico = {'viewBox': [0, 0, 120, 120], 'rayon': iv['rayon'],
       'parts': [{'role': r, 'd': chemin(p['subs'], iv['f'], .03), 'evenodd': p['rule'] == 'evenodd'} for r, p in iv['parts']],
       # pour le logo en particules : polygones dans le meme repere
       'polygones': {r: polygones(p['subs'], iv['f'], .08) for r, p in iv['parts']}}

data = {
    'source': 'outils/logo/sources/*.pdf (logos officiels Sillage-Analytix)',
    'logo': logo, 'icone': ico,
    'couleurs_pdf': {
        'logo-clair': {r: (p['fill'] or p['stroke']) for r, p in roles},
        'logo-sombre': couleurs_sombre,
        'icone-violet': dict(iv['couleurs'], fond=iv['fond']),
        'icone-indigo': dict(ii['couleurs'], fond=ii['fond']),
    },
}
(ICI / 'traces.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf8')
print('traces.json :', len(json.dumps(data)), 'octets ; logo', logo['viewBox'], '; icone rayon', ico['rayon'])
print(json.dumps(data['couleurs_pdf'], indent=1))
