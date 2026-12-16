# Système de design · Sillage-Analytix

Version 1 · 3 décembre 2026 · branche `refonte-aspect`
Fichiers sources : `css/tokens.css` (variables), `css/base.css` (base et composants), `js/site.js` (comportements communs).
Maquettes de la section d'accueil : `maquettes/p2-nuit.html`, `maquettes/p3-eclaircie.html`, `maquettes/p4-onde.html`.

## 1. Couleurs et rôles

### Charte (fixe)

| Nom | Valeur | Rôle |
|---|---|---|
| Indigo | `#4F46E5` | Bouton principal, liens actifs, focus sur fond clair, titres d'accent |
| Violet | `#7C3AED` | Accent : mots mis en valeur, survol du bouton (dégradé indigo vers violet) |
| Nuit | `#1E1B4B` | Titres et texte sur fond clair, fonds sombres secondaires |
| Indigo clair | `#EEF2FF` | Halos et fonds de section clairs |
| Violet clair | `#F5F3FF` | Fonds alternés, survol du bouton secondaire, texte sur fond sombre |
| Gris | `#6B7280` | Texte secondaire **sur blanc uniquement** |
| Vert | `#059669` | Succès : icônes, bordures, texte de 18 px et plus |
| Orange | `#D97706` | Alerte : icônes, bordures, texte de 18 px et plus |

### Dérivées autorisées

| Nom | Valeur | Origine | Usage |
|---|---|---|---|
| Lavande | `#A98BF2` | fin du dégradé de l'ancien logo | accent et focus **sur fond sombre uniquement** |
| Lilas du logo | `#A78BFA` | logo officiel | sur fond sombre : I, Λ, étincelle et traînée du milieu ; sur fond clair : traînée du haut |
| Lilas clair du logo | `#C4B5FD` | logo officiel | traînées du logo |
| Nuit profonde | `#12102D` | Nuit plus 40 % de noir | fonds derrière la vidéo uniquement |
| Texte teinté | `rgba(30, 27, 75, .74)` | Nuit à 74 % | texte secondaire sur fond teinté, trame ou dégradé clair |

Aucune autre couleur n'est permise. Les transparences des couleurs ci-dessus sont autorisées.

### Logo officiel (fichiers fournis le 15 décembre 2026)

Sources : `outils/logo/sources/*.pdf`. `outils/logo/extraire-traces.py` en tire les tracés (`traces.json`), `outils/logo/construire-logo.py` écrit les fichiers de `assets/logo/` :

| Fichier | Usage |
|---|---|
| `sillage-analytix-logo-clair.svg` | logo complet sur fond clair (encre Nuit, accents Violet) |
| `sillage-analytix-logo-sombre.svg` | logo complet sur fond sombre (blanc, accents Lilas) ; image de partage |
| `sillage-analytix-icone.svg` | icône Violet : favicon, repli du pied de page sans WebGL |
| `sillage-analytix-icone-indigo.svg` | icône sur fond Nuit |
| `symbole-logo.svg.txt` | le `<symbol id="wordmark">` collé dans les pages |

- Dans les pages, le symbole prend ses couleurs de variables CSS : `color` pour l'encre, `--wm-acc` (I, Λ, étincelle, traînée du milieu), `--wm-t1` et `--wm-t3` (traînées du haut et du bas), `--wm-sub` (ANALYTI).
- Le Nuit des PDF (`#1E1A4D`) est ramené au Nuit de la charte (`#1E1B4B`).
- En fin de page, le nuage de points dessine l'icône : le A plein et lumineux, les trois traînées plus pâles, le carré arrondi à peine visible.

### Thèmes

| Rôle (variable) | Thème clair | Thème nuit |
|---|---|---|
| `--bg` | Blanc | Nuit profonde |
| `--title` | Nuit | Blanc |
| `--text` | Nuit | Violet clair |
| `--text-2` | Gris (sur blanc) | Violet clair à 74 % |
| `--accent` | Indigo | Lavande |
| `--accent-2` (mots en valeur) | Violet | Lavande |
| `--focus` | Indigo | Lavande |
| `--line` | Nuit à 12 % | Lavande à 22 % |

### Contrastes : règles d'usage

