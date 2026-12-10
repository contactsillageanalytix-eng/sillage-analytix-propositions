#!/usr/bin/env python3
"""Genere proposition-4-cap.html a partir de proposition-2-nuit-cinematique.html.

Proposition 4 · Cap : un debut plus simple. Plus de video, plus d'intro epinglee sur quatre ecrans :
la page s'ouvre directement sur le heros, sous un ciel de nuit fixe. L'etincelle du logo y est
l'etoile qui donne le cap. Au defilement, le ciel tourne autour d'elle comme une pose longue
(filés d'etoiles), un petit voilier file vers son reflet, puis l'etoile eclate en nuage de points :
le reste du site garde la scene de particules de P2.

Le ciel est anime par le defilement en CSS seul (animation-timeline: scroll()), sur le fil du
compositeur. Sans cette fonction, un repli rejoue les memes animations a la main.

Usage : python3 outils/p4-depuis-p2.py   (depuis la racine du depot)

Version claire : python3 outils/p4-depuis-p2.py --clair
  part de proposition-3-eclaircie.html (P2 en theme clair, a regenerer d'abord avec p3-depuis-p2.py)
  et ecrit proposition-4-cap-clair.html : meme page, ciel de jour dessine a l'encre (carte celeste
  sur papier Violet clair), particules en encre comme sur P3.
"""
import re
import sys
from pathlib import Path

CLAIR = '--clair' in sys.argv
SRC = Path('proposition-3-eclaircie.html' if CLAIR else 'proposition-2-nuit-cinematique.html')
OUT = Path('proposition-4-cap-clair.html' if CLAIR else 'proposition-4-cap.html')
s = SRC.read_text(encoding='utf8')
n_rep = 0


def rep(a, b, n=1):
    global s, n_rep
    c = s.count(a)
    if c != n:
        sys.exit(f'attendu {n}, trouve {c} : {a[:90]!r}')
    s = s.replace(a, b)
    n_rep += 1


def cut(start, end, by=''):
    """Remplace le bloc qui va de start (inclus) jusqu'a end (inclus)."""
    global s, n_rep
    i = s.find(start)
    j = s.find(end, i)
    if i < 0 or j < 0 or s.count(start) != 1:
        sys.exit(f'bloc introuvable : {start[:70]!r}')
    s = s[:i] + by + s[j + len(end):]
    n_rep += 1


ETINCELLE = 'M0 -50 C6 -6 6 -6 50 0 C6 6 6 6 0 50 C-6 6 -6 6 -50 0 C-6 -6 -6 -6 0 -50 Z'

