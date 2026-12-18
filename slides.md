<!-- LTeX: language=fr-FR -->

# Règles de rédaction — transparents

Support `beamer` + `\usepackage{ocots}` (le support est déduit de la classe).
Prérequis : [`communes.md`](communes.md).

> **État.** `SL1`–`SL11` sont toutes relues avec l'auteur et éprouvées sur
> `mesure-integration`. `SL12`–`SL16`, et les variantes de `SL2`, `SL5` et
> `SL10`, sont **proposées** : elles viennent du guide des transparents de
> `controle-optimal`, où elles sont appliquées, et restent à relire avec
> l'auteur.

### Deux façons de faire des transparents

Un cours choisit l'une des deux, une fois pour toutes, et le dit dans son guide :

| | **Les transparents reprennent le poly** | **Les transparents choisissent** |
|---|---|---|
| Exemple | `mesure-integration` | `controle-optimal` |
| Contenu | tous les résultats, dans l'ordre du poly | ce qui porte le discours ([SL12](#sl12--un-discours-pas-un-déroulé)) |
| Numérotation | celle du poly ([SL2](#sl2--viser-une-numérotation-identique-au-polycopié)) | boîtes non numérotées, titrées ([SL2](#variante--boîtes-non-numérotées)) |
| Preuves | complètes, fractionnées s'il le faut ([SL5](#sl5--preuves-en-transparent--un-choix-de-cours-une-seule-bonne-façon)) | courte, idée ou renvoi ([SL5](#variante--courte-idée-ou-renvoi)) |
| Manipulation | une par section ([SL10](#sl10--un-temps-de-manipulation-par-section)) | au plus deux par chapitre ([SL10](#variante--au-plus-deux-par-chapitre)) |

Les règles sans variante valent pour les deux.

Identifiants : `SL1`, `SL2`, … (voir [`README.md`](README.md#citer-une-règle--épingler-la-version)).

---

## SL1 — Le polycopié est la référence, dans un seul sens

**Tout ce qui est dans les transparents doit se retrouver dans le polycopié.
L'inverse n'importe pas** — le poly peut être plus riche, les transparents sont
une sélection.

C'est la règle qui structure les passes d'harmonisation : on inventorie ce qui
est en slide et absent du poly, et on le remonte dans le poly (jamais l'inverse).
Les notations et le vocabulaire suivent le poly (règle
[C2](communes.md#c2--cohérence-terminologique-et-notationnelle)).

### Ce que les transparents ont le droit de retirer

| Retiré | Gardé |
|---|---|
| les **preuves**, si le cours choisit de les renvoyer au poly (règle [SL5](#sl5--preuves-en-transparent--un-choix-de-cours-une-seule-bonne-façon)) | tout **énoncé** |
| les **corrigés** d'exercices | les **définitions** |
| les développements secondaires | la **progression** du cours |

## SL2 — Viser une numérotation identique au polycopié

**Objectif** : la Définition 2.3 des transparents est la Définition 2.3 du
polycopié. Même découpage en sections, mêmes numéros de définitions, de
théorèmes, de propositions.

C'est ce qui permet à un étudiant de passer de l'un à l'autre pendant le cours,
et à l'enseignant de dire « c'est la définition 2.3 » sans préciser laquelle des
deux numérotations.

**C'est un objectif, pas une contrainte absolue** — il n'est pas toujours
tenable, et les retraits autorisés par [SL1](#sl1--le-polycopié-est-la-référence-dans-un-seul-sens)
ne le mettent pas en péril, puisqu'ils ne portent pas sur des objets numérotés
(une preuve retirée ne décale rien ; un corrigé d'exercice non plus). Ce qui le
met en péril, c'est **une définition présente d'un seul côté**, ou **un
découpage de sections différent**.

Quand l'écart apparaît, c'est le signe qu'une notion manque au poly — et
[SL1](#sl1--le-polycopié-est-la-référence-dans-un-seul-sens) dit dans quel sens
le combler.

### Variante : boîtes non numérotées

Quand les transparents **choisissent**, ils sautent des résultats et suivent
leur propre découpage : une numérotation propre aux transparents différerait
de celle du poly et induirait en erreur. On n'en met donc **aucune** :

- les boîtes sont **non numérotées** (`theorem*`, `definition*`…) et portent
  un **titre** (« Règle des multiplicateurs ») ;
- seul le **numéro de chapitre** est celui du poly ;
- on renvoie au poly **par le titre** du résultat, pas par son numéro.

[SL1](#sl1--le-polycopié-est-la-référence-dans-un-seul-sens) reste entière
pour le fond, avec une liberté : un énoncé peut être une **version simplifiée**
de celui du poly (cas particulier, hypothèses renforcées), pourvu qu'il soit
vrai. Les diapositives sur le cours lui-même (attendus, organisation,
évaluation) n'ont pas d'équivalent dans le poly.

## SL3 — Une idée par diapositive

Une diapositive porte **une** idée : un énoncé, un exemple, une étape de
raisonnement. Deux idées → deux diapositives. Un `slide` qui déborde est un
`slide` à couper, pas à réduire en corps 7.

### Une idée n'est pas une boîte

Deux objets **courts** qui forment une même idée vont sur la **même**
diapositive, séparés par un `\pause`
(règle [SL6](#sl6--pause--progression-pas-décoration)) :

- **une définition et celle qui s'en sert** aussitôt : *subdivision*, puis
  *fonction en escalier*. La seconde se lit mieux avec la première sous les
  yeux ;
- **deux exemples du même phénomène** : deux échecs du passage à la limite
  sous l'intégrale, l'un corrigé par Lebesgue, l'autre non.

La condition : les deux tiennent **sans compression**. S'il faut réduire la
police ou tasser les formules, on revient à la règle générale et on coupe.

À l'inverse, deux objets indépendants qui se suivent dans le poly ne se
regroupent pas pour remplir une diapositive : le lien doit être dans le
contenu, pas dans la mise en page.

La règle symétrique, pour une diapositive qui a trop de place, est
[SL9](#sl9--aérer-quand-la-place-le-permet).

## SL4 — Le transparent n'est pas le polycopié

Le texte d'un transparent est **télégraphique** ; la narration est **orale**.
Conséquence : les règles d'amorce et de reprise du polycopié
([P3](poly.md#p3--une-phrase-damorce-motivée-avant-chaque-boîte) et
[P4](poly.md#p4--un-résultat-qui-nest-pas-exploité-na-pas-été-posé)) **ne s'appliquent
pas** ici — c'est l'enseignant qui fait la liaison.

En revanche, la règle
[P2](poly.md#p2--pas-de-blocs-isolés-ou-enchaînés-sans-texte) survit sous une
autre forme : **une suite de boîtes sans titre ni fil visible** reste illisible
en projection. Le fil passe par les titres de diapositives — l'environnement
`slide{titre}` (pas `frame` nu) est ce qui les porte.

Deux boîtes qui se suivent sous un même `slide{titre}` (ou une `frame{titre}`)
ne constituent donc pas un enchaînement P2 : le titre de la diapositive porte
le fil. Seule une suite de boîtes sans titre, dans une `frame` nue, reste visée.

### Le corpus

Mesuré sur `mesure-integration` : **176 `slide` titrées contre 62 `frame`
nues** (74 %). Les `frame` nues ne sont pas des titres oubliés — toutes
partagent le même profil (`\vfill`, `\large`, `\vspace` en ouverture) : ce
sont les pages de titre et les diapositives de transition (« Le but de ce
chapitre est de… »), une catégorie à part qui n'a pas vocation à porter de
titre au sens de cette règle.

> **En attendant la révision du template.** Porter cette distinction par
> deux mécanismes (`slide` / `frame` nu) plutôt que par un seul avec titre
> optionnel est demandé au
> [chantier 6](template.md#chantier-6--un-seul-environnement-de-diapositive-titre-optionnel).

## SL5 — Preuves en transparent : un choix de cours, une seule bonne façon

**Inclure les preuves en slides ou non dépend du cours.** Certains renvoient
au polycopié et gardent l'idée ; d'autres — c'est le choix de
`mesure-integration` — veulent les preuves présentes, complètes. Cette règle
ne tranche pas ce choix, elle porte sur **ce qu'on fait une fois le choix
pris**.

**Une preuve qui tient sur une diapositive** : elle y va. **Une preuve qui
déborde** : elle se **fractionne** (`proofbegin` / `proofmiddle` / `proofend`),
jamais compressée en corps 7 pour tenir sur une seule — c'est le cas
particulier de [SL3](#sl3--une-idée-par-diapositive) appliqué à la preuve.

### Le corpus

`mesure-integration` fractionne largement : **40 preuves sur ~111** (36 %)
utilisent `proofbegin`/`proofmiddle`/`proofend`. Cohérent avec le choix du
cours — preuves gardées en entier, réparties sur autant de diapositives que
nécessaire plutôt que raccourcies.

### Variante : courte, idée ou renvoi

Quand les transparents **choisissent**, chaque preuve reçoit l'un de trois
traitements :

- **courte et éclairante** : elle est donnée (quelques lignes) ;
- **longue** : elle est remplacée par son **idée**, ou une version
  synthétique (ingrédients, schéma, figure) ;
- **sans apport** pour la compréhension : elle est **sautée**, avec un renvoi
  (« Preuve : voir le polycopié »).

On ne fractionne pas une preuve sur plusieurs diapositives, sauf si elle est
signalée en bonus ([SL16](#sl16--le-bonus-est-signalé)). Dire **de quoi la
preuve a besoin** (« repose sur l'application ouverte ») est souvent plus utile
que la preuve elle-même ([SL12](#sl12--un-discours-pas-un-déroulé)).

## SL6 — `\pause` : progression, pas décoration

On découvre progressivement ce qui doit être **commenté** au fur et à mesure, ou
ce dont la surprise sert (un contre-exemple, un résultat inattendu). On ne met
pas de `\pause` sur une liste que l'on lit intégralement.

**L'emploi type : le second objet d'une paire** regroupée par
[SL3](#une-idée-nest-pas-une-boîte). On commente le premier, puis on découvre
le second, qui s'appuie sur lui ou le prolonge.

**Autre emploi type : la réponse d'un temps de manipulation**
([SL10](#sl10--un-temps-de-manipulation-par-section)). L'invite reste seule le
temps de la réflexion, la réponse vient ensuite.

La remise à zéro des compteurs entre deux `\pause` est gérée par le support du
template — ne pas la bricoler dans le document. Vérifier dans le PDF que la
numérotation des boîtes est la même sur chaque étape de la diapositive.

> **Peu de prise dans le corpus.** Zéro `\pause` sur `mesure-integration`, les
> 8 chapitres, avant la relecture du chapitre 1 (2026-09), qui introduit les
> premières paires de SL3.

## SL7 — Figures lisibles en projection

Une figure de transparent n'est pas une figure de polycopié rétrécie :
épaisseurs de trait, taille des étiquettes et contraste se règlent **pour la
projection**. Vérifier en plein écran, pas dans l'aperçu.

Les figures des transparents vivent dans le dossier du chapitre
(`slides/chapitreN/figures/`) — une figure partagée avec le poly se **copie**,
elle ne se référence pas par un chemin relatif qui traverse les dossiers.

### Le corpus

Clean sur `mesure-integration` : tous les chemins de `\includegraphics` sont
des noms de fichiers simples, aucune traversée de dossier. `figures/` existe
dans les chapitres qui ont des images (1, 2, 3, 4, 8) ; 5, 6, 7 n'en ont
aucune — cohérent, pas une absence à corriger.

## SL8 — Le thème est un réglage global

`theme=ocots` par défaut ; `legacy-dark` reste disponible pour la projection.
Le choix se fait **au préambule**, une fois. Pas de couleur posée à la main dans
le corps d'une diapositive (`\slidecolor` existe pour changer la couleur
d'en-tête d'une série).

**Même principe pour la page de titre** : `\slidetitlepage` fournit le
mécanisme (logo via `\ocotslogos`, mis à jour si l'établissement change), on
ne le recompose pas à la main.

### Le corpus

Couleurs : clean — zéro `\textcolor`/`\color` posé à la main dans le corps
des diapositives, `theme=ocots` partout.

Page de titre : **6 chapitres sur 8** appellent `\slidetitlepage`.
`chapitre1` et `chapitre4` la recomposent entièrement, logo en dur
(`\includegraphics{Logo-toulouse-inp-N7.png}`) au lieu de `\ocotslogos` — si
l'établissement change, ces deux pages ne suivront pas. `chapitre1` a une
raison réelle (un QR code que `\slidetitlepage` ne sait pas accueillir) ;
`chapitre4` copie ce contournement sans en avoir besoin.

> **En attendant la révision du template.** L'absence de point d'extension
> dans `\slidetitlepage` est demandée au
> [chantier 7](template.md#chantier-7--un-hook-dans-slidetitlepage).

## SL9 — Aérer quand la place le permet

Symétrique de [SL3](#sl3--une-idée-par-diapositive) : on ne tasse pas ce qui a
de la place. Une diapositive qui ne porte qu'un objet court (une remarque, un
petit exemple) n'a pas à garder la mise en page compacte d'un paragraphe de
polycopié. On **aère les mathématiques** :

- une formule sur laquelle on s'arrête sort du texte, **en display** ;
- les étapes d'un calcul ou d'une chaîne d'arguments vont sur des **lignes
  distinctes** ;
- les phrases qui portent des idées différentes sont **séparées** par un
  espace vertical.

Aérer n'est pas rallonger : le texte reste télégraphique
([SL4](#sl4--le-transparent-nest-pas-le-polycopié)). On change la disposition,
pas le contenu.

## SL10 — Un temps de manipulation par section

Chaque section propose **au moins un** moment où les étudiants manipulent
eux-mêmes une définition que l'on vient de poser. Deux formes :

- **« Exercice : le démontrer. »** Une preuve courte, **une seule idée**,
  faisable en quelques minutes pendant le cours : vérifier les axiomes d'une
  tribu ou d'une mesure, déduire une propriété d'une définition.
- **« Qu'allons-nous montrer ? »** L'énoncé demande une stratégie plutôt qu'un
  calcul. Les étudiants ne font pas la preuve : ils réfléchissent une trentaine
  de secondes à *ce qu'il faut montrer*, souvent en appliquant une méthode du
  cours.

La réponse vient **après** le temps de réflexion, sur la même diapositive :
après un `\pause`, ou en remplaçant l'invite (`\only<1>` pour l'invite,
`\only<2>` pour la réponse). L'invite est bien visible (centrée, en gros), pour
marquer l'arrêt.

### Choisir l'exercice

On le prend dans le poly (résultat, exemple ou exercice) : un énoncé qui se
démontre en **manipulant directement** une définition, ou en appliquant **une**
méthode du cours. Ce qui demande plusieurs idées, un calcul long ou une astuce
reste au TD.

Les exemples types, pris dans `mesure-integration` (chapitre 2) :

| Invite | Énoncé | Ce qu'on attend |
|---|---|---|
| Qu'allons-nous montrer ? | $\sigma(\mathcal{C}) = \mathcal{B}(\mathbb{R})$, $\mathcal{C}$ les intervalles ouverts | $\mathcal{C} \subset \sigma(\mathcal{O})$ et $\mathcal{O} \subset \sigma(\mathcal{C})$ |
| Exercice : faire la preuve. | l'image réciproque d'une tribu est une tribu | vérifier les trois axiomes (formules de Hausdorff) |
| Exercice : le démontrer. | une application continue est borélienne | $f^{-1}(\mathcal{O}_2) \subset \mathcal{O}_1 \subset \sigma(\mathcal{O}_1)$ |
| Exercice : le démontrer. | $\mu \in \{0, 1\}$ sur la tribu des parties dénombrables ou co-dénombrables | $\mu(\emptyset) = 0$ et $\sigma$-additivité |

### Ce qu'il ne faut pas faire

Un temps de manipulation ne se remplace pas par « Laissée en exercice. Voir
TD. » ni par une idée de preuve déjà rédigée sous l'énoncé : dans les deux cas,
l'étudiant n'a plus rien à chercher en séance. C'est ce qui se perd le plus
facilement lors d'une réécriture des transparents — la relecture vérifie qu'il
en reste au moins un par section.

### Variante : au plus deux par chapitre

Quand les transparents **choisissent** et que l'évaluation porte sur les
exercices plutôt que sur les preuves, les temps de manipulation sont **au plus
deux par chapitre**. Ils portent sur un **geste attendu**, donc un calcul
(écrire une équation, un gradient, lire un énoncé), plutôt que sur une preuve.
On les prend parmi les exercices du poly, ils tiennent en quelques minutes, et
la mise en scène ne change pas : l'invite seule, puis la réponse après
`\pause`. Les questions éclair ([SL15](#sl15--questions-éclair-à-main-levée))
s'y ajoutent.

## SL11 — `\emphB` marque une hypothèse à ne pas oublier

Dans le texte d'une diapositive, `\emphB{…}` sert à attirer l'attention sur
une **hypothèse à ne pas oublier** : « deux à deux disjoints »,
« $\sigma$-finies », « positive », « intégrable », « à valeurs dans
$[0,+\infty]$ », etc.

Il ne sert pas à marquer une conclusion ni un terme déjà défini. Une conclusion
ou une emphase ordinaire utilise `\emph{…}` ou du texte normal ; un terme défini
garde `\keyword{…}` conformément à [C4](communes.md#c4--typographie).
L'invite `\invite` reste l'autre usage prévu de la couleur dans une
présentation.

Ne pas imbriquer `\textbf` dans `\emphB` : la couleur et la graisse sont deux
signaux différents, et le renforcement visuel n'est pas nécessaire.

Le sens d'un `\emphB` relève de la relecture ; le gras imbriqué se vérifie :
`grep -rn '\\emphB{\\textbf' --include='*.tex' .`

## SL12 — Un discours, pas un déroulé

Quand les transparents **choisissent**, ils **racontent comment on arrive aux
résultats importants** ; ils ne déroulent pas le poly. Pour une notion ou un
résultat central, l'ordre type est :

1. **un exemple traité à la main**, qui montre la situation, une limite ou un
   besoin ;
2. **l'énoncé**, hypothèses comprises ([SL11](#sl11--emphb-marque-une-hypothèse-à-ne-pas-oublier)),
   éventuellement simplifié ([SL2](#variante--boîtes-non-numérotées)) ;
3. **de quoi la preuve a besoin**, sans forcément la suivre
   ([SL5](#variante--courte-idée-ou-renvoi)) ;
4. **le résultat au travail** sur un exemple, et quand c'est éclairant, ce qui
   se passe quand **une hypothèse fait défaut** (un ou deux cas, pas tous) ;
5. **généraliser pas à pas**, chaque étape disant ce qu'elle ajoute ;
6. **les liens** avec d'autres domaines : c'est le moment où l'on « montre des
   choses », ils ont leur place même sans résultat à retenir.

On ne montre **pas** tous les résultats ni tous les exemples : un résultat du
poly peut être sauté, cité d'une phrase ou ramené à un exemple. La boussole
est la liste des **objectifs** du cours (ce que l'on attend des étudiants),
écrite dans son guide : une diapositive qui n'en sert aucun n'a pas sa place.

Un **fil rouge** porte souvent le discours : un exemple qui revient d'une
section à l'autre, le titre portant son nom (« Deux variables réelles,
suite »).

## SL13 — Un titre qui dit ce qu'il faut retenir

Le titre d'une diapositive de contenu est **une phrase qui dit ce qu'il faut
en retenir** : « Le multiplicateur devient une fonction du temps » plutôt que
« Une loi de commande ». La suite des titres d'un chapitre raconte alors son
discours ; **on la relit seule** pour le vérifier.

Les ouvertures, sommaires et diapositives d'organisation gardent un titre de
thème.

La suite des titres se mesure, la relecture juge :
`grep -n '\\begin{slide}' slides/*.tex`.

## SL14 — Ouverture et « À savoir faire »

Un chapitre s'**ouvre** sur une diapositive sans titre qui dit, en une phrase
et une formule, ce qu'il apporte, puis sur le sommaire.

Il se **clôt** sur « **À savoir faire** » : la liste des **gestes attendus**
(« écrire l'équation adjointe d'un problème discret »), chacun renvoyant aux
exercices du poly qui le font travailler, **par leur intitulé** (pas par leur
numéro, qui peut changer). C'est ce qui dit aux étudiants sur quoi ils seront
évalués.

## SL15 — Questions éclair, à main levée

Une **question éclair** est une question à choix, posée en trente secondes
(« ce problème est-il de Mayer ? », « que vaut $p_N$ ? »), à main levée. Au plus
**trois ou quatre par chapitre**, en plus des temps de manipulation
([SL10](#sl10--un-temps-de-manipulation-par-section)). Elles préparent la
partie à choix multiples d'un examen.

Même mise en scène que l'invite : la question et les choix, puis la réponse
après `\pause`.

## SL16 — Le bonus est signalé

Ce qui va **au-delà de l'attendu** (un lien, une preuve plus longue, un
résultat d'ouverture) peut être montré, mais il est **signalé comme bonus**
dans le titre ou le sourcil. Les étudiants savent que ce n'est pas exigé, et
l'enseignant sait quelles diapositives sauter quand le temps manque.

