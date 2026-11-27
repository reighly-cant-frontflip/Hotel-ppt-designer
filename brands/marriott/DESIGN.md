---
version: alpha
name: Marriott-page-corporate-style-non-officiel
description: >
  Reconstitution de la page corporate « About Marriott International » (marriott.com), lue dans un
  navigateur le 25 novembre 2026 (styles calculés à 1440px, variables de thème --t-* et
  marriot.global.css 12.0.0). Registre monochrome et éditorial : noir encre #1C1C1C, blanc, gris,
  titres Swiss 721 Bold, accent corail décoratif. Police officielle propriétaire remplacée par Arimo
  (Google Fonts). Style non officiel, sans logo ; identité Marriott Bonvoy et marques exclues.
colors:
  primary: "#1C1C1C"            # --t-brand-fg-color, --t-button-primary-bg-color ; grandes sections sombres
  accent: "#968A83"             # taupe du bandeau d'en-tête (.m-header__black-strip) ; texte ≥ 24px seulement (3,35:1)
  background: "#FFFFFF"         # --t-brand-bg-color
  text-dark: "#1C1C1C"          # --system-base-10, titres et corps
  text-light: "#FFFFFF"         # --system-base-20, texte sur sections sombres
  text-muted: "#707070"         # --t-brand-alt-color, --t-overline-normal-color (4,95:1)
  surface-light: "#F4F4F4"      # fonds clairs secondaires calculés
  brand-coral: "#FF8D6B"        # --t-accent-color, --t-icon-color-decorative ; décoratif, sur fond sombre (7,53:1 sur primary)
typography:
  # Valeurs calculées à 1440px et variables --t-title-*-viewport-l. Police officielle en tête de pile, substitut libre ensuite.
  h1: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 700, fontSize: "55px", lineHeight: 1.1}
  h2: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 500, fontSize: "40px", lineHeight: 1.1}
  h3: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 700, fontSize: "29px", lineHeight: 1.1}
  subtitle: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 700, fontSize: "22px", lineHeight: 1.1}
  number-big: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 700, fontSize: "75px", lineHeight: 1.05}
  body: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 500, fontSize: "16px", lineHeight: 1.5}
  small: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 500, fontSize: "14px", lineHeight: 1.5}
  label: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 700, fontSize: "12px", lineHeight: 1.33, letterSpacing: "1.3px"}
  # Dérivés pour l'export : Arimo n'existe pas en 500 statique ; corps et tableaux en 400 (règle du dépôt).
  body-export: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 400, fontSize: "16px", lineHeight: 1.5}
  table-number: {fontFamily: "Swiss 721, Arimo, sans-serif", fontWeight: 400, fontSize: "16px", lineHeight: 1.5, fontFeature: "tnum"}
components:
  # Gabarits de présentation définis par ce dépôt à partir des tokens observés.
  slide-title: {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.h1}"}
  slide-accent-title: {textColor: "{colors.text-dark}", backgroundColor: "{colors.background}", typography: "{typography.h3}"}
  kpi-number: {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.number-big}"}
  table-highlight: {textColor: "{colors.text-dark}", backgroundColor: "{colors.surface-light}", typography: "{typography.table-number}"}
  dark-band: {textColor: "{colors.text-light}", backgroundColor: "{colors.primary}", typography: "{typography.subtitle}"}
---

## Overview