| Association | Contraste | Règle |
|---|---|---|
| Nuit sur blanc | 16:1 | texte courant |
| Indigo sur blanc | 6,29:1 | liens, titres d'accent, texte des boutons secondaires |
| Violet sur blanc | 5,70:1 | mots mis en valeur |
| Blanc sur Indigo | 6,29:1 | bouton principal |
| Gris sur blanc | 4,83:1 | texte secondaire, seulement sur blanc pur |
| Gris sur Indigo clair | 4,32:1 | **interdit** pour du texte : utiliser le texte teinté |
| Lavande sur Nuit | 5,83:1 | accent sur fond sombre |
| Indigo sur Nuit | 2,54:1 | **interdit** pour du texte |
| Vert ou Orange sur blanc | 3,77 et 3,19:1 | icônes, bordures, texte de 18 px et plus seulement |

Les trois maquettes ont été mesurées au pixel, sur le fond réel (vidéo et dégradés compris) : tous les textes passent AA aux 4 largeurs, avec un pire cas de 4,95:1.

## 2. Typographie

**Inter**, police variable (licence SIL OFL 1.1, fichier `assets/fonts/OFL-Inter.txt`), hébergée avec le site, sous-ensemble latin de 73 Ko, préchargée, en `font-display: swap`.
L'axe de taille optique est activé (`font-optical-sizing: auto`) : au-delà de 32 px, Inter prend ses formes « Display », plus fines et plus serrées. C'est l'équivalent libre le plus proche de SF Pro Display, qui n'est pas licenciée pour le web.
Une seule famille remplace Fraunces, Geist, Instrument Serif et Instrument Sans. Les mots mis en valeur ne sont plus en italique mais en couleur d'accent, ce qui évite de charger un deuxième fichier.

| Rôle | Taille (mobile > desktop) | Poids | Interligne | Approche |
|---|---|---|---|---|
| Display (titre du héros) | 40 > 72 px, plafonné à 8,4 % de la hauteur d'écran | 250 | 1,04 | -0,035em |
| Titre de section (h2) | 32 > 52 px | 300 | 1,12 | -0,025em |
| Chiffre clé | 28 > 36 px | 300 | 1,12 | -0,025em |
| Sous-titre (h3) | 20 > 26 px | 420 | 1,25 | -0,012em |
| Chapeau | 18 > 21 px | 400 | 1,5 | normale |
| Texte | 17 px | 400 | 1,6 | normale |
| Petit texte, boutons | 15 px | 400 (boutons 560) | 1,5 | normale |
| Étiquette | 13 px | 600, capitales | 1,4 | +0,08em |

Minimum absolu : 13 px, et seulement pour les étiquettes en capitales. Les titres utilisent `text-wrap: balance` et les paragraphes `text-wrap: pretty`. Longueur de ligne de 52 à 56 caractères maximum.

## 3. Espacements, rayons, ombres

- **Espacements** (base 4 px) : 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 · 128.
- **Sections** : `clamp(64px, 9vw, 128px)` en haut et en bas.
- **Gouttière** : `clamp(16px, 4vw, 40px)`.
- **Largeur utile** : 1200 px.
- **Navigation** : 64 px de haut, 72 px à partir de 1024 px.
- **Rayons** (4 au lieu de 21) :
  - 8 px : champs, petits éléments ;
  - 14 px : cartes ;
  - 24 px : grands panneaux et fenêtre vidéo ;
  - 999 px : boutons et puces.
  - Le squircle du logo n'est jamais imité.
- **Ombres** (3 au lieu de 28 à 39), teintées Nuit :
  - `--sh-1` : posé ;
  - `--sh-2` : carte flottante ;
  - `--sh-3` : fenêtre vidéo.
  - S'y ajoute un halo indigo (`--glow`), réservé au bouton principal.
- **Flou** (`backdrop-filter`) : réservé à la barre de navigation et à une carte flottante au maximum par écran.

## 4. Mouvement

