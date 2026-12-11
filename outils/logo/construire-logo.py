#!/usr/bin/env python3
"""Ecrit les fichiers du logo retenu (L'etincelle et le A) dans assets/logo/.

Les traces viennent tels quels de la maquette officielle
"Logo retenu - Sillage-Analytix" (export HTML, P8-1-Logo-final).
Rien n'est redessine ici : le script ne fait que composer les variantes.

Usage : python3 outils/logo/construire-logo.py   (depuis la racine du depot)
"""
from pathlib import Path

OUT = Path('assets/logo')

# --- traces officiels -------------------------------------------------------
SILLAGE = [  # (trace, role) ; role 'acc' = I et A en couleur d'accent
    ('M31.8 79.9C48.3 79.9 59 71.3 59 58.2C59 47.8 52.3 41.5 37.7 38.1L29.8 36.2C19.8 33.8 15.9 30.8 15.9 25.5C15.9 18.9 22.1 14.3 30.9 14.3C40.1 14.3 46 19.4 46.6 27.8H57.1C56.6 13.6 46.7 4.8 31.1 4.8C15.4 4.8 5.1 13.3 5.1 26.1C5.1 36.1 11.6 42.2 26.3 45.7L34.2 47.6C44.3 50 48.2 53.2 48.2 58.8C48.2 65.9 41.7 70.5 31.8 70.5C20.9 70.5 14.6 64.8 14.5 55.2H3.7C3.7 70.6 14.4 79.9 31.8 79.9Z', 'ink'),
    ('M86.2 6H75.3V78.8H86.2Z', 'acc'),
    ('M105.5 78.8H150.7V69.2H116.3V6H105.5Z', 'ink'),
    ('M165.7 78.8H211V69.2H176.5V6H165.7Z', 'ink'),
    ('M220.1 78.8H231.6L246.1 37.7C248.1 31.7 250.2 25.3 253.1 15.9C256 25.3 258 31.7 260 37.7L274 78.8H285.8L259.6 6H246.5Z', 'acc'),
    ('M330.3 79.9C348.2 79.9 361.5 67.3 361.5 49.9V41.6H332.8V50.6H350.8C350.8 62.2 341.9 70 330.4 70C316.6 70 307.5 58.9 307.5 42.4C307.5 25.8 316.6 14.7 330.4 14.7C340.4 14.7 348 20.8 350.1 29.8H361.1C358.8 15 346.1 4.8 330.2 4.8C310.8 4.8 296.6 20 296.6 42.4C296.6 64.5 310.6 79.9 330.3 79.9Z', 'ink'),
    ('M378.5 78.8H427.5V69.2H389.4V46.4H424.6V37H389.4V15.5H427.5V6H378.5Z', 'ink'),
]
ANALYTIX = [  # ligne fine, groupe translate(1 95.75) scale(0.42)
    'M1 72.8H7.9L15.8 51.2H47.6L55.4 72.8H62.4L35.6 0H27.9ZM17.9 45.2 25.4 24.8C27.2 19.7 29.1 14.3 31.8 6.2C34.4 14.3 36.3 19.7 38.1 24.8L45.5 45.2Z',
    'M151.8 72.8H158.4V26.3C158.4 22.6 158.3 16.8 158 9.2C162.7 16.6 166.5 22.7 169 26.3L200.1 72.8H207.6V0H201V49.7C201 52.8 201.2 58.8 201.2 63.6C198.2 58.6 194.9 53.4 192.6 50L159.2 0H151.8Z',
    'M297 72.8H303.9L311.8 51.2H343.6L351.4 72.8H358.4L331.6 0H323.9ZM313.9 45.2 321.4 24.8C323.2 19.7 325.1 14.3 327.8 6.2C330.4 14.3 332.3 19.7 334.1 24.8L341.5 45.2Z',
    'M447.8 72.8H490.3V66.8H454.4V0H447.8Z',
    'M601.8 72.8H608.4V41.3L635.5 0H627.8L612.3 23.8C609.8 27.5 607.5 31.3 605.1 35.1C602.8 31.3 600.5 27.5 598 23.8L582.4 0H574.7L601.8 41.3Z',
    'M719.9 6H744.2V72.8H750.8V6H775V0H719.9Z',
    'M872.6 0H866V72.8H872.6Z',
]
ETINCELLE_X = 'M0 -49.47 C4.21 -4.21 4.21 -4.21 49.47 0 C4.21 4.21 4.21 4.21 0 49.47 C-4.21 4.21 -4.21 4.21 -49.47 0 C-4.21 -4.21 -4.21 -4.21 0 -49.47 Z'
ETINCELLE = 'M0 -50 C6 -6 6 -6 50 0 C6 6 6 6 0 50 C-6 6 -6 6 -50 0 C-6 -6 -6 -6 0 -50 Z'
LAMBDA = 'M0.8 72.8H12.3L26.8 31.7C28.8 25.7 30.9 19.3 33.8 9.9C36.7 19.3 38.7 25.7 40.7 31.7L54.7 72.8H66.5L40.3 0H27.2Z'

