# Workflow détaillé — 6 phases

> Extrait de la mise en œuvre réelle du cas d'origine (septembre 2026) : construction du DESIGN.md à
> partir du site public, puis production d'une présentation de 6 slides exportée en PowerPoint via
> Claude Design.

```
 UNE FOIS PAR MARQUE                                   À CHAQUE PRÉSENTATION
 ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
 │0 Paramè- │→ │1 Sources │→ │2 DESIGN  │→ │3 Règles  │→ │5 CONTENU │→ │6 Généra- │
 │  tres    │  │  réelles │  │   .md    │  │  slides  │  │   .md    │  │  tion    │
 └──────────┘  └──────────┘  └──────────┘  └────┬─────┘  └──────────┘  └──────────┘
                                                 ↓               ↑
                                        ┌──────────────────┐     │
                                        │4 Déploiement     │─────┘
                                        │  Artifacts       │  (design system publié,
                                        └──────────────────┘   réutilisé à chaque fois)
```

---

## Phase 0 — Paramètres de la marque

Créer `brands/<groupe>/` et y copier `templates/marque/PARAMETRES.template.md` (→ `PARAMETRES.md`)
et `templates/marque/SOURCES.template.md` (→ `SOURCES.md`). Si le dossier du groupe existe déjà,
sauter directement à la phase 5.

Questions à poser, une à la fois, dans cet ordre (la plus bloquante d'abord) :
1. Nom de la marque / du groupe et URL publique de référence.
2. Public cible des présentations (investisseurs, GMs, équipes opérationnelles, clients…).
3. Langue des supports.
4. Format d'export attendu (PowerPoint, PDF, HTML).
5. Polices : officielles libres ou propriétaires ? (les logos ne sont jamais dans le dépôt)
6. Qui relira le rendu (une personne qui connaît le style du groupe).

**Critère de sortie :** les champs de `PARAMETRES.md` sont remplis ou explicitement marqués « inconnu ».

---

## Phase 1 — Collecte des sources réelles

Ordre de préférence, du plus fiable au moins fiable :

| Rang | Source | Comment l'obtenir |
|---|---|---|
| 1 | Charte graphique officielle (PDF) | service marketing / marque |
| 2 | **Variables CSS `:root` du thème du site** | navigateur → Outils de développement (F12) → onglet *Sources* ou *Réseau* → fichier CSS du thème → copier le bloc `:root { … }` et les règles `body`, `h1…h6`, boutons |
| 3 | Fichiers de police (TTF/OTF) | charte, ou Google Fonts si la police y est publiée |
| 4 | Logo (SVG de préférence) | service marque, avec autorisation d'usage |
| 5 | Captures d'écran du site / d'un support existant | pour le ressenti général, jamais pour les codes couleur |

⚠️ **Piège vécu :** « Enregistrer la page sous… » dans le navigateur ne suffit pas. Sur le cas
d'origine, les feuilles de style du thème n'étaient pas embarquées dans la sauvegarde ; seules les
métadonnées (favicon) étaient lisibles, et elles donnaient une couleur fausse. Il a fallu récupérer
le CSS réel du thème pour obtenir les vraies valeurs.

Chaque source est inscrite dans `SOURCES.md` avec son URL et sa **date de copie**. Les fichiers
bruts restent en local (`upload-<groupe>/`, ignoré par git). Procédure F12 détaillée :
`docs/04-ajouter-un-groupe.md`.

**Critère de sortie :** au moins une source de rang 1 ou 2 est disponible et datée.

---

## Phase 2 — Extraction du DESIGN.md

1. Si l'utilisateur fournit un fichier CSS : lancer `scripts/extract_css_tokens.py theme.css` pour
   obtenir un brouillon de tokens (couleurs, polices, tailles) ; ajouter `--url` et `--date` pour
   que la provenance figure en tête. Le script ne fait que lister ; il ne nomme ni ne classe.
2. Remplir `templates/marque/DESIGN.template.md` (→ `brands/<groupe>/DESIGN.md`) en deux couches :
   - **Front matter YAML** : les tokens (`colors` aux noms sémantiques, `typography`, `rounded`,
     `spacing`, `components`, `omitted`). Chaque valeur est commentée avec sa source.
   - **Prose**, dans l'ordre du format officiel : `Overview`, `Colors`, `Typography`, `Layout`,
     `Elevation & Depth`, `Shapes`, `Components`, `Do's and Don'ts`, puis les sections du dépôt
     `Slides` et `Known Gaps`.
3. Séparer dans les commentaires YAML ce qui est **CONFIRMÉ** (lu dans une source) de ce qui est
   **à trancher** (conflit entre deux sources).
4. Tout ce qui manque va dans `Known Gaps` — jamais comblé par une supposition.
4 bis. Police propriétaire : pile `fontFamily: "Officielle, Substitut, générique"` et
   sous-section « Polices de substitution » en prose ; substitut à faire valider (voir `docs/04`).
4 ter. Rédiger `## Do's and Don'ts` à partir des sources (les interdits de la marque).
4 quater. Contrôler : `npx @google/design.md lint brands/<groupe>/DESIGN.md` (0 erreur exigée ;
   un avertissement de contraste < 4,5:1 devient une règle « texte ≥ 24 pt » dans Do's and
   Don'ts), puis `python scripts/generer_apercu.py brands/<groupe>/DESIGN.md` et relire
   `preview.html`.
5. Présenter à l'utilisateur les écarts entre ses attentes et la réalité (sur le cas d'origine : fond beige et
   non blanc, terracotta mat et non orange vif, bleu CSS ≠ bleu favicon) et poser la question du
   conflit le plus bloquant.

Format de référence : la structure « tokens YAML + règles en prose » du format `design.md`
(google-labs-code), fournie comme source de référence à Claude ; vérifier les tokens repris dans le design system généré.

**Critère de sortie :** l'utilisateur confirme que DESIGN.md suffit pour commencer à designer.
Les Known Gaps restants n'empêchent pas de continuer.

---

## Phase 3 — Règles de présentation

Un site web et une salle de réunion n'ont pas les mêmes contraintes. Ajouter à DESIGN.md la section
`## Slides` du template :
- ratio 16:9 ;
- taille de texte minimale lisible au fond de la salle ;
- un seul chiffre clé mis en avant par slide ;
- rôle de chaque couleur sur une slide (fond, titre, accent) ;
- gabarits autorisés (titre, message + chiffre, visuel plein cadre, avant / après, conclusion) ;
- interdits (logos tiers dessinés, fausses interfaces, données réelles).

**Critère de sortie :** section `## Slides` présente et relue.

---

## Phase 4 — Design system dans Claude / Artifacts

Voir `docs/02-deploiement-claude-design.md`. Créer le design system depuis une conversation
avec DESIGN.md, polices chargées par Google Fonts (docs/02), sans logo ; relire les tokens et une slide test, puis le rendre
disponible selon les droits du compte. Priorité à Artifacts ; recours autonome uniquement pour
une limite constatée et une fonction qui y reste disponible.

**Critère de sortie :** design system sélectionnable dans Claude / Artifacts (publié si nécessaire pour l’équipe) ; une slide test générée respecte fond,
polices et accent.

---

## Phase 5 — Contenu prêt à mettre en page

Choisir le modèle dans `templates/rapports/` (rapport mensuel propriétaire, revue budgétaire,
point GM, suivi de projet, présentation libre). Dérouler sa **Partie A** (questions, une à la fois),
puis produire `CONTENU-<rapport>.md` avec **uniquement la Partie B** remplie. Leçons du cas d'origine :

1. **Écrire d'abord une version longue, puis couper.** La première version (trop de slides, trop de
   détail) a été rejetée ; la version retenue suit une logique de page produit :
   douleur → promesse → démonstration → preuve → appel à l'action.