| Variable | Durée | Usage |
|---|---|---|
| `--d-1` | 120 ms | appui (bouton qui s'enfonce) |
| `--d-2` | 240 ms | survol, ouverture du menu |
| `--d-3` | 480 ms | apparition d'un bloc |
| `--d-4` | 900 ms | entrée du héros, sillage des mots signature |

Les courbes :
- `--ease-out` `cubic-bezier(.16, 1, .3, 1)` : tout ce qui entre ou réagit ;
- `--ease-in-out` `cubic-bezier(.65, 0, .35, 1)` : boucles douces (lanterne).

**Ce qui s'anime :**
- seulement `transform` et `opacity` ;
- les apparitions du héros, une seule fois, décalées de 80 ms ;
- les mots signature (SILLAGE en haut et en pied de page, 1 HEURE, MERCI), une seule fois : un point de lumière passe sous le mot et trace un trait violet derrière lui (le sillage), chaque lettre monte au moment où il passe sous elle. Au repos, le trait et le point restent. En pied de page, le sillage repasse au survol ;
- les ondes, la lanterne, la vidéo d'ambiance et la scène de P4, en boucle mais **mises en pause hors écran** et quand l'onglet est masqué.

**Textes, sur toutes les propositions (le curseur et le trait lumineux) :**
- les titres (h1, h2) sont lisibles dès le premier rendu, mots atténués à 34 % : ils s'écrivent mot à mot (48 ms par mot) derrière un curseur, qui clignote trois fois en fin de titre puis s'efface. Sur P2 et P3, le titre du héros, caché sous l'intro au chargement, part de zéro quand l'intro le révèle ;
- sous les mots en italique des titres, un trait Violet lumineux se trace au passage du curseur, et s'arrête net en fin de ligne. Les grandes phrases de l'intro de P2 et P3 gardent leur défilement et reçoivent le même trait quand elles sont en place ;
- les paragraphes et les blocs arrivent en 0,5 s sur 12 px, dès qu'un pixel entre à l'écran, décalés de 60 ms (3 au plus) ;
- les coches des listes et du héros s'allument l'une après l'autre ;
- le tableau du diagnostic écrit sa réponse en vrai texte, caractère par caractère, ligne après ligne, derrière le même curseur que les titres (19 ms par caractère). Le curseur n'est allumé que pendant son passage. Sur mobile, la réponse reste en texte simple, sans animation ;
- un bloc qui reçoit le focus au clavier s'affiche sans attendre ;
- contraste mesuré sur les pixels des lettres, trait compris : 5,6:1 au pire.

**Ce qui ne s'anime jamais :**
- le titre principal n'est jamais masqué (le LCP n'attend pas d'animation) ;
- le texte en cours de lecture ;
- la mise en page, les couleurs, les ombres et les largeurs ;
- le défilement : ni épinglage, ni défilement détourné, ni parallaxe sur le texte ;
- les champs de formulaire.

**Version calme** (`prefers-reduced-motion`) :
- aucune vidéo, le poster fixe la remplace ;
- aucune boucle ;
- les mots signature, le tableau et les textes sont affichés d'emblée, sans curseur ; les traits (sous les mots en italique et sous les mots signature) restent ;
- P4 affiche le ciel immobile ; seul le fondu vers la suite du site reste.

**Vidéo :**
- chargée après le premier affichage, au repos du navigateur, jamais en économie de données ni en 2G ou 3G ;
- AV1 (WebM) d'abord, H.264 ensuite ;
- 960 px sur mobile, 1600 px au-delà.

## 5. Composants et états

### Bouton principal (`.btn.btn--primary`)

| État | Rendu |
|---|---|
| Repos | fond Indigo, texte blanc 15 px poids 560, hauteur 52 px (44 px en `--sm`), halo indigo |
| Survol | dégradé Indigo vers Violet en fondu (opacité, 240 ms), flèche décalée de 3 px |
| Focus | anneau de 2 px en couleur de focus, décalé de 3 px |
| Actif | `scale(.98)` |
| Désactivé | opacité 0,45, sans halo ni survol, curseur interdit, `aria-disabled="true"` |

### Bouton secondaire (`.btn.btn--secondary`)

| État | Rendu |
|---|---|
| Repos | fond transparent, bordure `--line`, texte `--title` |
| Survol | fond Violet clair (clair) ou surface à 6 % (nuit), en fondu |
| Focus, actif, désactivé | comme le bouton principal |

### Lien de navigation

| État | Rendu |
|---|---|
| Repos | `--text-2`, zone de 44 px de haut |
| Survol | `--title`, changement instantané (pas de transition de couleur) |
| Focus | anneau |
| Page courante | `aria-current="page"`, couleur `--title` et soulignement de 2 px (phase 4) |

### Menu mobile

| État | Rendu |
|---|---|
| Fermé | `inert`, invisible, aucun élément atteignable au clavier |
| Ouvert | plein écran, focus sur « Fermer le menu », Échap ferme et rend le focus au bouton d'ouverture, défilement de la page bloqué |

### Puce (diagnostic, filtres)

| État | Rendu |
|---|---|
| Repos | hauteur 44 px, rayon 999, bordure `--line` |
| Survol | fond Violet clair |
| Sélectionnée | `aria-pressed="true"`, fond Indigo, texte blanc ; sur fond sombre, bordure Indigo clair |
| Focus | anneau |
| Désactivée | opacité 0,45 |

### Carte

| État | Rendu |
|---|---|
| Repos | rayon 14, bordure `--line`, `--sh-1` |
| Survol (si cliquable) | `translateY(-2px)` et `--sh-2` en fondu par pseudo-élément (opacité) |
| Focus | anneau sur la carte entière |
| Retenue par un filtre (exemples de solutions) | fond Indigo comme la puce choisie, en fondu par pseudo-élément (opacité) ; titre blanc, catégorie Indigo clair ; l'illustration garde son fond habituel. Sur fond sombre, un liseré clair marque la carte (Indigo contre fond sombre : 2,9:1 seulement) |
| Information clé (OPCO, section Formation) | bandeau plein sur toute la largeur, fond Indigo clair opaque, texte Nuit (14,3:1), passage décisif en Indigo gras (5,6:1), coche Indigo. Même rendu sur fond sombre et sur fond clair : plus de fond translucide |

### Champ de formulaire (phase 4)

| État | Rendu |
|---|---|
| Repos | hauteur 48 px, rayon 8, bordure Nuit à 20 % |
| Focus | bordure et anneau Indigo |
| Erreur | bordure Orange et message de 15 px sous le champ, relié par `aria-describedby` |
| Désactivé | opacité 0,45 |

### Autres composants

- **Mots signature** (SILLAGE, 1 HEURE) : `role="img"` et `aria-label` sur le conteneur, lettres, trait et point masqués aux lecteurs d'écran. Le MERCI du formulaire et le SILLAGE du pied de page sont décoratifs : le titre qui suit porte le sens.
- **Tableau du diagnostic** : les lettres animées sont masquées aux lecteurs d'écran ; la réponse est lue une fois, en phrases, dans une zone annoncée (`aria-live`).
- **Lien d'évitement** : hors écran, il glisse en vue au focus (transform).

## 6. Les directions proposées (section d'accueil)

> Historique : ces maquettes d'accueil (dossier `maquettes/`) ont servi à choisir une direction. Les pages complètes en cours sont `proposition-2-nuit-cinematique.html` (P2 Nuit), `proposition-3-eclaircie.html` (P3 Éclaircie) et `proposition-4-cap.html` (P4 Cap), avec sa version claire `proposition-4-cap-clair.html` (même page, ciel de jour dessiné à l'encre, particules en encre comme sur P3). « P4 · Onde » ci-dessous n'a pas été poursuivie ; son numéro est repris par P4 Cap, qui garde l'idée d'un accueil sans intro (ciel de nuit en CSS lié au défilement, puis le nuage de points de P2).

