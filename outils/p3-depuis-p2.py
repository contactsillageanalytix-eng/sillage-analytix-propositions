# Genere proposition-3-eclaircie.html a partir de proposition-2-nuit-cinematique.html :
# meme structure, memes textes, meme moteur (intro, bateau, sillage, particules, interactions),
# theme clair « Eclaircie » (charte seule) et video etalonnee eclaircie.
# Usage : python3 outils/p3-depuis-p2.py
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / 'proposition-2-nuit-cinematique.html').read_text(encoding='utf-8')
s = src

CSS_ECLAIRCIE = r'''
/* PROPOSITION 3 · Eclaircie : la structure de P2 en theme clair. Fond Violet clair, texte Nuit, accents Indigo et Violet. */
:root{
  --bg:var(--violet-clair);--bg2:#fff;--ink:var(--nuit);--soft:rgba(30,27,75,.76);--faint:rgba(30,27,75,.66);
  --line:rgba(30,27,75,.12);--line2:rgba(30,27,75,.22);
  --lav:var(--violet);--ws:var(--nuit);
  --il:rgba(79,70,229,.08);--il2:rgba(79,70,229,.15);
  --glass:rgba(255,255,255,.8);--glass2:#fff;--panel:rgba(79,70,229,.05);--panel2:rgba(79,70,229,.08);
  --sh-2:0 10px 30px -12px rgba(30,27,75,.22);--sh-3:0 40px 80px -40px rgba(30,27,75,.38);
  --halo:0 0 26px rgba(255,255,255,.9),0 0 2px rgba(255,255,255,.9);
  color-scheme:light
}
body{background:radial-gradient(80% 60% at 50% 40%,#fff,var(--violet-clair)) fixed,var(--bg)}
h1 em,h2 em,h3 em,.def li em,.mm em{color:var(--violet)}
/* logo officiel en version claire (encre Nuit) ; la barre de l'intro, posee sur la video, garde la version sombre */
.brand{--wm-acc:var(--violet);--wm-sub:currentColor;--wm-t1:#A78BFA;--wm-t3:#C4B5FD}
.brand .wm{color:var(--nuit)}
.itop .brand{--wm-acc:#A78BFA;--wm-sub:currentColor;--wm-t1:#C4B5FD;--wm-t3:#C4B5FD}
.itop .brand .wm{color:#fff}
h2,.sub,.hero h1,.slogan,.lead,.def .word,.def li{text-shadow:var(--halo)}
.split{filter:drop-shadow(0 0 16px rgba(255,255,255,.85))}
.slogan{color:var(--indigo)}
/* textes : curseur et trait a l'encre sur fond clair (les phrases de l'intro, sur la video, gardent leur lueur) */
.tw .w::before{box-shadow:0 0 8px rgba(124,58,237,.35)}
.tw em .w::after{box-shadow:0 0 10px rgba(124,58,237,.3)}
.hero{background:radial-gradient(70% 55% at 50% 45%,rgba(255,255,255,.78) 0%,rgba(255,255,255,.3) 60%,transparent 80%)}
.btn-o{background:rgba(255,255,255,.78)}
.btn-o::before{background:var(--il)}
.nav{background:rgba(245,243,255,.72)}
.nav.solid{background:rgba(255,255,255,.88)}
.chip[aria-pressed=true]{background:var(--indigo);border-color:var(--indigo);color:#fff}
.fboard{background:#fff}
/* sillage des mots signature et curseur du tableau : a l'encre violette sur fond clair */
.tiles .hd{background:var(--violet);box-shadow:0 0 0 calc(var(--hd) * .45) rgba(124,58,237,.14),0 0 calc(var(--hd) * 2) rgba(124,58,237,.45)}
.fval .c::before{box-shadow:0 0 8px rgba(124,58,237,.35)}
.ftiles .tiles{text-shadow:var(--halo)}
.kick{color:var(--indigo);background:rgba(255,255,255,.82);padding:5px 12px;border-radius:999px;box-shadow:0 0 0 1px var(--line) inset}
.tab[aria-selected=true]{box-shadow:0 0 0 1px rgba(79,70,229,.45) inset,var(--sh-2)}
.panes{background:rgba(255,255,255,.62)}
.mock,.docp,.file{background:#fff}
.ppl i{border-color:#fff}
.sw{background:rgba(30,27,75,.16)}
.plan{background:rgba(79,70,229,.05)}
.sc .viz{background:rgba(79,70,229,.08)}
.sc.sel .viz{background:linear-gradient(rgba(79,70,229,.08),rgba(79,70,229,.08)),#fff}
.sc.sel::after{box-shadow:0 16px 40px rgba(79,70,229,.3)}
.v-mail i{background:#fff;box-shadow:var(--sh-2)}
.v-type{background:#fff}
.v-play i{background:rgba(30,27,75,.12)}
.v-check i::before{background:rgba(30,27,75,.12)}
@keyframes ck{0%{background:rgba(30,27,75,.12)}20%,90%{background:var(--indigo)}}
.v-files i{background:#fff}
.dz{border-color:rgba(79,70,229,.38)}
.parse li::before{background:rgba(30,27,75,.2)}
.rep .t{background:rgba(30,27,75,.08)}
.tcard.big p{color:rgba(255,255,255,.88)}
.num{background:linear-gradient(180deg,var(--indigo),var(--violet));-webkit-background-clip:text;background-clip:text}
.sect span:hover{color:#fff}
.faq{background:rgba(255,255,255,.84)}
.cbox{background:rgba(255,255,255,.86)}
.wiz{background:var(--violet-clair)}
.copy{background:var(--il);color:var(--indigo)}
.copy:hover{background:var(--il2)}
.wsteps span::before{background:rgba(30,27,75,.12)}
input,textarea{background:#fff}
input:focus,textarea:focus{background:#fff}
.mbar .btn{box-shadow:0 20px 40px -14px rgba(30,27,75,.45)}
.mm{background:rgba(245,243,255,.98)}
/* intro : la tempete eclaircie, plus lumineuse ; le texte blanc garde un voile Nuit leger pour rester lisible */
.istage{background:var(--indigo)}
.ishade{background:linear-gradient(90deg,rgba(30,27,75,.62),rgba(30,27,75,.2) 50%,transparent 70%)}
.beat{text-shadow:0 4px 40px rgba(30,27,75,.55)}
.beat em{color:var(--indigo-clair)}
@media(max-width:760px){.ishade{background:linear-gradient(180deg,rgba(30,27,75,.62),rgba(30,27,75,.16) 55%,transparent)}}
/* bateau sur fond clair : la lanterne et ses reflets passent en encre violette */
.pboat img{filter:drop-shadow(0 6px 10px rgba(30,27,75,.28))}
/* ecran etroit : le bateau passe sous le texte du heros, on l'allege pour la lecture */
@media(max-width:760px){.pboat img{opacity:.45}.pboat i{opacity:.6}}
.pboat i{background:#fff;box-shadow:0 0 5px 2px rgba(124,58,237,.75),0 0 26px 10px rgba(124,58,237,.28)}
@keyframes lamp{50%{box-shadow:0 0 6px 3px rgba(124,58,237,.85),0 0 32px 13px rgba(124,58,237,.34)}}
.pboat .pool{background:radial-gradient(50% 50% at 46% 40%,rgba(124,58,237,.2),rgba(79,70,229,.08) 45%,transparent 72%);mix-blend-mode:multiply}
.pboat .glint{background:linear-gradient(180deg,rgba(79,70,229,.45),rgba(124,58,237,.18) 45%,transparent);mix-blend-mode:multiply}
.pboat .bow{background:radial-gradient(60% 60% at 70% 50%,rgba(79,70,229,.32),rgba(124,58,237,.12) 55%,transparent 75%)}
'''

