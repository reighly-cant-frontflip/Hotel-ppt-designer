# Ajouter un groupe à la bibliothèque

> Procédure de production pour la bibliothèque `brands/`. Elle suppose que le pilote (Accor) est
> terminé et que ses leçons sont intégrées (`docs/03`, section « Pilote Accor »).

## Répartition des rôles

| Étape | Qui | Livrable |
|---|---|---|
| 1. Choisir le périmètre (groupe, plateforme de réservation ou marque précise) et l'URL | contributeur | ligne 2-3 de `PARAMETRES.md` |
| 2. Copier le CSS : bloc `:root` + règles `body`, `h1`–`h6` (F12) | contributeur | texte brut, en local |
| 3. Joindre la charte PDF si elle est **publique** | contributeur | lien ou fichier, en local |
| 4. Lancer `scripts/extract_css_tokens.py … --url … --date …` | Claude | brouillon de tokens |
| 5. Rédiger `DESIGN.md` sourcé + `Do's and Don'ts` + `Known Gaps`, lint, `preview.html` | Claude | `brands/<groupe>/DESIGN.md`, `preview.html` |
| 6. Lister les conflits entre sources, une question à la fois | Claude | tableau « Conflits » de `SOURCES.md` |
| 7. Trancher | contributeur | décision datée |
| 8. Créer le design system dans Claude / Artifacts et tester (`docs/02`, `docs/05`) | contributeur | statut 🔓 → ✅ |

## Copier le CSS avec F12 — pas à pas

1. Ouvrir la page d'accueil du site retenu dans Chrome ou Edge, puis **F12**.
2. Onglet **Elements** : cliquer sur la balise `<html>` ; dans le panneau **Styles**, repérer la
   règle `:root` (souvent tout en bas). Cliquer sur le lien du fichier à droite de la règle.
3. Dans l'onglet **Sources** qui s'ouvre, le CSS est souvent minifié : cliquer sur `{}` (*pretty
   print*), puis copier le bloc `:root { … }` entier.
4. Revenir à **Elements**, cliquer sur `<body>` puis sur un titre visible (`h1`, `h2`…) : copier
   les règles qui portent `font-family`, `font-size`, `font-weight`, `color`, `background-color`.
5. Coller le tout dans un fichier texte `theme-<groupe>.css`, noter l'URL et la date du jour.