Points communs aux trois maquettes :
- même contenu, mot pour mot ;
- même navigation, mêmes composants, même police ;
- pas d'intro à faire défiler : le titre et le bouton principal sont visibles dès le premier écran, aux 4 largeurs.

| | P2 · Nuit | P3 · Éclaircie | P4 · Onde (maison) |
|---|---|---|---|
| Fichier | `maquettes/p2-nuit.html` | `maquettes/p3-eclaircie.html` | `maquettes/p4-onde.html` |
| Ambiance | cinématique, sombre, la tempête en plein cadre | claire, éditoriale, une fenêtre sur l'éclaircie | lumineuse, produit, le logo devient la scène |
| Visuel | vidéo indigo plein écran, faisceau à droite du texte, ondes et lanterne sur le bateau | vidéo réétalonnée aux couleurs de la marque, dans une fenêtre arrondie, carte de données flottante | ondes du logo qui se propagent et s'épaississent, points de données qui s'allument, le cône suit la souris |
| Trois temps de l'intro | légende sous le bateau | légende sous la fenêtre | (à placer en phase 4) |
| Poids total | 213 Ko mobile · 355 Ko desktop | 213 Ko | **82 Ko** |
| Lighthouse mobile | 100 · 100 · 100 | 100 · 100 · 100 | 100 · 100 · 100 |
| LCP mobile | 1,6 s | 1,7 s | 1,5 s |
| Risque | vidéo d'un tiers (licence à archiver) | même vidéo | aucun : 100 % maison |

Les trois chiffres Lighthouse sont la performance, l'accessibilité et les bonnes pratiques. Le SEO à 54 vient du `noindex` volontaire des maquettes.