CSS_CAP = r'''
/* PROPOSITION 4 · Cap : ciel de nuit fixe derriere le heros, sans video.
   --px / --py : position de l'etincelle (l'etoile du cap), centre de rotation du ciel.
   --sea : hauteur de la mer sous l'horizon, posee juste au-dessus du bandeau et de la navigation. */
:root{--px:80%;--py:24%;--sea:clamp(64px,10vh,100px)}
.sky{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden;contain:strict;
  background:radial-gradient(40% 36% at var(--px) var(--py),rgba(124,58,237,.30),rgba(79,70,229,.10) 45%,transparent 72%),
    linear-gradient(180deg,#05041a 0%,#0d0b2a 45%,#1a1747 100%)}
/* la voute : etoiles et filés dans une couche plus grande que l'ecran, qui tourne autour de l'etincelle */
.sky-turn{position:absolute;left:-40%;top:-40%;width:180%;height:180%;will-change:transform;
  transform-origin:calc((var(--px) + 40%) / 1.8) calc((var(--py) + 40%) / 1.8)}
.sky-turn>svg{position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible}
.sky-stars{animation:skyFade 1.8s var(--ease) both}
.sky-trails{opacity:0}
.spk{position:absolute;width:var(--w);height:var(--w);margin:calc(var(--w) / -2) 0 0 calc(var(--w) / -2);color:#E9E4FF;opacity:.15;animation:spk 4.2s ease-in-out var(--d) infinite}
.spk svg{display:block;width:100%;height:100%;transform:rotate(45deg)}
@keyframes spk{0%,100%{opacity:.15;transform:scale(.6)}50%{opacity:.9;transform:scale(1)}}
@keyframes skyFade{from{opacity:0}}
/* scene active : la scene de particules, au-dessus, prend le relais du fond (le ciel n'a plus a s'effacer) */
.sky:has(+ .scene-canvas.ready){animation:none!important}
.sky.off{visibility:hidden}
/* au pied du heros : la mer, l'horizon, le reflet de l'etoile et le voilier (ils partent avec le heros) */
.hz{position:absolute;left:0;right:0;bottom:0;height:var(--sea);pointer-events:none}
.hero-inner,.hero .cue{position:relative;z-index:1}
.hero .cue{position:absolute;bottom:10px}
.sky-sea{position:absolute;inset:0;background:linear-gradient(180deg,#1b1848 0%,#0c0a25 45%,#0a0920 100%)}
.sky-sea::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(180deg,rgba(169,139,242,.07) 0 1px,transparent 1px 9px);
  -webkit-mask-image:linear-gradient(180deg,#000,transparent 85%);mask-image:linear-gradient(180deg,#000,transparent 85%)}
.sky-glint{position:absolute;left:var(--px);top:2px;width:54px;height:80%;margin-left:-27px;transform-origin:50% 0;
  background:repeating-linear-gradient(180deg,rgba(226,218,255,.9) 0 2px,transparent 2px 8px);
  -webkit-mask-image:radial-gradient(50% 100% at 50% 0,#000 25%,transparent 100%);mask-image:radial-gradient(50% 100% at 50% 0,#000 25%,transparent 100%);
  animation:glint 3.4s ease-in-out infinite}
@keyframes glint{0%,100%{opacity:.75;transform:scaleX(1)}40%{opacity:.45;transform:scaleX(.55)}70%{opacity:.85;transform:scaleX(1.2)}}
.sky-line{position:absolute;left:0;right:0;top:0;height:1px;margin-top:-1px;transform-origin:var(--px) 50%;
  background:linear-gradient(90deg,transparent,rgba(199,210,254,.3) 16%,rgba(240,236,255,.95) var(--px),rgba(199,210,254,.28) 97%,transparent);
  box-shadow:0 0 16px 1px rgba(169,139,242,.4);animation:lineIn 1.5s var(--ease) .1s both}
@keyframes lineIn{from{opacity:0;transform:scaleX(0)}}
/* le voilier : il file vers le reflet de l'etoile quand on descend */
.sky-boat{position:absolute;left:11%;top:0;width:var(--bw);height:calc(var(--bw) * .8);margin-top:calc(var(--bw) * -.667);--bw:clamp(54px,5vw,80px)}
.sky-bob{position:absolute;inset:0;transform-origin:50% 83%;animation:bob 5.2s ease-in-out infinite,boatIn 1.4s var(--ease) .7s both}
.sky-bob svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.sky-wake{position:absolute;right:62%;top:83%;width:260%;height:1.5px;border-radius:2px;transform-origin:100% 50%;
  background:linear-gradient(90deg,transparent,rgba(199,210,254,.55))}
.sky-wake+.sky-wake{transform:rotate(-5deg);opacity:.55}
@keyframes bob{0%,100%{transform:translateY(0) rotate(0)}30%{transform:translateY(-1.5px) rotate(-1.4deg)}65%{transform:translateY(1px) rotate(1.1deg)}}
@keyframes boatIn{from{opacity:0}}
/* l'etincelle : halo, croix de lumiere, etoile a quatre branches du logo */
.sky-pole{position:absolute;left:var(--px);top:var(--py);width:0;height:0}
.sky-star{position:absolute;--s:clamp(58px,6.2vw,96px);width:var(--s);height:var(--s);left:calc(var(--s) / -2);top:calc(var(--s) / -2);animation:starIn 1.4s var(--ease) .25s both}
.sky-star svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;transform:rotate(45deg);animation:twinkle 5.6s ease-in-out infinite;filter:drop-shadow(0 0 10px rgba(226,218,255,.8))}
.sky-halo{position:absolute;inset:-130%;border-radius:50%;background:radial-gradient(closest-side,rgba(226,218,255,.5),rgba(167,139,250,.2) 34%,rgba(124,58,237,.06) 64%,transparent);animation:halo 3.8s ease-in-out infinite}
.sky-flare,.sky-flare::after{position:absolute;left:50%;top:50%;width:1000%;height:1px;margin:-.5px 0 0 -500%;
  background:linear-gradient(90deg,transparent,rgba(226,218,255,.18) 30%,rgba(255,255,255,.85) 50%,rgba(226,218,255,.18) 70%,transparent)}
.sky-flare::after{content:"";width:60%;margin-left:-30%;transform:rotate(90deg)}
@keyframes starIn{from{opacity:0;transform:scale(.2) rotate(-70deg)}}
@keyframes twinkle{0%,100%{transform:rotate(45deg) scale(1)}30%{transform:rotate(41deg) scale(.86)}62%{transform:rotate(48deg) scale(1.06)}}
@keyframes halo{0%,100%{opacity:.75}50%{opacity:1}}

/* defilement : le ciel tourne (-14 degres), les filés apparaissent, l'etoile eclate, le ciel s'efface.
   Une seule plage pour tout (0 a 90vh de defilement) : les etapes sont dans les images cles. */
@keyframes skyTurn{to{transform:rotate(-14deg)}}
@keyframes skyTrails{0%{opacity:0}70%,100%{opacity:1}}
@keyframes skyOut{0%,22%{opacity:1}80%,100%{opacity:0}}
@keyframes poleBurst{0%,3%{transform:none;opacity:1}30%,100%{transform:scale(2.4);opacity:0}}
@keyframes boatSail{to{transform:translateX(26vw)}}
@supports (animation-timeline:scroll()){
  html:not(.sky-scrub) .sky{animation:skyOut linear both;animation-timeline:scroll(root);animation-range:0 90vh}
  html:not(.sky-scrub) .sky-turn{animation:skyTurn linear both;animation-timeline:scroll(root);animation-range:0 90vh}
  html:not(.sky-scrub) .sky-trails{animation:skyTrails linear both;animation-timeline:scroll(root);animation-range:0 90vh}
  html:not(.sky-scrub) .sky-pole{animation:poleBurst linear both;animation-timeline:scroll(root);animation-range:0 90vh}
  html:not(.sky-scrub) .sky-boat{animation:boatSail linear both;animation-timeline:scroll(root);animation-range:0 90vh}
}
/* repli : memes images cles, avancees a la main (--p de 0 a 1, ecrit par le script) */
html.sky-scrub .sky{animation:skyOut 1s linear both paused;animation-delay:calc(var(--p,0) * -1s)}
html.sky-scrub .sky-turn{animation:skyTurn 1s linear both paused;animation-delay:calc(var(--p,0) * -1s)}
html.sky-scrub .sky-trails{animation:skyTrails 1s linear both paused;animation-delay:calc(var(--p,0) * -1s)}
html.sky-scrub .sky-pole{animation:poleBurst 1s linear both paused;animation-delay:calc(var(--p,0) * -1s)}
html.sky-scrub .sky-boat{animation:boatSail 1s linear both paused;animation-delay:calc(var(--p,0) * -1s)}
/* menu du site fixe des l'arrivee : transparent sur le ciel, voile des qu'on defile.
   Dans le code, il passe avant le heros (etape 8 plus bas). */
.nav{position:fixed;left:0;right:0;top:0;background:none;-webkit-backdrop-filter:none;backdrop-filter:none}
.nav.solid{background:none}
.nav::before{content:"";position:absolute;inset:0;z-index:-1;background:rgba(18,16,45,.78);-webkit-backdrop-filter:blur(14px) saturate(1.2);backdrop-filter:blur(14px) saturate(1.2);opacity:0;transition:opacity .35s var(--ease)}
.nav.solid::before{opacity:1}
.hero{min-height:calc(100vh - 34px);min-height:calc(100svh - 34px);padding-top:calc(72px + clamp(12px,2vw,28px))}

@media(max-width:760px){
  :root{--px:82%;--py:106px;--sea:64px}
  .hero{padding-top:146px;padding-bottom:124px}
  .sky-boat{left:7%}
}
/* mouvement reduit : ciel immobile, seul le fondu vers la suite du site reste */
@media(prefers-reduced-motion:reduce){
  .sky-turn,.sky-trails,.sky-pole,.sky-boat{animation:none!important}
  .sky-stars,.spk,.sky-glint,.sky-line,.sky-bob,.sky-star,.sky-star svg,.sky-halo{animation:none}
  .nav::before{transition:none}
}
'''

