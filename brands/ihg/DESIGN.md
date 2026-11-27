---
version: alpha
name: IHG-site-corporate-style-non-officiel
description: >
  Reconstitution du site corporate d'IHG Hotels & Resorts (ihgplc.com), lu dans un navigateur le
  25 novembre 2026 (styles calculés à 1440px et feuille ResourceHandlermergeall.css). Registre
  corporate sobre : fond blanc, grandes plages bleu profond, titres orange en Graphik Wide, corps
  Graphik. Polices officielles propriétaires remplacées par Archivo Expanded et Inter (Google Fonts).
  Style non officiel, sans logo ; couleurs des marques du portefeuille exclues.
colors:
  primary: "#1F4456"            # bleu profond : .brands-panel-inner, .quote__content ; plus grande aplat de la page d'accueil
  accent: "#E8542C"             # orange : h1/h2 du site, boutons .link-button, filets .border::after ; texte ≥ 24px seulement (3,66:1)
  background: "#FFFFFF"         # body background-color calculé
  text-dark: "#000000"          # body color calculé
  text-light: "#FFFFFF"         # texte sur primary et sur accent
  surface-grey: "#F0EEED"       # .background-grey, .landing-banner__box
  text-muted: "#707372"         # liens et textes secondaires du pied de page (4,79:1)
typography:
  # Valeurs calculées à 1440px. Polices officielles en tête de pile (nom seul), substitut libre ensuite.
  h1: {fontFamily: "Graphik Wide, Archivo Expanded, sans-serif", fontWeight: 400, fontSize: "40px", lineHeight: 1.2}
  h2: {fontFamily: "Graphik Wide, Archivo Expanded, sans-serif", fontWeight: 400, fontSize: "32px", lineHeight: 1.125}
  h3: {fontFamily: "Graphik Wide, Archivo Expanded, sans-serif", fontWeight: 400, fontSize: "28px", lineHeight: 1.07}
  card-title: {fontFamily: "Graphik Wide, Archivo Expanded, sans-serif", fontWeight: 500, fontSize: "20px", lineHeight: 1.5}
  number-big: {fontFamily: "Graphik Wide, Archivo Expanded, sans-serif", fontWeight: 400, fontSize: "60px", lineHeight: 1.1}
  lead: {fontFamily: "Graphik, Inter, sans-serif", fontWeight: 400, fontSize: "22px", lineHeight: 1.36}
  body: {fontFamily: "Graphik, Inter, sans-serif", fontWeight: 400, fontSize: "16px", lineHeight: 1.625}
  label: {fontFamily: "Graphik, Inter, sans-serif", fontWeight: 400, fontSize: "14px", lineHeight: 1.29, letterSpacing: "2px"}
  # Dérivé de body pour les tableaux : tnum est une règle du dépôt, pas une observation CSS.
  table-number: {fontFamily: "Graphik, Inter, sans-serif", fontWeight: 400, fontSize: "16px", lineHeight: 1.625, fontFeature: "tnum"}
components:
  # Gabarits de présentation définis par ce dépôt à partir des tokens observés.
  slide-title: {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.h2}"}
  slide-accent-title: {textColor: "{colors.accent}", backgroundColor: "{colors.background}", typography: "{typography.h3}"}
  kpi-number: {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.number-big}"}
  table-highlight: {textColor: "{colors.text-dark}", backgroundColor: "{colors.surface-grey}", typography: "{typography.table-number}"}
---

## Overview

Style du site corporate d'IHG Hotels & Resorts (https://www.ihgplc.com/en), lu le 25 novembre 2026 dans un navigateur réel : styles calculés à 1440px de large et règles de la feuille principale. Ce n'est ni la charte officielle d'IHG, ni le site de réservation ihg.com, ni l'identité d'une marque du portefeuille (InterContinental, Holiday Inn, Kimpton…). Aucun logo.

Le registre est corporate et chaleureux : fond blanc, grandes plages bleu profond qui portent le texte blanc, titres en Graphik Wide orange, corps en Graphik noir, fonds secondaires gris chaud.

### Atmosphère visuelle

Lecture du dépôt, pour guider la mise en page ; pas une prescription d'IHG. Les supports investisseurs d'IHG (Investor Deck, rapports annuels) ouvrent sur des bandeaux de photos d'hôtels et alternent ensuite de grands aplats francs : orange plein pour annoncer un chapitre, bleu profond pour une affirmation. Le ton est confiant et direct, avec peu d'ornement. Les titres sont larges et aérés, et les chiffres clés sont très grands et posés sur du blanc. Une seule couleur vive par page.