Avant, les pages actuelles obtenaient en mobile une performance de 49 (P2) et 48 (P3), avec un LCP de 3,2 et 3,4 s.

L'étalonnage « éclaircie » est une table de couleurs construite uniquement avec la palette (`outils/etalonnage/`), appliquée par ffmpeg à la vidéo dorée.

**Mon avis :** P4 est la plus juste pour la cible. Elle se démarque, raconte le nom (le sillage, les ondes qui s'élargissent), ne dépend d'aucune vidéo extérieure et pèse 2,5 fois moins. P2 est la plus spectaculaire. P3 est la plus rassurante pour un dirigeant non technique. Une combinaison est possible : P4 en accueil, et la vidéo de P2 ou P3 plus bas, dans la section « Pourquoi Sillage ».

## 7. Décisions à valider avant la phase 4 (elles touchent au contenu)

1. **Suppression de l'intro.** Les textes « Passer l'introduction » et « Passer » disparaîtraient, puisqu'il n'y a plus rien à passer. La première occurrence de « Vous tenez la barre. On s'occupe du reste. », doublon du slogan du héros, disparaîtrait aussi. Les trois temps (« Un point de départ, une heure ensemble, puis des effets qui s'élargissent. ») sont conservés en légende.
2. **« Faites défiler »** : indicateur décoratif, déjà masqué aux lecteurs d'écran, à retirer.
3. **Mots mis en valeur** : passage de l'italique serif à la couleur d'accent, sans italique.

Le garde-fou contenu signalera ces trois points comme des écarts. Sans accord de votre part, je les conserve tels quels.

**Validé par écrit le 10/12/2026, pour P4 « Cap » seulement :** retrait de l'intro, donc du lien « Passer l'introduction » et de la barre d'intro (libellés « Introduction animée » et « Sillage-Analytix »), et menu du site fixé en haut dès l'arrivée. Également validé le même jour : le menu (et sa version mobile) passe avant l'écran d'accueil dans le code, pour être lu en premier au clavier et au lecteur d'écran ; même contenu, seul l'ordre change. L'instantané de référence de P4 en tient compte. P2 et P3 gardent leur intro.

**Carte blanche donnée le 10/12/2026 pour les points restants. Décisions :**
- **Ordre de P3** : validé. P3 reprend l'ordre de P2 (le bloc du héros à la même place que dans P2), avec les mêmes textes. La référence de P3 en tient compte.
- **Point 1, intro de P2 et P3** : conservée. C'est leur signature, et la demande était de garder l'animation. P4 Cap couvre la version sans intro.
- **Point 2, « Faites défiler »** : conservé. Sur P4, c'est la seule invitation à défiler, et c'est le défilement qui lance le ciel et l'éclatement. Sur P2 et P3, il guide l'intro épinglée. Il reste masqué aux lecteurs d'écran.
- **Point 3, mots mis en valeur** : italique conservée. L'italique serif d'origine est déjà remplacée par la vraie italique d'Inter (fichier dédié, pas d'italique simulée), en lavande : même famille, un changement de ton sans rupture de style. La retirer aplatirait les titres.

Aucune de ces décisions ne modifie le texte : le garde-fou reste à zéro écart sur P2, P3 et P4.

**Décision du 15/12/2026 : les quatre versions sont gardées** (P2 Nuit, P3 Éclaircie, P4 Cap et sa version claire). Elles restent liées : toute correction se fait dans P2, puis les scripts de `outils/` la reportent sur les trois autres. Une seule pourra servir d'accueil à une même adresse : le choix se fera à la mise en ligne.

**Ajout de texte demandé le 15/12/2026 (section Formation), formulation validée par écrit le 16/12/2026 :** pour dire d'abord ce que l'on propose, puis présenter le formateur, deux textes nouveaux. Sous le titre : « Nous formons vos équipes à l'intelligence artificielle. Les séances sont animées par un formateur professionnel, certifié Qualiopi. » Au-dessus du nom de Jonathan Ben Simon : « Votre formateur ». Rien n'est retiré ni déplacé ; dans la phrase sur l'OPCO, « prise en charge par votre OPCO » est seulement mise en gras. Les références des quatre instantanés en tiennent compte.

**Retrait validé par écrit le 15/12/2026 :** dans la carte de Jonathan Ben Simon, la phrase « Formateur certifié Qualiopi. » est retirée, pour ne pas répéter la certification déjà citée juste au-dessus. La carte garde « Expert en IA : formation, intégration et conseil. » Les références des instantanés en tiennent compte.