⚠️ « Enregistrer la page sous… » ne suffit pas (leçon n° 1 du cas d'origine). Les sites de groupe
chargent souvent plusieurs feuilles de style : si `:root` ne contient pas de couleurs, chercher
aussi les variables sur `body` ou sur une classe de thème (`.theme-…`, `[data-brand]`).

## Polices sous licence

Les grands groupes utilisent presque tous des polices propriétaires. Règles :

1. `DESIGN.md` garde **toujours le nom de la police officielle** (`fontFamily`, première position), même quand elle n’est pas utilisée.
2. **Par défaut, la production se fait en Google Fonts.** Pour chaque famille officielle :
   - **identique** : la même famille est publiée sur Google Fonts → elle est utilisée telle quelle (pile `"Officielle, sans-serif"`) ;
   - **similaire** : sinon, le substitut Google Fonts le plus proche de dessin (même classification : serif / sans / condensée ;
     même graisse disponible ; chasse comparable), en deuxième position de la pile (`"Officielle, Substitut, sans-serif"`).
   Les design systems, decks et designs chargent la famille Google Fonts retenue, jamais la police officielle.
3. La sous-section `### Polices de substitution` explique chaque choix (« <Officielle> est
   propriétaire. Substitut : <Libre>, parce que… »).
4. Le tableau « Polices » de `SOURCES.md` indique, par rôle : la police officielle, la famille Google Fonts retenue,
   la correspondance (**identique** / **similaire**), la licence et la source.
5. Distribuer uniquement les substituts libres et polices libres utilisés, en TTF statiques sous `fonts/<famille>/`, avec leur véritable OFL.txt ; jamais de fichier propriétaire ni variable. Les assets A sont générés.
6. Le choix du substitut est une décision : Claude propose, le contributeur valide.
7. **Export PowerPoint depuis Artifacts** : toute famille retenue (officielle libre ou substitut) doit être publiée sur
   Google Fonts et absente de la liste des familles à nom réservé du type Slides (ex. IBM Plex Sans, Playfair Display,
   Lora, Source Serif 4, Libre Baskerville, Quicksand, Domine, Bitter) ; sinon l’export PPTX ne l’emporte pas et le
   lecteur verrait une police de repli. Choisir un autre substitut proche dans ce cas (docs/02 § Polices).
   Cela vaut aussi pour une famille **identique** à nom réservé : on prend alors la famille similaire la plus proche hors liste,
   et la correspondance est notée « similaire (identique à nom réservé : <Famille>) ».

## Grammaire de mise en page : partir de la culture du groupe

Couleurs et polices ne suffisent pas : deux groupes recolorés sur la même mise en page se confondent.
Chaque groupe reçoit donc sa propre grammaire, déduite de sa culture et de son image.

1. **Lire l'image du groupe** dans ses supports publics : présentations investisseurs, rapport annuel,
   pages corporate. Noter comment il ouvre (photo, aplat, typographie), comment il annonce un chapitre,
   comment il met un chiffre en avant, ce qu'il évite.
2. **Résumer le caractère en trois ou quatre mots** et les écrire dans DESIGN.md, § Atmosphère visuelle
   (sous Overview). Exemples validés : IHG confiant et direct ; Accor moderne et dynamique ;
   Marriott discret et haut de gamme, posé et rigoureux.
3. **Choisir un seul élément signature**, cohérent avec ce caractère et, si possible, avec une forme
   observée sur le site (ex. l'arrondi pilule d'Accor). Le réserver à quelques pages.
4. **Définir dix gabarits** qui précisent les sept gabarits communs : couverture, sommaire, intercalaire,
   indicateurs, tableau, graphique, affirmation, comparaison, tableau de résultat, décisions. Chacun dit
   ses mesures sur le canevas 1920×1080 ; le graphique a un style propre au groupe.
5. **Fixer le rythme et les interdits** : alternance des fonds, nombre de pages de suite au même gabarit,
   usages réservés d'une couleur, éléments à ne jamais reprendre (logo, monogramme, motif de marque).
6. **Vérifier la différence** : mettre la maquette à côté des groupes existants (même rapport, mêmes pages).
   Si on peut confondre deux groupes sans lire le titre, revoir l'élément signature.
7. **Faire valider** la maquette par le contributeur, puis l'inscrire dans DESIGN.md (§ Grammaire de mise
   en page, avec aperçus dans `docs/images/<groupe>-grammaire-*.png`) et dans le design system
   (composants `Layout*`, groupe « Mises en page »).

Ces lectures sont des choix du dépôt, pas des prescriptions du groupe : les dire comme telles.

## Critères de sortie d'un groupe

- `PARAMETRES.md`, `SOURCES.md`, `DESIGN.md` présents ; `python scripts/verifier_depot.py` sans erreur.
- Aucune valeur de `DESIGN.md` sans source ni date.
- `npx @google/design.md lint` : 0 erreur ; `preview.html` généré et relu (commité avec le groupe).
- Tous les conflits tranchés ou listés dans `Known Gaps`.
- § Atmosphère visuelle et § Grammaire de mise en page remplis et validés ; maquette distincte des autres groupes.
- Un rapport de `templates/rapports/` généré dans Artifacts / Slides, exporté en PPTX et PDF, et contrôlé.
- Test du chemin A en environnement propre réussi (`docs/05`) → statut `teste` (✅). Le `.potx` incorporé (chemin C) est facultatif.


## Complément v3

Les chemins A/B/C sont décrits en tête du README et du SKILL. Le chemin A utilise désormais Claude / Artifacts en priorité (Slides pour les rapports, Design pour les visuels). Claude Design autonome est un recours limité, après constat d’une limite et vérification de la fonction requise ; voir docs/02.
Le pack A est désormais généré dans brands/<groupe>/exports/upload-claude-design/ ; ne pas maintenir de copie manuelle.
Exception à l’ancienne interdiction générale des polices : seules les TTF statiques SIL OFL 1.1 avec leur OFL.txt sont distribuées. Aucun fichier propriétaire ni logo.
Les versions variables ne sont pas admises. Les exports se reconstruisent depuis le YAML DESIGN.md et les références de Slides.
Avant publication publique : sources complètes, licence des polices, lint officiel et test du chemin A en environnement propre (la copie PowerPoint incorporée du chemin C est facultative depuis le 2026-11-25).
