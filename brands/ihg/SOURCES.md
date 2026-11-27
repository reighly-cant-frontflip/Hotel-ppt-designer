---
groupe: "IHG"
dossier: "ihg"
version: "0.1"
statut: "brouillon"
readiness: "ready"
date_extraction: "2026-11-25"
url_reference: "https://www.ihgplc.com/en"
type: "corporate : CSS en ligne lu le 2026-11-25"
---

# Sources — IHG Hotels & Resorts, site corporate

Périmètre Groupe confirmé par l’utilisateur. **Données de pages web uniquement ; aucune charte PDF publique trouvée.**

## Provenance et dates

Lecture dans un navigateur réel (panneau navigateur de Claude) le 25 novembre 2026, fenêtre émulée à 1440×900 : styles calculés des éléments visibles, surfaces de fond et longueurs de texte par couleur, règles CSS chargées.
Pages : https://www.ihgplc.com/en, /en/about-us, /en/about-us/our-strategy.

## Sources collectées

| ID | Source | Rôle / limite |
|---|---|---|
| C1 | https://www.ihgplc.com/stylesheets/ResourceHandlermergeall.css (revision 2e676236-ef2c-4c7f-8327-3e920a9d8bbb) — 460 310 caractères, SHA-256 13ab4c3b247ca03cc23f6c63c37740512ef5869d1e3ee086203b9f0a405d37f5 | Variables --color-*, --font-*, règles h1, .background-grey, .link-button, filets |
| W1 | Styles calculés, accueil à 1440px | Échelle desktop, couleurs des titres, surfaces |
| W2 | Styles calculés, À propos et Stratégie | Chapeau 22px, fonds gris chaud |

Les fichiers CSS et les webfonts ne sont pas redistribués.

## Valeurs relevées

| Sujet | Observation | Retenu |
|---|---|---|
| Bleu profond | .brands-panel-inner, .quote__content, .c-brands-bar__rewards ; plus grand aplat coloré de l’accueil | primary #1F4456 |
| Orange | h1/h2 (rgb 232,84,44), .link-button, .border::after 2px | accent #E8542C |
| Gris chaud | .background-grey, .landing-banner__box | surface-grey #F0EEED |
| Texte | body color rgb(0,0,0) ; secondaire rgb(112,115,114) | text-dark #000000, text-muted #707372 |
| Fond | body background-color rgb(255,255,255) | background #FFFFFF |
| Titres | GraphikWideRegular 400 : h1 40px, h2 32px/36px, h3 28px/30px ; cartes 20px/30px 500 | h1–h3, card-title |
| Chiffre clé | GraphikWideRegular 400 60px/66px (« 7,186 hotels ») | number-big |
| Corps | GraphikRegular 400 16px/26px ; chapeau 22px/30px ; libellés 14px/18px majuscules, 2px | body, lead, label |

Couleurs de marques du portefeuille exclues (ex. #00263A dans .o-hotel-indigo, #002D72).

## Polices

| Rôle exporté | Police officielle (site) | Famille Google Fonts retenue | Correspondance | Licence | Fichier fourni (chemin C) |
|---|---|---|---|---|---|
| Titres, accent, KPI | Graphik Wide Regular, 400 (Commercial Type, propriétaire) | Archivo, largeur 125, 400 | similaire (hors liste à nom réservé) | SIL OFL 1.1 | ArchivoExpanded-Regular.ttf |
| Corps, tableaux | Graphik Regular, 400 (Commercial Type, propriétaire) | Inter, 400 | similaire (hors liste à nom réservé) | SIL OFL 1.1 | Inter-Regular.ttf |

Noms officiels conservés en tête de pile ; l’utilisateur licencié peut installer Graphik. Révisions et SHA-256 des substituts dans fonts/PROVENANCE.json.

## Conflits et choix

- Titres orange sur le site, bleu profond dans les slides : choix du dépôt pour la lisibilité (orange 3,66:1 réservé au texte ≥ 24px et aux filets).
- Graphik Wide en Google Fonts : Archivo à largeur 125 ; à vérifier à l’export PPTX.

## Sources de l'atmosphère visuelle

Supports consultés pour la section « Atmosphère visuelle » et la grammaire de mise en page de DESIGN.md (26 novembre 2026). Lecture d'ambiance seulement : **aucune couleur, police ni taille n'en est tirée** ; les tokens restent ceux du CSS ci-dessus.

| Support | URL | Ce qui a été observé |
|---|---|---|
| Page « Results, reports and presentations » | https://www.ihgplc.com/prelims17 | index des présentations investisseurs |
| Investor Deck, novembre 2026 | https://www.ihgplc.com/~/media/Files/I/Ihg-Plc/investors/ihg-investor-deck-november-2026.pdf | ouverture sur des bandeaux de photos d'hôtels, aplats francs, grands chiffres |

## Historique des tests

| Date | Chemin | Environnement | Assets | Résultat |
|---|---|---|---|---|
| 2026-11-25 | A — Artifacts : design system + Slides | Compte de l'auteur, pas un environnement propre | DESIGN.md v0.1, Archivo Expanded (largeur 125) + Inter par lien Google Fonts | ✅ Rendu : design system « IHG — style non officiel » (tokens, README, 3 composants Slides, 3 bords, couverture) ; rapport mensuel propriétaire 7 slides sur demo/hotel-demo.csv, bord socle ; rendu local vérifié. Export PPTX à contrôler (largeur d’Archivo). |

Pas de test propre A, ni de test B ou Office C. Aucun statut teste.

## À terminer

Créer le design system et un rapport test dans Artifacts, vérifier l’export PPTX (largeur d’Archivo). Test propre du chemin A avant tout statut teste.