SKY = f'''<div class="sky" id="sky" aria-hidden="true">
  <div class="sky-turn" id="skyTurn"><svg class="sky-stars" id="skyStars"></svg><svg class="sky-trails" id="skyTrails"></svg></div>
  <div class="sky-pole"><div class="sky-star"><i class="sky-halo"></i><i class="sky-flare"></i><svg viewBox="-50 -50 100 100">
    <defs><radialGradient id="poleG"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#ECE8FF"/><stop offset="1" stop-color="#A78BFA"/></radialGradient></defs>
    <path d="{ETINCELLE}" fill="url(#poleG)"/></svg></div></div>
</div>'''

HZ = '''<div class="hz" aria-hidden="true">
    <div class="sky-sea"><i class="sky-glint"></i></div>
    <i class="sky-line"></i>
    <div class="sky-boat"><div class="sky-bob"><i class="sky-wake"></i><i class="sky-wake"></i><svg viewBox="0 0 120 96">
      <defs><linearGradient id="sailA" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6d5fd6"/><stop offset="1" stop-color="#d9d2ff"/></linearGradient></defs>
      <path d="M58 6 L58 70 L20 70 Z" fill="url(#sailA)"/><path d="M63 12 L98 68 L63 68 Z" fill="#eeeaff" opacity=".92"/>
      <path d="M59.6 4 h2.4 v68 h-2.4 Z" fill="#e6e0ff"/>
      <path d="M10 72 L112 72 L100 80 L22 80 Z" fill="#0b0a22" stroke="#c4b5fd" stroke-opacity=".8" stroke-width="1.4"/>
    </svg></div></div>
  </div>'''

