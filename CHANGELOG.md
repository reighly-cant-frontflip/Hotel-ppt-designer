# Changelog

## v1.0 — 2026-11-26

Première version publique.

- Trois groupes : Accor, IHG et Marriott International, chacun avec ses tokens sourcés (CSS public daté), ses polices Google Fonts (identiques ou substituts déclarés), son atmosphère visuelle et sa grammaire de mise en page en dix gabarits.
- Quatre modèles de rapports : rapport mensuel propriétaire, revue budgétaire, point GM, suivi de projet.
- Trois chemins : A (Claude, Artifacts / Slides, recommandé), B (IA générique), C (PowerPoint, `.potx`).
- Statut des trois groupes : `brouillon`, faute de test en environnement propre consigné à la publication.
- Dépôt publié sous le nom `hotel-ppt-designer` ; historique de développement condensé en une seule version.

## Nom du skill accepté à l'import — 2026-11-26

- Skill renommé `hotel-ppt-designer` : claude.ai refuse un nom de skill contenant « claude ».
- `verifier_depot.py` contrôle le nom du skill (minuscules, chiffres, tirets ; ni « claude » ni « anthropic »).

## Dépôt en français et en anglais — 2026-11-26

- README : présentation et avertissement en français et en anglais ; nouvel aperçu « Quick overview (English) ».
- SKILL.md et docs/05 : exemples de phrases de test en français et en anglais.

## Préparation de la v1.0 — 2026-11-26

- README réécrit : présentation en français et en anglais, image comparative des trois groupes, caractères et éléments signature, démarrage en trois minutes, limites des chemins B et C.
- SOURCES.md des trois groupes : supports consultés pour l’atmosphère visuelle (ambiance seulement, aucun token).
- docs/05 : fiche de test propre v1.0 et critère n° 10 (grammaire appliquée).
- Journal de livraison interne retiré du dépôt.

## Retrait de l'exemple d'origine ; fusion dans main — 2026-11-26

- Branche brands-ihg-marriott fusionnée dans main (IHG, Marriott, grammaires de mise en page).
- Exemple d'origine retiré du dépôt avant publication : dossier de marque, page de validation v3 et ses pièces jointes, mentions dans la documentation. Sauvegarde conservée hors dépôt.
- Tests : la marque d'origine est remplacée par une marque fictive (`tests/fixtures/marque-fictive/`), mêmes cas limites (graisse 800, italique, chiffres tabulaires, sept polices OFL).

## Grammaires de mise en page Accor et Marriott ; règle « culture du groupe » — 2026-11-26

- Accor (moderne, dynamique) : chiffres monumentaux en Red Hat Display Light, cadres photo en pilule, intercalaires photo à plaque bleue, colonnes à sommet arrondi, points sur piste.
- Marriott (discret, haut de gamme, posé et rigoureux) : photo à bord courbe, inversions blanc sur noir, tableau à en-tête noir, pont budget-réel ; socle sans filet corail depuis la v2.
- DESIGN.md des deux groupes : § Atmosphère visuelle et § Grammaire de mise en page ; aperçus `docs/images/<groupe>-grammaire-*.png` ; design systems avec dix composants `Layout*`.
- Règle permanente n° 9 du SKILL, méthode en sept étapes dans docs/04, sections ajoutées au gabarit DESIGN, prompt 03 qui applique la grammaire du groupe.
- IHG : la couverture suit la grammaire (mosaïque sur blanc) ; docs/04 aligné sur la publication fondée sur le chemin A.

## IHG : grammaire de mise en page et atmosphère visuelle — 2026-11-26

- Retour utilisateur : un seul gabarit répété, identique d'une marque à l'autre. Chaque groupe reçoit désormais une grammaire propre.
- IHG : section « Atmosphère visuelle » (Overview) et tableau « Grammaire de mise en page » (Slides) dans DESIGN.md : couverture mosaïque, sommaire photo, intercalaire orange, grille 2 × 2, tableau et panneau, barres d'écart, affirmation bleue, trio de chiffres, tableau sur gris, décisions en panneau. Aperçus dans docs/images/ihg-grammaire-1.png et -2.png.
- Design system IHG : composants de mise en page ajoutés (groupe « Mises en page »).