- **Élément signature** : l'aplat orange pleine page des intercalaires. Il n'apparaît qu'aux changements de chapitre.
- **Rythme** : blanc, orange, blanc, bleu profond, gris chaud ; jamais trois pages de même gabarit à la suite.
- **Images** : photos d'hôtel (façade, chambre, restaurant, quartier) en cadres rectangulaires, sans arrondi ni ombre. Chaque cadre vide porte une légende qui dit quoi y mettre.
- **À éviter** : chaînes de métadonnées à points médians, filet sous chaque titre, étiquettes en capitales au-dessus des titres, cartes arrondies à ombre.

## Colors

- **primary #1F4456** : bleu profond des grands panneaux (marques, citations) ; le plus grand aplat coloré de la page d'accueil. Titres de slides et chiffres clés.
- **accent #E8542C** : orange des titres h1/h2, des boutons et des filets de 2px. Contraste 3,66:1 sur blanc : uniquement pour du texte de 24px et plus, des filets ou des aplats portant du texte blanc de grande taille.
- **background #FFFFFF**, **text-dark #000000**, **text-light #FFFFFF** : valeurs calculées du body.
- **surface-grey #F0EEED** : fonds de sections et d'encadrés.
- **text-muted #707372** : textes secondaires (4,79:1 sur blanc).