JS_CAP = r'''<script>
/* Proposition 4 · Cap : le ciel du debut et le passage au nuage de points.
   1. Les etoiles et leurs filés sont tires une fois pour la taille de l'ecran (graine fixe).
   2. Le ciel s'anime au defilement en CSS ; sinon (repli) on avance les memes animations ici.
   3. Quand on commence a descendre, l'etincelle eclate : la scene de particules part de sa position
      (SA.introPhase, SA.fireAt, SA.introProgress, lus par la scene Three.js). */
{
const SA = window.SA = window.SA || {};
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = s => document.querySelector(s);
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const sky = $('#sky'), pole = $('.sky-pole'), turn = $('#skyTurn'), svgS = $('#skyStars'), svgT = $('#skyTrails');
const rng = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const COLS = ['#F5F3FF', '#F5F3FF', '#E0E7FF', '#C7D2FE', '#A78BFA'], AK = 1;
const SPK = [[.14, .2, 12], [.37, .09, 9], [.6, .34, 11], [.93, .58, 10], [.05, .5, 9]];

let built = '';
function buildSky(){
  const W = innerWidth, H = innerHeight, key = W + 'x' + Math.round(H / 90);
  if (key === built) return; built = key;
  const LW = W * 1.8, LH = H * 1.8, r = pole.getBoundingClientRect();
  const cx = r.left + .4 * W, cy = r.top + .4 * H, rnd = rng(20261210);
  const n = Math.round(LW * LH / (W < 760 ? 5200 : 7600)), D = .45;
  let st = '', tr = '';
  for (let i = 0; i < n; i++) {
    const x = rnd() * LW, y = rnd() * LH, b = Math.pow(rnd(), 2.4);
    const rad = .35 + b * 1.3 + (rnd() < .015 ? .9 : 0), a = (.2 + .8 * Math.pow(rnd(), 1.3) * (.45 + .55 * b)) * AK;
    const c = COLS[Math.floor(rnd() * COLS.length)];
    st += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rad.toFixed(2)}" fill="${c}" fill-opacity="${a.toFixed(2)}"/>`;
    const dx = x - cx, dy = y - cy, rho = Math.hypot(dx, dy), phi = Math.atan2(dy, dx);
    if (rho > 40) tr += `<path d="M${x.toFixed(1)} ${y.toFixed(1)}A${rho.toFixed(1)} ${rho.toFixed(1)} 0 0 1 ${(cx + rho * Math.cos(phi + D)).toFixed(1)} ${(cy + rho * Math.sin(phi + D)).toFixed(1)}" stroke="${c}" stroke-opacity="${(a * .5).toFixed(2)}" stroke-width="${(rad * 1.2).toFixed(2)}"/>`;
  }
  const vb = `0 0 ${LW.toFixed(0)} ${LH.toFixed(0)}`;
  svgS.setAttribute('viewBox', vb); svgT.setAttribute('viewBox', vb);
  svgS.innerHTML = st; svgT.innerHTML = `<g fill="none" stroke-linecap="round">${tr}</g>`;
  turn.querySelectorAll('.spk').forEach(e => e.remove());
  SPK.forEach(([fx, fy, w], i) => {
    const e = document.createElement('i'); e.className = 'spk';
    e.style.cssText = `left:${((fx + .4) / 1.8 * 100).toFixed(2)}%;top:${((fy + .4) / 1.8 * 100).toFixed(2)}%;--w:${w}px;--d:${(-i * .9).toFixed(1)}s`;
    e.innerHTML = '<svg viewBox="-50 -50 100 100"><use href="#spk"/></svg>'; turn.append(e);
  });
}
buildSky();
let rz = 0; addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(buildSky, 160); });

/* repli sans animation liee au defilement en CSS */
const scrub = !(window.CSS && CSS.supports('animation-timeline: scroll()'));
if (scrub) document.documentElement.classList.add('sky-scrub');

/* passage au nuage de points : meme plage que le CSS (0 a 90 % de la hauteur d'ecran) */
SA.introPhase = RM ? 'done' : 'hold';
let lastP = -1;
SA.introTick = () => {
  const p = clamp(scrollY / (innerHeight * .9), 0, 1);
  if (p !== lastP && document.documentElement.classList.contains('sky-scrub')) sky.style.setProperty('--p', p.toFixed(4));
  lastP = p;
  /* fond de la scene : meme rythme que l'effacement du ciel (22 a 80 % de la plage) */
  SA.bgAlpha = clamp((p - .22) / .58, 0, 1);
  sky.classList.toggle('off', p >= .999 && !!document.querySelector('.scene-canvas.ready'));
  if (RM) return;
  if (p < .004) { SA.introPhase = 'hold'; return; }
  if (SA.introPhase !== 'fire') {
    const b = pole.getBoundingClientRect();
    SA.fireAt = { x: b.left, y: b.top }; SA.fireBoat = null; SA.introPhase = 'fire';
  }
  SA.introProgress = smooth(.03, .72, p);
  SA.sceneOpacity = 1;
};
SA.introTick();
}
</script>
'''

