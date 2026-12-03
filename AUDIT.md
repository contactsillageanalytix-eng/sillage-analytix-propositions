# Audit visuel · Sillage-Analytix · propositions 2 et 3

Date : 3 décembre 2026 · Branche `refonte-aspect` · Périmètre : `proposition-2-nuit-cinematique.html` (P2) et `proposition-3-eclaircie.html` (P3).

## Méthode et limites

- Captures Playwright à 375, 768, 1280 et 1440 px, à chaque étape de l'intro puis à chaque section : `audit/captures/<page>/<largeur>/`. Vue d'ensemble : `audit/captures/planche-*.jpg`. Version calme (`prefers-reduced-motion`) en pleine page : `audit/captures/<page>/calme-*.webp`. Mesures responsive : `audit/captures/controles.json`.
- Lighthouse 12, mobile et desktop : `audit/lighthouse/*.report.html`.
- axe-core 4 (WCAG 2.1 AA) et parcours clavier de 60 tabulations : `audit/a11y.json`.
- Scripts réutilisables pour les étapes suivantes : `outils/` (instantané du contenu, comparaison, captures, accessibilité, serveur local).
- **Limite 1** : le proxy de ce conteneur bloque unpkg.com. Three.js 0.143 et Lenis 1.3.23 ont été installés depuis npm et servis en local pendant les tests. Le comportement est identique, seul le temps réseau vers le CDN n'est pas mesuré.
- **Limite 2** : le conteneur n'a pas de carte graphique, donc le WebGL tourne en rendu logiciel. Le temps de blocage (TBT) et le travail du processeur sont gonflés, et la fluidité en images par seconde n'est pas mesurable ici. Les ordres de grandeur restent valables : un téléphone Android milieu de gamme souffrira aussi.

## Scores Lighthouse (état actuel)

| Page | Mode | Perf. | Access. | Bonnes pratiques | SEO | LCP | TBT | CLS | Poids |
|---|---|---|---|---|---|---|---|---|---|
| P2 | mobile | **49** | 97 | 100 | 100 | **3,2 s** | 10,9 s | 0 | 1,6 Mo |
| P2 | desktop | **61** | 97 | 100 | 100 | 0,8 s | 0,9 s | 0,02 | 3,0 Mo |
| P3 | mobile | **48** | 97 | 100 | 100 | **3,4 s** | 28,6 s | 0 | 1,7 Mo |
| P3 | desktop | 89 | **93** | 100 | 100 | 0,8 s | 0 s | 0 | 1,7 Mo |

Budget demandé : performance et accessibilité à 90 minimum, LCP sous 2,5 s, CLS sous 0,1. Aujourd'hui, **aucune des deux pages ne respecte le budget mobile.**

---

## Critique

**C1 · Performance mobile très en dessous du budget** · P2 et P3 · `audit/lighthouse/*-mobile.report.html`
Problème : performance à 48-49, LCP entre 3,2 et 3,4 s, et tout le JS (75 Ko pour P2) s'exécute au chargement, avec WebGL, vidéo et Lenis démarrés tout de suite.
Correction : afficher d'abord une image fixe légère (poster en AVIF, qui devient l'élément LCP). Charger la vidéo et le WebGL seulement après le premier affichage, et sur mobile seulement à la demande ou en version allégée. Héberger les bibliothèques avec le site. Limiter la densité de pixels du canvas à 1,25 sur mobile.

**C2 · Le site est caché derrière une intro de 3 à 4 écrans** · P2 et P3 · `…/375/00-arrivee` à `04-intro-100`, `…/1440/03-intro-85`
Problème : l'intro est épinglée sur 380vh (P2) ou 300vh (P3). Un dirigeant doit défiler 3 à 4 écrans avant de voir l'offre et le bouton. Dans P3, les deux derniers écrans de l'intro sont **entièrement crème et vides** (`proposition-3-eclaircie/1440/03-intro-85.webp`, `04-intro-100.webp`).
Correction : l'animation devient le fond du héros, sur un seul écran et sans épinglage. Titre, sous-titre et bouton sont lisibles dès la première seconde. Le bouton « Passer » n'est alors plus nécessaire.

**C3 · Appel à l'action hors écran à 1440 × 900 (P3)** · `proposition-3-eclaircie/1440/05-top.webp`
Problème : le titre en serif occupe toute la hauteur visible. Le paragraphe et le bouton « Réserver mon point gratuit » sont sous la ligne de flottaison.
Correction : plafonner la taille du titre (environ 64 px sur grand écran, 40 px sur mobile), et placer titre et bouton dans les 600 premiers pixels.