## IHG et Marriott : dossiers corporate v0.1 — 2026-11-25

- IHG : site ihgplc.com lu en ligne à 1440px ; bleu profond #1F4456, orange #E8542C, gris chaud #F0EEED ; Graphik Wide / Graphik (propriétaires, noms conservés) → Archivo Expanded / Inter (similaires).
- Marriott : page « About Marriott International » (option A, News Center écarté) ; noir encre #1C1C1C, taupe #968A83, corail décoratif #FF8D6B ; Swiss 721 (propriétaire, nom conservé) → Arimo (similaire).
- Polices OFL statiques avec provenance, exports A/B/C, aperçus, bords de slide (socle par défaut). Statut brouillon.

## Accor : bords de slide — 2026-11-25

- Pages de contenu avec bord bleu, choix du dépôt : **socle** (bandeau bleu en pied, défaut), **colonne** et **lisière** en options. Spécification et aperçus dans DESIGN.md (§ Bords de slide) et docs/images ; prompt 03 avec le choix du bord.
- Design system Accor et deck de test alignés (composants EdgeBase, EdgeSpine, EdgeSelvedge).

## Publication fondée sur le chemin A ; polices Google Fonts par défaut — 2026-11-25

- `--release` n’exige plus la copie PowerPoint incorporée (chemin C). Il exige statut testé, lint, sources et au moins un test du chemin A en environnement propre réussi dans l’historique des tests (nouveau contrôle `test_a_propre`).
- Polices : le nom officiel reste dans DESIGN.md ; la production utilise Google Fonts, famille identique si elle existe, sinon la plus proche. Tableau « Polices » de SOURCES avec colonnes Famille Google Fonts retenue et Correspondance. Accor : identique pour les deux familles.
- Conséquence documentée : chemins B et C sans polices incorporées affichent une police de repli tant que les TTF ne sont pas installées (README, docs/07).

## Chemin A sans installation de polices — 2026-11-25

- Dans Claude / Artifacts, les polices de marque se chargent par lien Google Fonts : affichage dans l’artifact, en présentation, dans le PDF, et emportées par l’export PowerPoint de Slides. Le lecteur n’installe rien.
- docs/02 (§ Polices), prompts 02/03, SKILL, workflow, gabarit DESIGN et README alignés ; design system Accor et deck de test passés en liens Google Fonts.
- Nouvelle règle docs/04 n° 7 : une famille de marque ou un substitut doit être sur Google Fonts et hors de la liste à nom réservé du type Slides.
- Les TTF OFL restent dans le dépôt pour le `.potx` du chemin C et la provenance.

## Accor v0.3 : CSS en ligne recoupé — 2026-11-25

- Lecture navigateur de https://group.accor.com/en : couleurs, familles, graisses, racine 10px/rem et tailles exportées identiques à l’archive du 2025-12-29.
- Seul écart : `.heading-4` desktop 2.8rem → 2.6rem (h4 = 26px, rôle non exporté). Tableau de comparaison et empreintes des feuilles CSS dans SOURCES.md.
- Générateur : archives .potx en ZIP_STORED, pour des octets identiques quelle que soit la bibliothèque zlib (zlib-ng signalait de faux « exports désynchronisés »). Exports régénérés, contenu inchangé.
- Premier essai de rendu du chemin A dans Artifacts : design system Accor et rapport mensuel propriétaire (7 slides, données fictives). Consigné dans SOURCES.md ; ce n'est pas un test en environnement propre.
- Statut toujours brouillon : export PPTX, incorporation des polices et tests propres A/B/C restent à faire.

## Accor : données web et exports provisoires — 2026-10-21

- Extraction de l’archive HTML/CSS corporate, commit du 2025-12-29 : bleu, deux ors, surfaces, Red Hat Display Light et Montserrat Regular ; aucune donnée ALL / Welcome ni PDF.
- Preuves de sélecteurs, contextes HTML et empreintes dans SOURCES.md (annexe de preuves CSS) ; CSS actuel non vérifié.
- Conversion explicite de la racine 10px/rem, deux TTF statiques OFL des auteurs et exports A/B/C synchronisés.
- Preview généré et modèle .potx provisoire ; incorporation Office et tests A/B/C restent à faire.