CSS_CLAIR = r'''
/* VERSION CLAIRE · Cap de jour : le meme ciel, dessine a l'encre sur papier Violet clair.
   Les etoiles sont des points d'encre, l'etoile du cap une etincelle Violet, la mer et le voilier en Indigo. */
.sky{background:radial-gradient(40% 36% at var(--px) var(--py),rgba(124,58,237,.16),rgba(79,70,229,.06) 45%,transparent 72%),
    linear-gradient(180deg,#FFFFFF 0%,#F5F3FF 50%,#EEF2FF 100%)}
.spk{color:var(--violet)}
.sky-star svg{filter:drop-shadow(0 0 8px rgba(124,58,237,.45))}
.sky-halo{background:radial-gradient(closest-side,rgba(124,58,237,.24),rgba(79,70,229,.1) 38%,rgba(124,58,237,.03) 64%,transparent)}
.sky-flare,.sky-flare::after{background:linear-gradient(90deg,transparent,rgba(79,70,229,.12) 30%,rgba(79,70,229,.6) 50%,rgba(79,70,229,.12) 70%,transparent)}
.sky-sea{background:linear-gradient(180deg,#E0E7FF 0%,#EEF2FF 55%,#F5F3FF 100%)}
.sky-sea::before{background:repeating-linear-gradient(180deg,rgba(79,70,229,.12) 0 1px,transparent 1px 9px)}
.sky-glint{background:repeating-linear-gradient(180deg,rgba(79,70,229,.6) 0 2px,transparent 2px 8px)}
.sky-line{background:linear-gradient(90deg,transparent,rgba(79,70,229,.35) 16%,rgba(124,58,237,.95) var(--px),rgba(79,70,229,.3) 97%,transparent);box-shadow:0 0 12px 1px rgba(124,58,237,.25)}
.sky-wake{background:linear-gradient(90deg,transparent,rgba(79,70,229,.6))}
/* menu : transparent sur le ciel, voile clair des qu'on defile, comme la version sombre */
.nav,.nav.solid{background:none}
.nav::before{background:rgba(255,255,255,.86)}
/* heros : un voile blanc doux sous le texte, pour lire au-dessus des etoiles */
.hero{background:radial-gradient(52% 44% at 50% 46%,rgba(255,255,255,.6) 0%,rgba(255,255,255,.2) 60%,transparent 80%)}
'''