**C4 · Le clavier passe par des éléments invisibles** · P2 et P3 · `audit/a11y.json`
Problème : le menu mobile fermé (`#mm`) est masqué aux lecteurs d'écran avec `aria-hidden`, mais ses 7 liens restent atteignables au clavier, **même sur desktop** (violation axe `aria-hidden-focus`). Pendant l'intro, les boutons du héros reçoivent le focus alors qu'ils sont transparents (opacité 0). Résultat : 44 à 55 tabulations sur 60 tombent sur un élément invisible ou hors écran.
Correction : rendre le menu fermé et le contenu masqué inactifs avec l'attribut `inert`, et ne jamais donner le focus à un élément d'opacité 0.

**C5 · Le diagnostic interactif est illisible sur mobile** · P2 et P3 · `…/375/06-diagnostic.webp`, version calme
Problème : le tableau de réponse en tuiles à volets s'affiche en **8,8 px** à 375 px. Pendant l'animation, il montre des lettres au hasard. En version calme, il apparaît vide (à confirmer en phase 4).
Correction : la réponse s'affiche en vrai texte (14 px minimum). Les tuiles restent un ornement réservé au desktop, avec un équivalent texte toujours présent.

## Important

**I1 · Typographie hors marque et trop dispersée** · P2 et P3
Problème :
- P2 utilise Fraunces et Geist, P3 Instrument Serif et Instrument Sans, alors que la marque prévoit des titres légers et Inter.
- On compte 33 à 37 tailles de texte différentes par page.
- La feuille Google Fonts bloque l'affichage : jusqu'à 2,45 s à gagner sur mobile.
- Toutes ces polices sont sous licence libre (OFL), mais elles sortent de l'identité de marque.
Correction : une seule famille, **Inter en police variable avec son axe de taille optique** (licence OFL). Les gros titres utilisent ses formes « Display » en poids 200 à 300, ce qui est l'équivalent libre le plus proche de SF Pro Display. Le corps reste en Inter 400 et 500. Fichiers woff2 hébergés avec le site, préchargés, en `font-display: swap`. Échelle de 8 tailles. Le détail sera dans DESIGN.md.