Les couleurs des marques du portefeuille présentes dans la feuille (ex. #00263A Hotel Indigo, #002D72) sont exclues : elles ne décrivent pas le groupe.

## Typography

Titres, intertitres et grands chiffres en **Graphik Wide Regular** (400 ; 500 pour les titres de cartes) ; lecture en **Graphik Regular** (400). Libellés en Graphik 14px, majuscules, interlettrage 2px. Échelle desktop : h1 40px, h2 32px, h3 28px, chiffre clé 60px, chapeau 22px, corps 16px.

### Polices de substitution

Graphik et Graphik Wide (Commercial Type) sont propriétaires : noms conservés en tête de pile, fichiers jamais distribués ; un utilisateur licencié peut les installer.
- **Graphik Wide → Archivo Expanded** (correspondance similaire) : grotesque élargie de même classification, Regular 400 disponible. Sur Google Fonts : famille Archivo, axe de largeur à 125. Fichier statique ArchivoExpanded-Regular.ttf pour le chemin C.
- **Graphik → Inter** (correspondance similaire) : grotesque néo-grotesque à chasse comparable, Regular 400.
Aucune des deux familles n'est dans la liste à nom réservé du type Slides.

## Layout

Grilles larges, sections pleine largeur alternant blanc, bleu profond et gris chaud. La transposition 16:9 est définie sous Slides.

## Elevation & Depth

Système plat dans les extraits retenus : la hiérarchie passe par les aplats de couleur et les filets orange.

## Shapes

Aucune règle d'arrondi retenue : boutons et panneaux rectangulaires dans les pages lues.

## Components

Le site montre des boutons orange à texte blanc en majuscules (.link-button) et des filets orange de 2px sous les titres de cartes (.border::after). Les composants slide-title, slide-accent-title, kpi-number et table-highlight sont des adaptations du dépôt.

## Do's and Don'ts

### Do
- Bleu profond pour les titres de slides et les grands chiffres ; orange pour un accent de grande taille ou un filet.
- Graphik Wide (ou Archivo Expanded) pour titres et chiffres, Graphik (ou Inter) pour la lecture.
- Fonds gris chaud pour les encadrés et les lignes accentuées de tableau.

### Don't
- Pas d'orange en petit texte sur blanc (3,66:1).
- Pas de couleurs des marques du portefeuille, pas de logo IHG ni de marque.
- Ne pas présenter ce style comme la charte officielle d'IHG.

## Slides

Règles du dépôt pour la transposition, pas des prescriptions IHG : format 16:9 ; corps au moins 18pt, titres au moins 28pt, notes au moins 12pt ; chiffres alignés à droite, écarts signés. Fond blanc, titres et chiffres en bleu profond, accent orange en grande taille, filets orange. Sept gabarits communs ; tableau KPI de 6 lignes × 5 colonnes au maximum, graphique simple de 3 séries au maximum.

### Bords de slide (choix du dépôt)

Les pages de contenu portent un bord bleu profond ; la couverture suit la grammaire (mosaïque sur blanc), les pleines pages (intercalaire, affirmation) n'ont pas de bord. Un seul style par présentation, jamais de cadre.

| Style | Statut | Description |
|---|---|---|
| **Socle** | défaut | bandeau `primary` de 128px en pied de slide (1920×1080), filet `accent` de 4px au-dessus ; source en blanc et numéro « nn / total » en Graphik Wide / Archivo Expanded blanc ; contenu au-dessus (padding bas 224px) |
| **Colonne** | option | colonne `primary` de 240px à gauche : numéro de section blanc, filet `accent`, nom du chapitre blanc ; largeur utile 1472px |
| **Lisière** | option | bord droit en bandes `surface-grey` 24px, blanc 24px, `primary` 160px, avec trois filets `accent` de 1px ; largeur utile 1472px |

### Grammaire de mise en page (choix du dépôt)

Gabarits propres au style IHG, validés le 26 novembre 2026 sur la maquette « Rapport mensuel propriétaire, style IHG v2 ». Ils précisent les sept gabarits communs et ne les remplacent pas. Canevas 1920×1080 ; le socle s'applique aux pages de contenu, pas à la couverture, au sommaire ni aux pleines pages.

| Gabarit | Gabarit commun | Mise en page |
|---|---|---|
| **Couverture mosaïque** | titre | quatre cadres photo de hauteurs décalées sur toute la largeur (environ 520, 400, 440 et 488px de large ; 24px d'écart) ; titre 80px `primary`, date 48px `accent`, mention « chiffres fictifs » en `text-muted` ; emplacement logo vide en haut au centre |
| **Sommaire photo** | titre | quatre chapitres à gauche (numéro 48px `accent`, intitulé 36px) ; photo pleine hauteur de 768px à droite |
| **Intercalaire orange** | visuel-plein-cadre | aplat `accent` pleine page, numéro de chapitre et titre de 120px en blanc, calés en bas à gauche, une phrase de 36px |
| **Grille 2 × 2** | message-chiffre | quatre indicateurs : trait `accent` de 96 × 4px, libellé 24px `text-muted`, chiffre 96px `primary`, écart signé 24px |
| **Tableau et panneau** | tableau-kpi | tableau de 1024px à gauche (corps 32px, ligne accentuée sous un trait `accent` de 4px) ; panneau `primary` de 640px à droite qui porte le chiffre clé en blanc (80px) |
| **Barres d'écart** | graphique-simple | barres horizontales d'écart au budget de part et d'autre d'un axe ; seule la barre principale en `accent`, les autres en `primary`, l'écart négatif en `text-muted` ; total en phrase sous le graphique |
| **Affirmation bleue** | conclusion | aplat `primary` pleine page, phrase de 96px en blanc qui donne le chiffre, une ligne de justification de 36px |
| **Trio de chiffres** | avant-apres | trois chiffres de 88px côte à côte (N-1, budget, réel), le réel en `accent` ; commentaire de 36px dessous |
| **Tableau sur gris** | tableau-kpi | fond `surface-grey` pleine page, tableau pleine largeur ; filets de ligne blancs |
| **Décisions en panneau** | conclusion | perspectives à gauche ; panneau `primary` à droite listant les décisions attendues, chacune sous un trait `accent` |

Aperçus : `/docs/images/ihg-grammaire-1.png` (pages 1 à 5) et `/docs/images/ihg-grammaire-2.png` (pages 6 à 10).

### Export vers PowerPoint

Tailles web converties à 0,75pt/px puis remontées aux minima ci-dessous.

```yaml
export-slides:
  layouts: [titre, message-chiffre, visuel-plein-cadre, avant-apres, conclusion, tableau-kpi, graphique-simple]
  roles:
    title: "{typography.h2}"
    accent: "{typography.h3}"
    body: "{typography.body}"
    kpi: "{typography.number-big}"
    table: "{typography.table-number}"
  minimumPt: {title: 28, accent: 24, body: 18, kpi: 48, table: 18}
  italicTokens: []
```

## Known Gaps

- Polices officielles propriétaires : rendu par substituts « similaires », jamais identique.
- Archivo Expanded passe par l'axe de largeur de Google Fonts : à vérifier dans l'export PPTX (la largeur peut revenir à 100).
- Grille, espacements et arrondis non extraits ; seuls couleurs et typographie sont sourcés.
- Pages lues : accueil, À propos, Stratégie ; d'autres pages peuvent utiliser d'autres styles.
- Rendu PowerPoint et tests propres A/B/C restent à faire.