2. **Supprimer du fichier tout ce qui ne doit pas être mis en page** (contenus candidats, sources,
   intentions). Écrire « ignorer » ne suffit pas : Claude Design peut en faire des slides en plus.
   Garder la version complète à part.
3. **Les consignes par slide (« À mettre en avant : … ») sont des consignes**, pas du texte à
   l'écran. Le dire explicitement en tête de fichier.
4. **Combler les trous avant l'upload** : date, signatures, coordonnées.
5. **Démo = cadres vides** pour captures d'écran, jamais d'interface simulée (le public la prendrait
   pour une vraie capture).
6. **Marques tierces en texte** (ex. référence client écrite en texte, pas de logo dessiné).

**Critère de sortie :** plus aucun `[À COMPLÉTER]` dans le fichier.

---

## Phase 6 — Génération et contrôle

1. Dans Claude, continuer la conversation ou ouvrir Artifacts → Slides, avec le design system du groupe actif.
2. Joindre `CONTENU-<rapport>.md` (et les captures si elles existent).
3. Coller `prompts/03-mise-en-page-deck.md` en adaptant le nombre de slides.
4. Itérer sur le rendu par petites demandes ciblées (une slide à la fois).
5. Exporter au format décidé en phase 0.
6. Dérouler `prompts/04-controle-qualite.md`.

**Critère de sortie :** checklist 100 % cochée.

---

## Annexe — Variante Claude Code (deck HTML)

Avant Claude Design, la même séparation forme / fond a été conçue pour Claude Code, avec quatre
fichiers pointés par un `CLAUDE.md` à la racine :

| Fichier | Rôle |
|---|---|
| `DESIGN.md` | identité visuelle, source unique de vérité |
| `design-system/` | base CSS 16:9, cinq gabarits, deux ou trois animations autorisées, navigation clavier (adapté de `zarazhangrui/frontend-slides`) |
| `SKILL` de génération | lire CONTENU.md → appliquer DESIGN.md → assembler → intégrer la vidéo → contrôler la lisibilité → exporter un PDF de secours |
| `CONTENU.md` | storyboard : message clé, texte à l'écran, visuel, durée orale par slide |

Sortie : un `deck.html` autonome + PDF de secours. À utiliser quand une vidéo intégrée ou des
animations fines sont nécessaires ; sinon Artifacts / Slides est le chemin prioritaire.


## Complément v3

Les chemins A/B/C sont décrits en tête du README et du SKILL. Le chemin A utilise désormais Claude / Artifacts en priorité (Slides pour les rapports, Design pour les visuels). Claude Design autonome est un recours limité, après constat d’une limite et vérification de la fonction requise ; voir docs/02.
Le pack A est désormais généré dans brands/<groupe>/exports/upload-claude-design/ ; ne pas maintenir de copie manuelle.
Exception à l’ancienne interdiction générale des polices : seules les TTF statiques SIL OFL 1.1 avec leur OFL.txt sont distribuées. Aucun fichier propriétaire ni logo.
Les versions variables ne sont pas admises. Les exports se reconstruisent depuis le YAML DESIGN.md et les références de Slides.
Avant publication publique : sources complètes, licence des polices, lint officiel et **test du chemin A en environnement propre réussi** (consigné dans SOURCES.md, Chemin « A », Environnement « propre », Résultat ✅). Depuis le 2026-11-25, la copie PowerPoint incorporée et les tests B/C ne bloquent plus la publication ; leur état est indiqué au lecteur.
