<!-- LTeX: language=fr-FR -->

# Journal des versions

Une passe de relecture **épingle la version** de ces conventions
(voir [`README.md`](README.md#citer-une-règle--épingler-la-version)). Ce fichier
dit ce qui a changé d'une version à l'autre — en particulier tout renommage ou
réordonnancement de règle, pour qu'une trace ancienne reste relisible.

```bash
git -C conventions describe --tags --always
```

---

## Non publié

### Modifié

- **Publication d'une version** : fusionner la PR de version suffit ; le workflow `release.yml` appelle l'action commune `ocots/agent-rules/actions/release@v0.2.0`, qui pose le tag sur le commit de merge et crée la release. Plus de tag poussé à la main. La copie de `notes-de-version` est retirée : elle avait divergé des autres (elle prenait la section `v1.2.1-rc.1` pour `v1.2.1`).

- **Socle des sites** : `ocots-site` s'appelle désormais `ocourses/site-kit` ; `site.md` et le README suivent (ocots/agent-rules#2).

- **Relais** : `bin/ocots-lint` va chercher l'outil à sa nouvelle adresse, `git+https://github.com/ocourses/lint` (l'ancienne redirige) ; le README suit (ocots/agent-rules#2).

- **Nom** : le dépôt s'appelle désormais `ocourses/conventions` (c'était `ocourses/ocots-conventions` ; l'ancienne adresse redirige). Le README donne la nouvelle adresse, en HTTPS, et la trace d'une passe s'écrit `Conventions : ocourses/conventions vX.Y.Z`. Les règles et leurs identifiants ne changent pas (ocots/agent-rules#2).

### Ajouté

- **Transparents qui choisissent** (`slides.md`), venus du guide des transparents de `controle-optimal`, proposés à la relecture. Un tableau en tête oppose les deux façons de faire (reprendre le poly, choisir). Variantes de `SL2` (boîtes non numérotées, titrées), `SL5` (preuve courte, idée ou renvoi) et `SL10` (au plus deux temps de manipulation par chapitre). Nouvelles règles `SL12` (un discours, pas un déroulé), `SL13` (un titre qui dit ce qu'il faut retenir), `SL14` (ouverture et « À savoir faire »), `SL15` (questions éclair), `SL16` (le bonus est signalé). Aucun identifiant existant ne change.
- **Licence** : MIT ([`LICENSE`](LICENSE)).

- **Tests de `bin/liens`** (`tests/`), lancés par le workflow Liens.

### Corrigé

- **`bin/liens`** calcule les ancres comme GitHub dans deux cas qu'il manquait : un titre répété reçoit `-1`, `-2`… (un lien vers le second « Le corpus » passait pour mort), et les lignes d'un bloc de code ne sont ni des titres (un `# commentaire` bash créait une ancre que GitHub n'a pas) ni des liens à vérifier.

---

## v2.12.0 — 2026-11-29

Version mineure : `WEB14` précisée (bouton « ↺ ») ; aucun identifiant n'est renommé ni
retiré. L'outil de vérification monte à
[`v0.12.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.12.0) : `C5` lit
`\externaldocument` (un document compagnon comme les Compléments n'a plus ses labels
signalés « jamais cités »). Un cours qui monte de v2.11.0 à v2.12.0 peut voir **apparaître**
des trouvailles `TD8`, `TD3`, `EX3` et `SL8`.

- `ocots-lint` passe à
  [`v0.12.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.12.0) :
  C5 lit `\externaldocument` (labels d'un document compagnon, comme les
  Compléments cités depuis le poly) ; quatre vérificateurs s'ajoutent (`TD8`,
  `TD3`, `EX3`, `SL8`) ; `extraire --exercices`, `couverture --support exam`
  et le support d'un fichier complètent l'outillage. Une montée depuis v0.11.0
  peut **faire apparaître** des trouvailles de `TD8`, `TD3`, `EX3` et `SL8`
  (voir leurs entrées).
- **`WEB14`** précisée : une remise aux valeurs de départ s'écrit « ↺ » (nom
  accessible et infobulle, confirmation si la mémoire du navigateur est
  effacée) ; relancer une simulation garde un libellé texte. Aucun
  identifiant n'est renommé ni retiré. Voir
  [#55](https://github.com/ocourses/ocots-conventions/issues/55).

---

## v2.11.0 — 2026-10-27

Version mineure : une règle précisée (`C4`, niveau du renvoi) et une autre complétée
(`WEB5`, sa fonction LaTeX) ; aucun identifiant n'est renommé ni retiré. L'outil de
vérification monte à
[`v0.11.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.11.0), et
`site.md` cite le socle [`v0.3.0`](https://github.com/ocourses/ocots-site/releases/tag/v0.3.0).
Un cours qui monte de v2.10.0 à v2.11.0 peut voir **apparaître** des trouvailles `C4` :
tout `Section~\ref{ssec:…}`.

- `ocots-lint` passe à
  [`v0.11.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.11.0) :
  C4 vérifie le niveau des renvois (règle de C4 des conventions,
  ocots-conventions#50), et les releases ouvrent la PR de montée dans
  `ocots-conventions`. Une montée depuis v0.10.0 peut **faire apparaître** des
  trouvailles C4 : un `Section~\ref{ssec:…}` (avant correction :
  mesure-integration : 7, calcul-differentiel-edo : 4, automatique : 0). Elle
  fait disparaître le faux positif « en bas de casse » sur
  `Sous-section~\ref{…}`.
- **WEB5 : la notation scientifique à largeur fixe a sa fonction LaTeX**,
  `latexScientifiqueFixe` (socle v0.3.0). Le test de largeur du socle couvre les
  six fonctions « fixes » du tableau, et c'est lui que cite « Vérifié par »
  (#51, ocots-site#35, ocots-site#38).
- **C4 : le mot du renvoi nomme le niveau de la cible.** `Sous-section~\ref{ssec:…}`
  pour une `\subsection`, `Section~\ref{sec:…}` pour une `\section` ; le préfixe du
  label (C5) décide du mot. `Section~\ref{ssec:…}` n'est plus admis. Nouvelle ligne
  « Niveau du renvoi » du tableau de C4, avec sa commande de vérification. **Migration** :
  les cours qui écrivent `Section~\ref{ssec:…}` les corrigent (mesure-integration : 7,
  calcul-differentiel-edo : 4) ; `ocots-lint` v0.11.0 vérifie l'accord à partir du préfixe (#46).

---

## v2.10.0 — 2026-10-27

Version mineure : un nouveau fichier de règles (`site.md`, `WEB1`–`WEB20`) et
une règle ajoutée (`SL11`) ; aucun identifiant existant n'est renommé ni
retiré. L'outil de vérification monte à
[`v0.10.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.10.0).

- `ocots-lint` passe à `v0.10.0` : P2 n'est plus signalée entre deux boîtes
  sous une diapositive titrée d'un transparent (SL4), une mesure P7 repère le
  `\chapter*` ajouté à la table sans `\adjustmtc`, et `ocots-lint couverture`
  liste les règles `WEB*` « hors ocots-lint » (elles sont vérifiées par le
  socle `ocots-site`).
- **Nouveau fichier `site.md`**, espace `WEB1`–`WEB20` : les conventions des
  sites web des cours, construits sur `ocots-site` (v0.1.0 et au-delà). Tirées
  des trois `site/CONVENTIONS.md`, qui ne gardent que leurs arbitrages
  (page de référence, rôles des couleurs, notations, briques propres). Chaque
  règle dit ce qui la vérifie : test du socle, test du cours ou relecture (#40).
- `site.md` : `WEB5` précise que la largeur d'un nombre ne change pas pendant un
  geste, avec la forme à employer selon la grandeur (virgule fixe, notation
  scientifique à largeur fixe pour ce qui traverse plusieurs ordres de grandeur,
  forme courte si la valeur ne bouge pas) ; `WEB14` ajoute le retour d'un geste
  dont l'effet ne se voit pas sur la figure, dit par une phrase sous le canevas
  (#40, ocots-site#32).
- `slides.md` ajoute `SL11` : `\emphB` est réservé aux hypothèses à ne pas
  oublier ; les conclusions et termes déjà définis utilisent respectivement
  `\emph`/le texte normal et `\keyword` (#38).
- C4 admet explicitement les renvois insécables `Sous-section~\ref{…}`,
  comme `Section~\ref{…}` ; le mot composé reste capitalisé et avec son trait
  d'union (#35). La commande de vérification des renvois ne trouvait rien : elle
  cherchait deux antislashs ; elle trouve désormais aussi les renvois en bas de
  casse écrits avec `~`, sans signaler `Sous-section~\ref`.
- `slides.md#SL4` précise que deux boîtes sous un même `slide{titre}` ou
  `frame{titre}` ne déclenchent pas P2 ; une diapositive sans titre reste
  concernée (#34, ocots-lint#74).
- README mis en cohérence avec l'état réel du dépôt : `template.md` est
  présenté comme l'historique de sept chantiers désormais appliqués, le
  tableau d'orientation inclut `ocots-lint`, `ocots-publication` et
  `ocots-site`, et le polycopié est correctement décrit comme contenant
  quatorze règles. `template.md` n'est pas déplacé afin de préserver ses
  nombreux liens entrants (#41).

---

## v2.9.0 — 2026-10-07

Version mineure : l'outil de vérification monte, aucun identifiant de règle ne
change.

- `ocots-lint` passe à
  [`v0.9.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.9.0) :
  `.agents-ignore` vaut désormais pour toutes les commandes (`verifier`,
  `nettoyer`, `extraire`, vérification des PR), pas seulement pour
  `synchroniser`. Un document rangé (`attic/`, `archived/`) ne produit plus
  de trouvailles ; un fichier nommé explicitement reste vérifié. Mesuré sur
  les quatre cours : aucune trouvaille nouvelle, 180 de moins dans
  `calcul-differentiel-edo`, toutes sous `attic/`.
- Les notes de v2.8.0 sont complétées : le changement de sens de `TD7`,
  `TD8` et `EX6` y avait été publié, mais ses notes étaient restées dans
  « Non publié ».

---

## v2.8.0 — 2026-10-05

Version mineure : P7 est précisée, aucun identifiant de règle n'est
renuméroté.

- `poly.md` précise que `\adjustmtc` doit suivre `\addcontentsline` lorsqu'un
  chapitre étoilé est ajouté à la table des matières, afin de maintenir
  l'alignement des mini-tables. Une vérification correspondante est demandée
  dans [ocots-lint](https://github.com/ocourses/ocots-lint/issues).

**Changement de sens publié dans cette version, mais oublié de ses notes**
(rétabli en v2.9.0) : la mécanique des corrigés de TD et d'examen change. Les
identifiants restent en place, mais `TD7`, `TD8` et `EX6` changent de sens.

| Jusqu'à v2.7.0 | Depuis |
|---|---|
| `TD7` — un fichier dont le préambule bascule, corrigé global après `\solution` | une source `contenu.tex`, un wrapper sujet et un wrapper corrigé, environnements `correction` |
| `TD8` — ne pas rouvrir `question` dans un `\solution`, reprendre les numéros à la main | placer chaque `correction` immédiatement après la question concernée |
| `EX6` — `\solution` dans l'`exercise` | même structure et même placement de `correction` qu'en TD |

- `td.md` : les corpus de TD1, TD5, TD6 et TD7 suivent les chemins et les
  usages actuels de `automatique` et `mesure-integration`; la section « Le
  corpus » dupliquée dans TD5 est supprimée.
- `exam.md` : le corpus EX6 décrit les corrigés désormais présents dans les 14
  sujets de `mesure-integration`.
- Aucun relais ni règle d'`ocots-lint` ne change : aucune règle `TD*` ou `EX*`
  correspondante n'est implémentée.

---

## v2.7.0 — 2026-10-01

Version mineure : la relecture de jugement s'outille, aucune règle
renumérotée.

- `ocots-lint` passe à
  [`v0.8.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.8.0) :
  **`extraire`** liste les boîtes du polycopié et la carte des sections, sans
  verdict, pour juger P1, P3, P4 et P7. `verifier` est inchangé : aucune
  trouvaille ne bouge, la montée ne crée ni ne ferme d'issue. Le template
  reste en v1.5.1.
- `methode.md` : « Une relecture de jugement se prépare avec l'extraction »
  — `ocots-lint extraire` (ocots-lint v0.8.0) liste les boîtes et la carte
  des sections pour juger P1, P3, P4 et P7 ; P1 et P4 ne portent que sur les
  résultats. `poly.md` : P1, P3, P4 et P7 y renvoient. Aucune règle
  renumérotée.

---

## v2.6.0 — 2026-10-01

Version mineure : C5 est outillée, aucune règle renumérotée.

- `ocots-lint` passe à
  [`v0.7.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.7.0) :
  **C5** signale, sur tout le cours, un label jamais cité, un préfixe qui ne
  nomme pas l'objet (table ci-dessous, lue par l'outil) et une hypothèse
  citée par `\ref`. `P12` et `C5` donnent la commande (`verifier C5`, depuis
  la racine du cours). **Monter aussi le template en
  [`v1.5.1`](https://github.com/ocourses/ocots-latex-template/releases/tag/v1.5.1)**,
  dont le vocabulaire donne le préfixe que pose l'ancienne syntaxe et qui
  ne pose plus d'étiquette pour une clé vide. Nouvelles issues attendues à
  la vérification hebdomadaire suivant la montée : mesure 20, démo 2,
  automatique 6, calcul-diff 1 (une par fichier).
- La CI des cours (ocourses/agents#41) fait échouer une PR dont un document
  a une référence non résolue ou un label multiplement défini (C5).
- `C5` : la table des préfixes donne le nom LaTeX de chaque objet
  (`theorem`, `\section`, `align`…), pour que `ocots-lint` la lise au lieu
  de la recopier. **Ajout** : conjecture → `conj:`, le préfixe que le
  template pose déjà pour l'ancienne syntaxe (`\begin{conjecture}{…}{clé}`).
  Aucune règle renumérotée.

---

## v2.5.0 — 2026-09-30

Version mineure : les outils changent, pas les identifiants de règle.

- `ocots-lint` passe à
  [`v0.6.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.6.0) :
  les noms d'environnements ne sont plus codés dans l'outil, il les lit dans
  `template/vocabulaire.json` du cours, par familles. **Monter aussi le
  template en [`v1.2.0`](https://github.com/ocourses/ocots-latex-template/releases/tag/v1.2.0)**,
  qui publie ce fichier ; avec un template plus ancien, l'outil lit sa copie
  embarquée et le signale sur la sortie d'erreur. Nouvelles boîtes vues :
  `conjecture`, `citedtheorem`, `hypothesis`, `openquestion`, `difficulty`.
  C6 voit aussi les alias (`myexample`…) ; P3 reconnaît un transparent à sa
  classe `beamer`. Dans un cours, la PR de montée montre ce qui change
  (`ocots-lint comparer`).

## v2.4.0 — 2026-09-29

Version mineure : la méthode et les outils changent, pas les identifiants de
règle.

- `ocots-lint` passe à
  [`v0.5.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.5.0) :
  C4, P2 et P3 lus sur un arbre syntaxique, seulement dans la prose. P2
  voit deux boîtes séparées seulement par un espacement ou une figure ; P3
  ne signale plus une phrase finie par une formule ponctuée ; C4 ignore
  `\url`, `\verb`, `\ensuremath` et les verbatims. Les trouvailles
  existantes gardent leur empreinte et leur message. Dans un cours, la PR
  de montée montre ce qui change (`ocots-lint comparer`).
- **`methode.md` : « La vérification suit chaque salve »**, procédure
  unique pour tous les cours : compiler, puis
  `ocots-lint verifier --nouvelles origin/main <périmètre>` — seulement les
  trouvailles que la salve a introduites —, relire le diff. L'`AGENTS.md`
  d'un cours y renvoie au lieu de recopier sa propre procédure.
- README : la section « Vérifier » ne recopie plus les commandes, options,
  règles outillées et limites d'`ocots-lint` (elles avaient divergé : la
  limite de P2 qu'elle décrivait est levée par `v0.5.0`). Elle renvoie à son
  README, à `ocots-lint couverture` et à `methode.md`.

---

## v2.3.1 — 2026-09-28

Version corrective : les règles ne changent pas.

- `ocots-lint` passe à
  [`v0.4.1`](https://github.com/ocourses/ocots-lint/releases/tag/v0.4.1) :
  `synchroniser` ne recrée plus une issue fermée tant qu'une PR ouverte la
  cite (PR de correction ou d'exemptions d'un agent, en attente de
  relecture).

---

## v2.3.0 — 2026-09-28

Version mineure : les outils changent, pas les identifiants de règle.

- `ocots-lint` passe à
  [`v0.4.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.4.0) :
  `synchroniser` ouvre une issue `[nettoyer] <fichier>` (label
  `conventions-mecanique`) pour ce que `nettoyer` sait corriger ; la file
  des agents la traite sans modèle (`ocourses/agents#31`). Un cours qui
  monte à cette version doit avoir le workflow `agent-nettoyer.yml`.

---

## v2.2.0 — 2026-09-28

Version mineure : les outils changent, pas les identifiants de règle.

### Outils

- **Nouveau relais générique `bin/ocots-lint`**, seul endroit où la version
  d'`ocots-lint` est épinglée : `./conventions/bin/ocots-lint <commande>`
  donne accès à `synchroniser`, `exempter`, `comparer`… `bin/verifier` et
  `bin/nettoyer` passent par lui.
- `ocots-lint` passe de `v0.2.0` à
  [`v0.3.0`](https://github.com/ocourses/ocots-lint/releases/tag/v0.3.0) :
  empreintes, contrat JSON, exemptions posées par `exempter`, issues par
  `synchroniser`, `--nouvelles`, `comparer`. Sortie texte de `verifier`
  inchangée.

---

## v2.1.0 — 2026-09-28

Version mineure : les outils changent, pas les identifiants de règle.

### Outils

- **`bin/verifier` et `bin/nettoyer` deviennent des relais** vers
  [`ocots-lint`](https://github.com/ocourses/ocots-lint) `v0.2.0`, lancé par
  `uvx`. Sorties identiques à l'ancien script sur un cours réel ; prérequis :
  `uv` (sortie `2` sans lui). `OCOTS_LINT` remplace la commande (clone
  local). Le code Python d'origine vit désormais dans `ocots-lint`.
- CI : les relais sont testés à chaque PR.

---

## v2.0.0 — 2026-09-28

Version majeure : les identifiants `SL2` à `SL7` ont changé de sens (voir
[Versions](README.md#versions)).

### Rupture : renumérotation des transparents

Un `SL2` a été intercalé le soir même du tag `v1.0.0` (`d690b45`), sans être
consigné ici. Une trace qui cite `SL2` à `SL7` sous `v1.0.0` se lit avec
cette table :

| `v1.0.0` | Depuis |
|---|---|
| `SL1` — le polycopié est la référence | `SL1` (inchangé) |
| — | **`SL2`** — viser une numérotation identique au polycopié (nouvelle) |
| `SL2` — une idée par diapositive | `SL3` |
| `SL3` — le transparent n'est pas le polycopié | `SL4` |
| `SL4` — pas de preuve longue en transparent | `SL5` — preuves en transparent : un choix de cours, une seule bonne façon |
| `SL5` — `\pause` : progression, pas décoration | `SL6` |
| `SL6` — figures lisibles en projection | `SL7` |
| `SL7` — le thème est un réglage global | `SL8` |

Même identifiant, titre et portée revus (pas de renumérotation) :

| Identifiant | `v1.0.0` | Depuis |
|---|---|---|
| `P4` | une phrase de reprise *après* la boîte | un résultat qui n'est pas exploité n'a pas été posé |
| `P5` | `remark` : ne pas en empiler | ce qu'est une `remark` |
| `P7` | décor de section | ouverture de chapitre et de section |
| `TD5` | nommer le résultat du cours mobilisé | citer le résultat du cours mobilisé, pas le redémontrer |

Dans `template.md`, les principes de nommage passent de `P1`–`P6` à `N1`–`N6`,
pour ne plus entrer en collision avec les identifiants du polycopié.

### Outils

- **`bin/verifier`** (nouveau) : règles mécaniques `P2`, `P3`, `P5`, `C4`,
  `C6`, sortie `1` en cas d'infraction. Les commentaires LaTeX sont masqués
  avant `P2`, `P5` et `C4` ; `P3` ne s'applique pas aux fichiers `slides/`.
  Il est porté à l'identique dans
  [`ocots-lint`](https://github.com/ocourses/ocots-lint) `v0.1.0`, qui en
  reprend le développement.
- **`bin/nettoyer`** (nouveau) : corrections mécaniques dont l'équivalence est
  vérifiée (`~:`, guillemets), aperçu par défaut, refus si le document n'a pas
  les prérequis.
- **`bin/liens`** (nouveau) : contrôle les renvois internes entre fichiers
  Markdown.

### `verifier` : `C6` et `--mesure`

- **Nouvelle règle `C6`** (bloquante) :
  - une `proof` ou un `example` qui se termine par une liste ou une équation hors texte sans `\qedhere` ;
  - un `\vspace` ou un `\medskip` collé à un `\footnotetext`, qui compense un écart que le template ne produit plus (ocots-latex-template#51).
- **Nouvelle option `--mesure`** : elle compte, sans jamais échouer, des motifs sûrs mais encore trop répandus pour bloquer :
  - C3 : ancienne syntaxe `{titre}{label}`, `\emph{\textbf{…}}`, `{{…}}` ;
  - C4 : étapes numérotées à la main ;
  - C1 : « t.q. » ;
  - C6 : espaces verticaux manuels.

### `poly.md`

- `P1` : un critère unique — un résultat cité de loin réénonce ses hypothèses.
- `P3` : table de cinq questions auxquelles l'amorce peut répondre ; ce qui est
  fautif est la phrase qui s'arrête à l'annonce.
- `P4` : réécrite autour de l'exploitation d'un résultat (exemple,
  discussion des hypothèses, contre-exemple), après l'unité énoncé + preuve.
- `P5` : réécrite autour de ce qu'est une remarque (mise en avant,
  optionnelle) ; quatre remarques d'affilée sont un signal.
- `P2` : exceptions pour une série d'exercices et pour l'entrée en remarque.
- `P7` : ossature de chapitre, outils d'ouverture de section, préfixe `hyp:`.
- `P8`, `P9`, `P11` à `P14` : rattachements, signaux mesurables et cas
  concrets mesurés sur les cours ; `P12` tranche pour le critère strict.
- `P13` : table des environnements où un flottant casse la compilation.
- `P7` : l'introduction de chapitre s'écrit dans `chapterintro` (la note « en attendant la révision du template » est retirée, le chantier 3 étant appliqué). Le saut de page après l'introduction n'est plus systématique : il ne se met que si la première section commencerait sinon sur la page de titre du chapitre.

### `slides.md`

- `SL1` : table de ce que les transparents peuvent retirer (preuves,
  corrigés) sans décaler la numérotation.
- `SL4`, `SL5` : grep corrigé, `SL5` reformulée sur le choix de cours ;
  `SL6` à `SL8` confirmées.
- `SL3` : l'unité est l'idée, pas la boîte. Deux objets courts qui forment une même idée (une définition et celle qui s'en sert, deux exemples du même phénomène) vont sur la même diapositive, séparés par un `\pause`, s'ils tiennent sans compression (#14).
- `SL6` : le second objet d'une paire de `SL3` devient l'emploi type de `\pause` ; vérifier la numérotation des boîtes sur chaque étape.
- **Nouvelle règle `SL9`** : aérer les mathématiques quand la diapositive a de la place (formules en display, étapes sur des lignes distinctes), sans rallonger le texte. Aucun renumérotage.
- **Nouvelle règle `SL10`** : au moins un temps de manipulation par section (« Exercice : le démontrer. » ou « Qu'allons-nous montrer ? »), une seule idée, réponse après un temps de réflexion ; `SL6` le cite comme second emploi type de `\pause`.

### `communes.md`

- `C2` : `\diff` devient `\dif`, nom actuel du template.
- `C3` : renvoie vers `notations.md` du template plutôt que lister les noms.
- `C5` : une règle unique — la clé qu'on écrit est la clé qu'on référence ;
  table des préfixes.
- `C6` : table de choix des listes, espacement réservé au support.
- `C6` : deux nouvelles sous-sections, sur `\qedhere` en fin de liste ou d'équation et sur la note de bas de page dans un énoncé.

### `td.md`, `exam.md`

- `TD1` à `TD9` : relues, cas concrets mesurés ; `TD4` revue sur l'équilibre
  entre thèmes ; `TD5` sépare le `\ref` (base) du nom (bonus).
- `EX1` à `EX7` : mesurées sur quatorze sujets.

### `template.md`

- Chantiers 4, 5 et 7 proposés ; compteur partagé décidé pour le chantier 1 ;
  un état par chantier.

---

## v1.0.0

Première version. Rassemble des règles jusque-là dupliquées à la main dans
chaque cours et les étend aux quatre supports.

### Correspondance avec la numérotation antérieure

Les journaux de relecture de `calcul-differentiel-edo-enseignants`
(`reports/poly-update-2026/`) et `automatique-enseignants`
(`reports/poly-relecture-2026/`) citent les règles du polycopié par un **nombre
nu** : « règle 5 », « règles 3, 4, 13 ».

**La correspondance est l'identité : la règle *n* est devenue P*n*.** Le
renommage n'a rien réordonné.

| Antérieur | Ici |
|---|---|
| règle 1 … règle 13 | `P1` … `P13` |

Deux règles renvoient désormais au socle plutôt que de répéter son contenu :

| Antérieur | Ici |
|---|---|
| règle 10 (cohérence terminologique) | `P10` → `C2` et `C3` |
| règle 11 (typographie) | `P11` → `C4` |
| règle 12 (labels) | `P12` → `C5` |

### Ajouté

- `communes.md` — socle transverse `C1`–`C6`.
- `P14` — structure du polycopié : avant-propos, page de notations, index,
  bibliographie.
- `td.md` (`TD1`–`TD9`), `slides.md` (`SL1`–`SL7`), `exam.md` (`EX1`–`EX7`).
- `methode.md` — conduite d'une passe.
- `template.md` — les révisions demandées au template LaTeX (proposition).

### Corrigé par rapport aux documents d'origine

- « une vraie aparté » → « un vrai aparté » (*aparté* est masculin).
- `C2` ne dit plus « aligner les exceptions sur la majorité » : le `grep` mesure,
  l'auteur tranche, et une notation minoritaire peut être la juste.
- `C3` : `\Im` n'existe pas dans le template (c'est le `\Im` de LaTeX, partie
  imaginaire) ; la macro est `\im`. `\ker` → `\Ker`.
- `C4` : `` ``…'' `` produit des guillemets **anglais**, pas français. La règle
  disait le contraire.
- `C4` : la règle du `~:` est inversée — babel-french gère seul l'espace avant
  les deux-points, le `~` est sans effet.