if CLAIR:
    def sw(t, a, b):
        assert t.count(a) == 1, a[:60]
        return t.replace(a, b)
    SKY = sw(SKY, '<stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#ECE8FF"/><stop offset="1" stop-color="#A78BFA"/>',
             '<stop offset="0" stop-color="#A78BFA"/><stop offset=".4" stop-color="#7C3AED"/><stop offset="1" stop-color="#4F46E5"/>')
    HZ = sw(HZ, '<stop offset="0" stop-color="#6d5fd6"/><stop offset="1" stop-color="#d9d2ff"/>', '<stop offset="0" stop-color="#4F46E5"/><stop offset="1" stop-color="#A78BFA"/>')
    HZ = sw(HZ, 'fill="#eeeaff" opacity=".92"', 'fill="#7C3AED" opacity=".85"')
    HZ = sw(HZ, 'fill="#e6e0ff"', 'fill="#1E1B4B"')
    HZ = sw(HZ, 'fill="#0b0a22" stroke="#c4b5fd"', 'fill="#1E1B4B" stroke="#4F46E5"')
    JS_CAP = sw(JS_CAP, "const COLS = ['#F5F3FF', '#F5F3FF', '#E0E7FF', '#C7D2FE', '#A78BFA'], AK = 1;",
                "const COLS = ['#1E1B4B', '#4F46E5', '#4F46E5', '#7C3AED', '#6B7280'], AK = .9;")

# 1. en-tete : plus d'image de tempete a precharger
cut('<link rel="preload" as="image" type="image/avif" imagesrcset="assets/storm-' + ('eclaircie' if CLAIR else 'indigo') + '-poster-960.avif', 'fetchpriority="high">\n')
# 2. styles : intro et bateau de P2 retires, ciel du cap ajoute
cut('/* intro : tempete etalonnee indigo */', '.istage{display:none}.nav{opacity:1;pointer-events:auto}}\n', CSS_CAP)
cut('/* le bateau de la video, a la poupe du sillage de particules */', '.pboat .bow{animation:none}}\n')
# 3. sprite : l'etincelle seule, pour les petites etoiles qui scintillent
rep('    <symbol id="arr" viewBox="0 0 16 16">', f'    <symbol id="spk" viewBox="-50 -50 100 100"><path d="{ETINCELLE}" fill="currentColor"/></symbol>\n    <symbol id="arr" viewBox="0 0 16 16">')
# 4. balisage : le ciel remplace le bateau de P2, l'intro epinglee disparait, le heros ouvre la page
cut('<canvas class="scene-canvas" aria-hidden="true"></canvas>\n<div class="pboat" aria-hidden="true">', '<i></i></div>\n',
    SKY + '\n<canvas class="scene-canvas" aria-hidden="true"></canvas>\n')
rep('<section id="intro" data-pin aria-label="Introduction animée">\n <div class="ipin">\n', '')
cut('  <div class="istage" id="istage">', '</div>\n  </div>\n </div>\n</section>\n')
rep('<section class="hero" id="top" data-k="0 0.7 0.3 0 0.5 1 1">', '<section class="hero" id="top" aria-labelledby="h1" data-k="1 0.9 0.35 0.25 0.2 1.05 1">\n  ' + HZ)
# 5. scripts : la tempete et son intro remplacees par le ciel du cap
cut('<script>\n/* StormFX', '</script>\n', JS_CAP)
# 6. particules : l'eclatement part de l'etoile (dans P2, il etait reserve au mode sans bateau)
rep('  if (uWakeMode < 0.5) p = mix(uIntroFrom + aCloud * 0.02, p, introT);', '  p = mix(uIntroFrom + aCloud * 0.02, p, introT);')
rep('  a *= mix(uWakeMode > 0.5 ? 0.08 : 0.25, 1.0, introT) * uDim;', '  a *= (mix(0.6, 1.0, introT) + 1.6 * introT * (1.0 - introT)) * uDim;')
# pendant le vol, les points blanchissent un peu : l'eclat se lit comme une gerbe de lumiere
rep('  vGlow = ring * waveAmt + push + foam * (1.0 - t1);', '  vGlow = ring * waveAmt + push + foam * (1.0 - t1) + 2.4 * introT * (1.0 - introT);')
# 7. la scene passe au-dessus du ciel : son fond (uBgA) ne s'opacifie qu'a la fin du passage,
#    les particules s'ajoutent a la lumiere du ciel (alpha premultiplie)
rep("new THREE.WebGLRenderer({ canvas, antialias:false, alpha:false, powerPreference:'high-performance' })",
    "new THREE.WebGLRenderer({ canvas, antialias:false, alpha:true, powerPreference:'high-performance' })")