R = [
    # en-tete : seule difference d'origine entre P2 et P3
    ('<meta name="theme-color" content="#07061a">', '<meta name="theme-color" content="#f5efe4">'),
    # video et image fixe etalonnees eclaircie
    ('assets/storm-indigo-poster-960.avif 960w, assets/storm-indigo-poster-1600.avif 1600w', 'assets/storm-eclaircie-poster-960.avif 960w, assets/storm-eclaircie-poster-1600.avif 1600w', 2),
    ('assets/storm-indigo-poster-960.webp 960w, assets/storm-indigo-poster-1600.webp 1600w', 'assets/storm-eclaircie-poster-960.webp 960w, assets/storm-eclaircie-poster-1600.webp 1600w'),
    ('src="assets/storm-indigo-poster.jpg"', 'src="assets/storm-eclaircie-poster-1600.webp"'),
    ("iv.src = 'assets/storm-indigo-' + (innerWidth < 760 ? (need >= 1200 ? 1600 : 960) : need >= 2600 ? 2888 : need >= 1700 ? 2400 : 1600) + (av1 ? '.webm' : '.mp4');",
     "iv.src = 'assets/storm-eclaircie-' + (need >= 1200 ? 1600 : 960) + (av1 ? '.webm' : '.mp4');"),
    # dessins sur fond clair
    ('stroke="rgba(245,243,255,.42)"', 'stroke="rgba(30,27,75,.32)"'),
    ('fill="rgba(255,255,255,.08)"', 'fill="rgba(79,70,229,.08)"', None),
    # feuille de style : bloc Eclaircie a la fin
    ('\n</style>', CSS_ECLAIRCIE + '</style>'),
    # particules en encre : sur fond clair, elles absorbent la lumiere au lieu d'en ajouter
    ("  bgEdge:'#12102D', bgCenter:'#1E1B4B',\n  colA:'#4F46E5', colB:'#7C3AED', colC:'#A98BF2', logoWhite:'#F5F3FF',",
     "  bgEdge:'#EEF2FF', bgCenter:'#FFFFFF', light:true,\n  colA:'#4F46E5', colB:'#7C3AED', colC:'#A98BF2', logoWhite:'#4F46E5',"),
    ('bloomStrength:0.95, bloomRadius:0.55, bloomThreshold:0.0,', 'bloomStrength:0.45, bloomRadius:0.5, bloomThreshold:0.0,'),
    ('grain:0.035, vignette:0.55, aberration:0.012,', 'grain:0.018, vignette:0.06, aberration:0.006,'),
    # ecran etroit : l'encre des particules passe sous le texte, on l'allege davantage qu'en theme nuit
    ('if (narrow) { x *= 0.15; dim = Math.min(dim, 0.55); }', 'if (narrow) { x *= 0.15; dim = Math.min(dim, 0.38); }'),
    ('uniform vec3 uColA; uniform vec3 uColB; uniform vec3 uColC; uniform vec3 uLogoWhite;\n',
     'uniform vec3 uColA; uniform vec3 uColB; uniform vec3 uColC; uniform vec3 uLogoWhite; uniform float uLight;\n'),
    ('  col = mix(col, vec3(1.0), clamp(vGlow, 0.0, 1.0) * 0.7);\n  gl_FragColor = vec4(col, soft * vAlpha);',
     '  col = mix(col, uLight > 0.5 ? uColA * 0.7 : vec3(1.0), clamp(vGlow, 0.0, 1.0) * 0.7);\n'
     '  /* theme clair : la particule ecrit son absorption (1 - couleur), la passe finale en fait de l encre */\n'
     '  gl_FragColor = vec4(uLight > 0.5 ? 1.0 - col : col, soft * vAlpha);'),
    ('uColC:{value:hexToVec3(CONFIG.colC)}, uLogoWhite:{value:hexToVec3(CONFIG.logoWhite)},',
     'uColC:{value:hexToVec3(CONFIG.colC)}, uLogoWhite:{value:hexToVec3(CONFIG.logoWhite)}, uLight:{value:CONFIG.light ? 1 : 0},'),
    ("uColor:{value:hexToVec3(CONFIG.colC)},\n};",
     "uColor:{value:CONFIG.light ? new THREE.Vector3(1, 1, 1).sub(hexToVec3(CONFIG.colC)).multiplyScalar(0.7) : hexToVec3(CONFIG.colC)},\n};"),
    ('    uGrain:{value:CONFIG.grain}, uVignette:{value:CONFIG.vignette}, uAberration:{value:CONFIG.aberration},\n  },',
     '    uGrain:{value:CONFIG.grain}, uVignette:{value:CONFIG.vignette}, uAberration:{value:CONFIG.aberration}, uLight:{value:CONFIG.light ? 1 : 0},\n  },'),
    ('    uniform vec3 uBgEdge; uniform vec3 uBgCenter; uniform float uGrain; uniform float uVignette; uniform float uAberration;\n',
     '    uniform vec3 uBgEdge; uniform vec3 uBgCenter; uniform float uGrain; uniform float uVignette; uniform float uAberration; uniform float uLight;\n'),
    ('      vec3 col = bg + scene;\n      col *= 1.0 - uVignette * smoothstep(0.2, 0.9, length(c) * 1.4);',
     '      vec3 col = uLight > 0.5 ? bg * exp(-scene * 1.35) : bg + scene;\n      col *= 1.0 - uVignette * smoothstep(0.2, 0.9, length(c) * 1.4);'),
]

miss = []
for item in R:
    a, b = item[0], item[1]
    want = item[2] if len(item) > 2 else 1
    n = s.count(a)
    if (want is not None and n != want) or n == 0:
        miss.append((n, a[:90])); continue
    s = s.replace(a, b)
if miss:
    for m in miss: print('MANQUE', m)
    sys.exit(1)
(ROOT / 'proposition-3-eclaircie.html').write_text(s, encoding='utf-8')
print('proposition-3-eclaircie.html genere :', len(R), 'remplacements')