# La maquette garde viewBox 0 0 430.78 130.31 avec overflow visible :
# l'etincelle depasse un peu a droite, on elargit la boite pour ne rien couper.
VB = '0 0 433 131'


def logo(ink, acc, sub, sparkle=None):
    sparkle = sparkle or acc
    a = ''.join(f'<path d="{d}" fill="{acc if r == "acc" else ink}"/>' for d, r in SILLAGE)
    b = ''.join(f'<path d="{d}" fill="{sub}"/>' for d in ANALYTIX)
    x = f'<g transform="translate(990.94 36.38) rotate(45)"><path d="{ETINCELLE_X}" fill="{sparkle}"/></g>'
    return f'<g>{a}</g><g transform="translate(1 95.75) scale(0.42)">{b}{x}</g>'


def icone(fond, etincelle, a='#FFFFFF'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">'
            f'<rect width="120" height="120" rx="27.6" fill="{fond}"/>'
            f'<g transform="translate(60 60) rotate(45)"><path d="{ETINCELLE}" fill="{etincelle}"/></g>'
            f'<g transform="translate(37.79 38) scale(0.66)">'
            f'<path d="{LAMBDA}" fill="{fond}" stroke="{fond}" stroke-width="13.64" stroke-linejoin="round"/>'
            f'<path d="{LAMBDA}" fill="{a}"/></g></svg>\n')


def svg(inner, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" role="img" '
            f'aria-label="{label}">{inner}</svg>\n')


OUT.mkdir(parents=True, exist_ok=True)
fichiers = {
    'sillage-analytix-logo-nuit.svg': svg(logo('#1E1B4B', '#7C3AED', '#1E1B4B'), 'Sillage-Analytix'),
    'sillage-analytix-logo-inverse.svg': svg(logo('#FFFFFF', '#A78BFA', '#C7D2FE'), 'Sillage-Analytix'),
    'sillage-analytix-logo-indigo.svg': svg(logo('#FFFFFF', '#C4B5FD', '#E0E7FF'), 'Sillage-Analytix'),
    'sillage-analytix-icone.svg': icone('#1E1B4B', '#A78BFA'),
    'sillage-analytix-icone-indigo.svg': icone('#4F46E5', '#C4B5FD'),
    # symbole a coller dans le sprite des pages : couleurs pilotees par CSS
    # (currentColor = encre, --wm-acc = I, A et etincelle, --wm-sub = ANALYTIX)
    'symbole-logo.svg.txt': (f'<symbol id="wordmark" viewBox="{VB}">'
                             + logo('currentColor', 'var(--wm-acc,#7C3AED)', 'var(--wm-sub,currentColor)')
                             + '</symbol>\n'),
}
for nom, contenu in fichiers.items():
    (OUT / nom).write_text(contenu, encoding='utf8')
    print(f'{nom:38s} {len(contenu.encode()):6d} octets')