**I2 · Couleurs hors palette** · P3 surtout, P2 un peu
Problème : P3 repose sur un doré (`#B46B1E`, utilisé aussi pour l'anneau de focus) et un fond papier (`#F5EFE4`), qui ne sont pas dans la charte. Chaque page contient plus de 25 couleurs codées en dur, en dehors des variables.
Correction : des variables CSS issues uniquement de la palette officielle, plus des transparences de ces couleurs. Plus aucune couleur codée en dur.

**I3 · Contrastes insuffisants** · P3 desktop (`.lang` « EN » et l'indication « Faites défiler » : 3,36:1)
Problème : certaines associations de la palette officielle échouent en AA pour le texte courant :

| Texte | Fond | Contraste | Verdict |
|---|---|---|---|
| Vert 059669 | blanc | 3,77 | échoue (texte courant) |
| Orange D97706 | blanc | 3,19 | échoue |
| Gris 6B7280 | indigo clair EEF2FF | 4,32 | échoue |
| Gris 6B7280 | nuit 1E1B4B | 3,31 | échoue |
| Indigo 4F46E5 | nuit 1E1B4B | 2,54 | échoue |
| Indigo 4F46E5 | blanc | 6,29 | passe |
| Violet 7C3AED | blanc | 5,70 | passe |

Correction : sans toucher à la palette, fixer des règles d'usage. Vert et orange servent aux icônes, aux bordures et au texte de 18 px et plus. Le gris ne s'utilise que sur blanc. Sur fond nuit, le texte est clair. Tout sera écrit dans DESIGN.md.

**I4 · Cibles tactiles trop petites** · P2 et P3, toutes largeurs · `controles.json`
Problème : 36 à 43 éléments font moins de 44 px. Par exemple les puces du diagnostic (40 px de haut), les liens du menu (41 px), « EN » (33 × 37), le logo (30 px de haut), « Passer » et le lien d'évitement (42 px).
Correction : hauteur minimale de 44 px pour toute zone cliquable, en agrandissant la zone de clic plutôt que le dessin.

**I5 · Tuiles « SILLAGE » coupées par la barre de navigation (P2 mobile)** · `proposition-2-nuit-cinematique/375/04-intro-100.webp`
Correction : marge haute du héros calculée à partir de la hauteur de la barre de navigation.

**I6 · Pied de page illisible sur la vidéo (P3)** · `proposition-3-eclaircie/375/16-footer.webp`
Problème : les liens légaux passent sur le faisceau doré et sur le bateau.
Correction : un fond uni ou un voile sombre sous le texte du pied de page.

**I7 · Composants incohérents** · P2 et P3
Problème : on compte 21 à 22 rayons d'angle différents, 28 à 39 ombres différentes et 15 à 19 `backdrop-filter`, qui coûtent cher sur mobile. Des transitions portent sur `background`, `box-shadow`, `filter` et `width`, alors que seules `transform` et `opacity` sont fluides à 60 images par seconde.
Correction : 4 rayons, 3 ombres, 2 boutons et 1 carte, avec leurs états. Flou réservé à la barre de navigation. Transitions limitées à `transform` et `opacity`.

**I8 · Médias trop lourds** · P2 et P3
Problème :
- Sur un écran mobile de 412 px, la page charge la vidéo de 1600 px (1,1 Mo pour P2, 1,6 Mo pour P3).
- Le poster est en JPEG.
- `boat-indigo.png` n'a pas de dimensions déclarées et n'est pas en WebP.
Correction : vidéo de 960 px au maximum sur mobile, posters en AVIF et WebP, bateau en WebP avec `width` et `height`, vidéo chargée seulement quand elle est utile.

**I9 · Logo redessiné au lieu du fichier officiel**
Problème : le logo de la barre de navigation et le favicon sont un SVG retracé dans le code. Il ressemble au logo, mais ce n'est pas le fichier officiel.
Correction : utiliser le fichier officiel, désormais rangé dans `assets/logo/sillage-analytix-logo-1024.png`. Il faut un **SVG officiel** pour la netteté aux petites tailles (voir la question en fin de document).

**I10 · Sémantique ARIA** · P2 et P3
Problème : `aria-label` est posé sur des `div` sans rôle (`#heroTiles`, `#ctaTiles`). La barre d'action mobile `#mbar` est en dehors de tout repère de page.
Correction : `role="img"` sur les tuiles, et `#mbar` placée dans un élément `aside` ou `nav`.

**I11 · Bibliothèques chargées depuis unpkg**
Problème : si le CDN est lent ou bloqué (c'est le cas ici, et cela arrive sur certains réseaux d'entreprise), les animations ne marchent plus. Three.js 0.143 date de 2022.
Correction : copier `three` et `lenis` dans `vendor/` et les servir avec le site. Évaluer en phase 3 si Lenis vaut son coût : le défilement natif est plus prévisible pour l'accessibilité.

**I12 · Hiérarchie du héros P2 sur mobile** · `proposition-2-nuit-cinematique/375/05-top.webp`
Problème : le paragraphe de 5 lignes est centré et fatigue la lecture. Les tuiles, le titre, le sous-titre en italique et le paragraphe ont un poids visuel trop proche.
Correction : texte aligné à gauche sur mobile, un seul niveau d'accroche avant le bouton.

## Mineur

- **M1** · Plus de 1 850 éléments dans le DOM, surtout à cause des tuiles générées. Les générer seulement à l'écran.
- **M2** · Textes en 11 px (« Faites défiler », étiquettes du tableau) : passer à 12 px minimum.
- **M3** · Speed Index de 8 à 17 s, gonflé par l'animation en continu. Le chiffre baissera quand les animations s'arrêteront hors écran.
- **M4** · JS non minifié dans la page (49 Ko à gagner). Acceptable sans étape de build : on peut en revanche sortir le JS dans un fichier `.js` mis en cache.
- **M5** · Fluidité à vérifier sur un vrai téléphone, pas mesurable dans ce conteneur.

## Ce qui marche déjà

- Aucun débordement horizontal, aux 4 largeurs.
- Aucune erreur dans la console.
- CLS nul.
- Focus toujours stylé quand l'élément est visible.
- Lien d'évitement présent.
- Onglets ARIA corrects.
- Version calme prévue dans les deux pages.
- SEO et bonnes pratiques à 100.

## Pour le chantier contenu (non traité ici)

- Le lien « EN » pointe sur `#` : il n'existe pas de version anglaise.
- Le texte de P2 diffère légèrement de celui de P3 (environ 4 % de mots). Il faudra en choisir une version.
- Pages liées mais absentes : `/mentions-legales`, `/confidentialite`, `/cookies`, `/conditions`. Image de partage `og-image.png` absente. Aucune donnée structurée.
- Le formulaire a encore la clé Web3Forms provisoire (`A_REMPLACER_PAR_VOTRE_CLE_WEB3FORMS`).
- Vidéo GetLayers : vous l'indiquez gratuite. Gardez une trace de sa licence (copie dans `assets/`) avant la mise en ligne.

## Les 5 chantiers qui changeraient le plus le rendu

1. **Le héros d'abord** : message et bouton visibles dès la première seconde, et intro ramenée à un fond animé sur un seul écran (C2, C3, I5, I12).
2. **Animations progressives** : image fixe immédiate, puis vidéo ou WebGL seulement si l'appareil le permet, bibliothèques hébergées avec le site. Objectif : performance mobile à 90 ou plus, LCP sous 2,5 s (C1, I8, I11).
3. **Système de design** : variables de marque, Inter seule, 8 tailles de texte, 4 rayons, 3 ombres, composants avec leurs états (I1, I2, I3, I7).
4. **Clavier et tactile** : `inert` sur tout ce qui est masqué, cibles de 44 px, focus indigo ou violet bien visible sur fond clair comme sur fond sombre (C4, I4, I10).
5. **Diagnostic lisible** : la réponse en vrai texte, les tuiles comme simple ornement (C5).