Style de la page corporate « About Marriott International » (https://www.marriott.com/marriott/aboutmarriott.mi), lue le 25 novembre 2026 dans un navigateur réel à 1440px. Choix confirmé par l’utilisateur plutôt que le News Center (Open Sans, bleu-gris), jugé moins représentatif. Ce n'est ni la charte officielle de Marriott, ni l'identité Marriott Bonvoy, ni celle d'une marque du portefeuille. Aucun logo.

Le registre est monochrome et éditorial : grandes sections noir encre portant du texte blanc, fonds blancs, gris pour les textes secondaires, titres très gras en Swiss 721, une touche corail décorative.

### Atmosphère visuelle

Lecture du dépôt, pour guider la mise en page ; pas une prescription de Marriott. Le groupe se présente avec retenue : haut de gamme sans ostentation, posé et rigoureux. Sa page corporate est monochrome et éditoriale, et ses supports investisseurs recadrent les photos d'hôtels par une grande courbe. Le ton est sobre et sûr de lui : noir et blanc francs, titres très gras, peu de couleur.

- **Élément signature** : la photo à bord courbe, un disque très grand rogné par la slide. Elle n'apparaît que sur la couverture, le sommaire, les intercalaires et l'affirmation.
- **Inversion** : la donnée maîtresse passe en blanc sur noir (cellule, bloc ou demi-page), jamais en couleur.
- **Couleur** : taupe pour les libellés et les écarts négatifs ; corail uniquement en filet décoratif le long de la courbe de couverture.
- **Rythme** : blanc, noir, photo courbe, gris clair ; grilles droites, alignements stricts, aucun arrondi hors de la courbe photo.
- **À éviter** : corail en texte ou en donnée, dégradés, ombres, capitales en série, plus d'une courbe par page.

## Colors

- **primary / text-dark #1C1C1C** : noir encre des titres, du corps, des boutons et des sections sombres.
- **background #FFFFFF**, **text-light #FFFFFF** : fond et texte sur sombre.
- **text-muted #707070** : textes secondaires (4,95:1 sur blanc).
- **surface-light #F4F4F4** : fonds clairs secondaires, lignes accentuées de tableau.
- **accent #968A83** : taupe du bandeau d'en-tête ; texte d'accent seulement à 24px et plus (3,35:1).
- **brand-coral #FF8D6B** : accent officiel du thème (icônes décoratives, liens sur fond sombre) ; jamais en texte sur blanc (2,26:1) ; filets ou texte sur `primary`.

## Typography

Tout en **Swiss 721** : titres en Bold (700) — h1 55px, h3 29px, chiffre de titre XL 75px —, h2 en Medium (500) 40px, corps et petits textes en Medium (500) 16px et 14px, libellés 12px Bold en majuscules interlettrés.

### Polices de substitution

Swiss 721 (Bitstream / Monotype) est propriétaire : nom conservé en tête de pile, fichier jamais distribué ; un utilisateur licencié peut l'installer.
- **Swiss 721 → Arimo** (correspondance similaire) : grotesque à chasse métrique Arial/Helvetica, la plus proche sur Google Fonts du dessin Helvetica dont Swiss 721 dérive. Regular 400 et Bold 700 en TTF statiques ; Google Fonts propose aussi 500 (variable) pour le chemin A.
Arimo n'est pas dans la liste à nom réservé du type Slides.

## Layout

Sections pleine largeur alternant blanc et noir encre, cartes à fort contraste. La transposition 16:9 est définie sous Slides.

## Elevation & Depth

Système plat dans les extraits retenus : contraste noir / blanc et voiles sombres sur les images.

## Shapes

Aucune règle d'arrondi retenue pour les slides.

## Components

Boutons primaires noir encre à texte blanc (--t-button-primary-*), secondaires à contour noir. Les composants slide-title, slide-accent-title, kpi-number, table-highlight et dark-band sont des adaptations du dépôt.

## Do's and Don'ts

### Do
- Noir encre pour titres et chiffres, blanc dominant, gris pour le secondaire.
- Titres en Bold, corps en Medium (Arimo 400 à l'export).
- Corail uniquement en filet ou en texte sur fond noir encre.

### Don't
- Pas de corail ni de taupe en petit texte sur blanc.
- Pas de couleurs Marriott Bonvoy ni des marques, pas de logo.
- Ne pas présenter ce style comme la charte officielle de Marriott.

## Slides

Règles du dépôt pour la transposition, pas des prescriptions Marriott : format 16:9 ; corps au moins 18pt, titres au moins 28pt, notes au moins 12pt ; chiffres alignés à droite, écarts signés. Fond blanc, titres et chiffres noir encre, gris pour le secondaire, corail en filet. Sept gabarits communs ; tableau KPI de 6 lignes × 5 colonnes au maximum, graphique simple de 3 séries au maximum.

### Bords de slide (choix du dépôt)

Les pages de contenu portent un bord noir encre ; la couverture et les pleines pages suivent la grammaire ci-dessous, sans bord. Un seul style par présentation, jamais de cadre.

| Style | Statut | Description |
|---|---|---|
| **Socle** | défaut | bandeau `primary` de 128px en pied de slide (1920×1080), sans filet depuis la v2 (plus sobre ; le corail reste réservé à la couverture) ; source en blanc et numéro « nn / total » en Swiss 721 / Arimo Bold blanc ; contenu au-dessus (padding bas 224px) |
| **Colonne** | option | colonne `primary` de 240px à gauche : numéro de section blanc, filet `brand-coral`, nom du chapitre blanc ; largeur utile 1472px |
| **Lisière** | option | bord droit en bandes `surface-light` 24px, `accent` 24px, `primary` 160px, avec trois filets `brand-coral` de 1px ; largeur utile 1472px |

### Grammaire de mise en page (choix du dépôt)

Gabarits propres au style Marriott, validés le 26 novembre 2026 sur la maquette « Rapport mensuel propriétaire, style Marriott v2 ». Ils précisent les sept gabarits communs. Canevas 1920×1080 ; le socle s'applique aux pages de contenu.

| Gabarit | Gabarit commun | Mise en page |
|---|---|---|
| **Couverture courbe** | titre | fond blanc ; titre 104px Bold noir, date 48px Bold `accent` ; photo dans un disque de 1800px dont le bord gauche courbe occupe la moitié droite ; filet `brand-coral` de 6px parallèle à la courbe ; logo vide en haut à gauche |
| **Sommaire noir** | titre | fond `primary` ; numéros 28px `accent`, intitulés 48px Bold blancs ; photo courbe à droite |
| **Intercalaire courbe** | visuel-plein-cadre | photo pleine largeur à bord bas courbe ; numéro 96px `accent` et titre 96px Bold noir sur blanc dessous |
| **Rangée inversée** | message-chiffre | quatre indicateurs en rangée (416px chacun, chiffres 88px Bold) ; la cellule maîtresse en blanc sur `primary` |
| **Tableau à en-tête noir** | tableau-kpi | en-tête `primary` à texte blanc Bold ; lignes alternées `surface-light` ; ligne clé en Bold soulignée de 4px `primary` |
| **Pont budget-réel** | graphique-simple | cascade au-dessus de la base budget : hausses en `primary`, baisse en `accent`, total en contour `primary` ; pointillés de liaison ; l'échelle ne part pas de zéro et le dit |
| **Demi-page inversée** | conclusion | moitié gauche `primary` avec chiffre 220px Bold blanc et phrase 56px ; photo courbe à droite |
| **Trois chiffres** | avant-apres | N-1, budget, réel en 112px Bold ; le réel en bloc inversé |
| **Tableau sur gris** | tableau-kpi | fond `surface-light`, même tableau, lignes alternées blanches |
| **Bloc décisions** | conclusion | perspectives en texte ; décisions dans un bloc `primary` pleine largeur, libellé `accent`, texte 40px Bold blanc |

Aperçus : `/docs/images/marriott-grammaire-1.png` (pages 1 à 5) et `/docs/images/marriott-grammaire-2.png` (pages 6 à 10).

### Export vers PowerPoint

Tailles web converties à 0,75pt/px puis remontées aux minima ci-dessous.

```yaml
export-slides:
  layouts: [titre, message-chiffre, visuel-plein-cadre, avant-apres, conclusion, tableau-kpi, graphique-simple]
  roles:
    title: "{typography.h1}"
    accent: "{typography.h3}"
    body: "{typography.body-export}"
    kpi: "{typography.number-big}"
    table: "{typography.table-number}"
  minimumPt: {title: 28, accent: 24, body: 18, kpi: 48, table: 18}
  italicTokens: []
```

## Known Gaps

- Police officielle propriétaire : rendu par un substitut « similaire », jamais identique ; corps en Arimo 400 à l'export au lieu de Swiss 721 Medium 500.
- La page corporate partage le thème global de marriott.com ; d'autres pages peuvent porter des thèmes de marque.
- Grille, espacements et arrondis non extraits ; seuls couleurs et typographie sont sourcés.
- Rendu PowerPoint et tests propres A/B/C restent à faire.