if CLAIR:
    rep('    uGrain:{value:CONFIG.grain}, uVignette:{value:CONFIG.vignette}, uAberration:{value:CONFIG.aberration}, uLight:{value:CONFIG.light ? 1 : 0},\n  },',
        '    uGrain:{value:CONFIG.grain}, uVignette:{value:CONFIG.vignette}, uAberration:{value:CONFIG.aberration}, uLight:{value:CONFIG.light ? 1 : 0}, uBgA:{value:1},\n  },')
else:
    rep('    uGrain:{value:CONFIG.grain}, uVignette:{value:CONFIG.vignette}, uAberration:{value:CONFIG.aberration},\n  },',
        '    uGrain:{value:CONFIG.grain}, uVignette:{value:CONFIG.vignette}, uAberration:{value:CONFIG.aberration}, uBgA:{value:1},\n  },')
rep('uniform float uGrain; uniform float uVignette; uniform float uAberration;', 'uniform float uGrain; uniform float uVignette; uniform float uAberration; uniform float uBgA;')
if CLAIR:
    # encre sur un canevas transparent : la transmission T assombrit le ciel CSS dessous (alpha = 1 - T moyen),
    # la teinte de l'encre passe par la couleur (fond suppose proche du ciel clair) ; le fond de la scene arrive avec uBgA
    rep('      vec3 col = uLight > 0.5 ? bg * exp(-scene * 1.35) : bg + scene;',
        '      vec3 T = exp(-scene * 1.35); float Tm = (T.r + T.g + T.b) / 3.0;\n'
        '      vec3 col = uLight > 0.5 ? bg * uBgA * T + bg * (1.0 - uBgA) * (T - Tm) : bg * uBgA + scene;\n'
        '      float A = uLight > 0.5 ? 1.0 - (1.0 - uBgA) * Tm : uBgA;')
    rep('      col += (hash(vUv * uRes + fract(uTime) * 100.0) - 0.5) * uGrain;\n      gl_FragColor = vec4(col, 1.0);',
        '      col += (hash(vUv * uRes + fract(uTime) * 100.0) - 0.5) * uGrain * uBgA;\n      gl_FragColor = vec4(max(col, 0.0), A);')
else:
    rep('      vec3 col = bg + scene;', '      vec3 col = bg * uBgA + scene;')
    rep('      col += (hash(vUv * uRes + fract(uTime) * 100.0) - 0.5) * uGrain;\n      gl_FragColor = vec4(col, 1.0);',
        '      col += (hash(vUv * uRes + fract(uTime) * 100.0) - 0.5) * uGrain * uBgA;\n      gl_FragColor = vec4(max(col, 0.0), uBgA);')
rep('  finalPass.uniforms.uTime.value = time;', '  finalPass.uniforms.uTime.value = time;\n  finalPass.uniforms.uBgA.value = SA.bgAlpha == null ? 1 : SA.bgAlpha;')

# 8. le menu (et sa version mobile) passe avant le heros dans le code, valide par ecrit le 10/12/2026 :
#    il est fixe en haut de l'ecran, on le lit donc en premier, au clavier comme au lecteur d'ecran
i, j = s.index('<header class="nav" id="nav">'), s.index('<main id="main">')
assert s.count('<header class="nav" id="nav">') == 1 and i < j and s[i:j].rstrip().endswith('</div>')
MENU = s[i:j]
s = s[:i] + s[j:]
rep('<div class="page">\n<section class="hero" id="top"', '<div class="page">\n' + MENU + '<section class="hero" id="top"')

# 9. version claire : le ciel de jour, place apres le bloc Eclaircie de P3 pour passer devant
if CLAIR:
    rep('\n</style>', '\n' + CSS_CLAIR + '</style>')

OUT.write_text(s, encoding='utf8')
print(f'{OUT} genere : {n_rep} modifications')