## Dossier Accor corporate — 2026-10-21

- Structure alignée sur le cas d'origine : spécification de recherche, paramètres, sources officielles, état de preview, fontes et dossiers PowerPoint / exports réservés.
- Périmètre Groupe confirmé ; données ALL / Welcome non utilisées comme charte corporate.
- Aucun token ou fichier de police inventé. État `readiness: research` : génération et publication bloquées jusqu’à collecte des sources brutes.
- Tests de blocage ajoutés ; aucun essai visuel ou statut testé revendiqué.

## Mise à jour du workflow — 2026-10-21

- Priorité à Claude / Artifacts : Slides pour les rapports, Design pour les autres visuels, design systems créés depuis la conversation.
- Claude Design autonome devient un recours ciblé après limite constatée et vérification de disponibilité ; fermeture officielle le 14 décembre 2026.
- README, skill, guides et prompts alignés ; sources officielles et droits requis dans docs/02.
- Aucun nouveau test visuel A/B/C revendiqué ; statuts des marques inchangés.


## v0.3.0 — 2026-10-04 (prototype privé)

- Chemins A/B/C ; conservation des cinq rapports Part A / Part B et de l’accompagnement A.
- Génération des exports depuis le front matter YAML existant et les références Slides.
- Sept dispositions PowerPoint et douze TTF statiques, six familles, licences et provenance.
- Contrôles de synchronisation/OFL/incorporation, lint officiel épinglé, données fictives et conventions financières.
- Le cas d'origine reste brouillon ; sources de marque, incorporation PowerPoint et tests propres A/B/C restent à compléter.


Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/). Versions : [SemVer](https://semver.org/lang/fr/).
Chaque groupe a en plus sa propre version et sa date d'extraction (`brands/<groupe>/SOURCES.md`).

## [Non publié]

### Modifié
- Structure en trois couches : méthode · `brands/<groupe>/` · `templates/rapports/`.
- Exemple d'origine déplacé dans `brands/` (hors bibliothèque).
- `templates/*.template.md` → `templates/marque/` ; `CONTENU.template.md` →
  `templates/rapports/presentation-libre.md`.
- `SKILL.md` : parcours rapide « rapport X au style Y », voie sans Claude Design, règles « style
  non officiel » et « polices : le nom, jamais le fichier ».
- `DESIGN.template.md` aligné sur le format officiel design.md (Google) : ordre des sections,
  ajout de Elevation & Depth, Shapes, Do's and Don'ts ; couleurs aux noms sémantiques ; polices
  propriétaires en pile `fontFamily` (officielle, substitut, générique) + sous-section « Polices
  de substitution » ; `fontFeature: "tnum"` pour les chiffres ; `omitted` pour les sections
  absentes ; composants de présentation `slide-title`, `kpi-number`, `table-highlight` ;
  gabarits tableau KPI et graphique simple ; emplacement de logo vide.
- DESIGN.md d'origine migré au format officiel (lint : 26 → 7 avertissements, 0 erreur).
- `scripts/extract_css_tokens.py` : options `--url` et `--date`.

### Ajouté
- Modèles de rapports : mensuel propriétaire, revue budgétaire, point GM, suivi de projet.
- `SOURCES.md` par groupe (sources datées, polices, conflits, historique des tests).
- `docs/04-ajouter-un-groupe.md`, `docs/05-tests-et-publication.md`.
- `scripts/verifier_depot.py` (contrôles, lint officiel `@google/design.md`, tableau du README).
- `scripts/generer_apercu.py` → `brands/<groupe>/preview.html` (palette, contrastes, typographie,
  composants, deux slides d'exemple fictives).
- `docs/02` : deux entrées de création du design system dans Claude Design (à vérifier au pilote).
- Avertissement FR / EN ; `.gitignore` bloque polices et logos.
- `brands/accor/` : pilote ouvert (sources à collecter).

## [0.1.0] — 2026-09
- Première version : méthode mono-marque issue du cas d'origine.
