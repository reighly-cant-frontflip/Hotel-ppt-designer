---
version: alpha
name: Accor-Groupe-web-archive-style-non-officiel
description: >
  Reconstitution du site corporate du Groupe Accor à partir de HTML/CSS archivés dans
  tunglinwood/WebClone-results, commit du 29 décembre 2025, relus le 21 octobre 2026,
  puis recoupés avec le CSS en ligne de group.accor.com le 25 novembre 2026.
  Titres Red Hat Display Light, corps Montserrat Regular ; bleu profond, or et surfaces
  blanc/champagne. Données du site Groupe, pas du thème ALL / Welcome. Style de site
  web, pas une charte interne ; prototype non officiel sans logo.
colors:
  primary: "#050033"          # .bg-blue / .text-blue, CSS archive C1
  accent: "#9C6D36"           # .text-gold-accessible ; accent de texte retenu par le dépôt
  background: "#FFFFFF"       # .bg-white ; choix de canevas du dépôt, pas une mesure de body background
  text-dark: "#050033"        # body { color:#050033 }
  text-light: "#FFFFFF"       # .text-white
  brand-gold: "#B88D5B"       # .bg-gold / .text-gold ; décoration, pas petit texte
  surface-cream: "#EDE4D4"    # .bg-cream
  surface-champagne: "#FBF8F4" # .bg-champagne, section uiOtherBrands dans HTML H1
typography:
  # html{font-size:.625em} : 1 rem = 10px avec base navigateur 16px.
  # Valeurs desktop converties en px pour éviter d'appliquer la convention 16px/rem d'un autre style.
  h1: {fontFamily: "Red Hat Display, sans-serif", fontWeight: 300, fontSize: "48px", lineHeight: 1.2}
  h2: {fontFamily: "Red Hat Display, sans-serif", fontWeight: 300, fontSize: "40px", lineHeight: 1.2}
  h3: {fontFamily: "Red Hat Display, sans-serif", fontWeight: 300, fontSize: "36px", lineHeight: 1.2}
  h4: {fontFamily: "Red Hat Display, sans-serif", fontWeight: 300, fontSize: "26px", lineHeight: 1.2}  # en ligne 2026-11-25 : 2.6rem (archive : 2.8rem)
  h5: {fontFamily: "Red Hat Display, sans-serif", fontWeight: 300, fontSize: "24px", lineHeight: 1.2}
  hero: {fontFamily: "Red Hat Display, sans-serif", fontWeight: 300, fontSize: "72px", lineHeight: 1.2}
  body: {fontFamily: "Montserrat, sans-serif", fontWeight: 400, fontSize: "16px", lineHeight: 1.4}
  text-large: {fontFamily: "Montserrat, sans-serif", fontWeight: 400, fontSize: "24px", lineHeight: 1.4}
  text-medium: {fontFamily: "Montserrat, sans-serif", fontWeight: 400, fontSize: "18px", lineHeight: 1.4}
  text-small: {fontFamily: "Montserrat, sans-serif", fontWeight: 400, fontSize: "14px", lineHeight: 1.4}
  number-big: {fontFamily: "Red Hat Display, sans-serif", fontWeight: 300, fontSize: "115px", lineHeight: 1.2}
  # Dérivé de body pour les tableaux : tnum est une règle du dépôt, pas une observation CSS.
  table-number: {fontFamily: "Montserrat, sans-serif", fontWeight: 400, fontSize: "16px", lineHeight: 1.4, fontFeature: "tnum"}
spacing:
  # Variables et utilitaires CSS C1 convertis en px ; ne pas attribuer ces mesures aux slides.
  page-padding-mobile: "16px"
  page-padding-desktop: "32px"
  grid-gap-mobile: "16px"
  grid-gap-desktop: "24px"
  header-mobile: "72px"
  header-desktop: "165px"
rounded:
  small: "8px"                # .radius-s ; utilitaire, pas une règle universelle
  pill: "9999px"              # .radius-rounded ; utilitaire, pas une règle universelle
components:
  # Gabarits de présentation définis par ce dépôt, pas des composants officiels Accor.
  slide-title: {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.h1}"}
  slide-accent-title: {textColor: "{colors.accent}", backgroundColor: "{colors.background}", typography: "{typography.h2}"}
  kpi-number: {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.number-big}"}
  table-highlight: {textColor: "{colors.text-dark}", backgroundColor: "{colors.background}", typography: "{typography.table-number}"}
---

## Overview

Style corporate du Groupe Accor observé dans une **archive tierce** de son site, commit du 29 décembre 2025,
lue le 21 octobre 2026, puis **recoupé avec le CSS en ligne** de group.accor.com le 25 novembre 2026
(styles calculés et feuilles chargées par le navigateur). Toutes les couleurs, familles, graisses et tailles
exportées sont identiques ; seul `.heading-4` desktop passe de 2.8rem à 2.6rem. Ce n’est pas la charte officielle de marque. SOURCES.md décrit la chaîne de provenance ;
l’annexe Preuves CSS de SOURCES.md contient les déclarations, contextes HTML et empreintes.

Le registre associe de grands titres légers en Red Hat Display à un corps géométrique Montserrat,
un bleu profond et deux variantes d’or, avec des surfaces blanches, crème ou champagne.
La palette et les familles ne proviennent pas des exemples ALL / Welcome.

### Atmosphère visuelle

Lecture du dépôt, pour guider la mise en page ; pas une prescription d'Accor. Le Groupe se présente comme moderne et dynamique : ses supports investisseurs alternent grands aplats bleu nuit, titres très légers et photos plein cadre légendées du lieu. Le site Groupe arrondit ses boutons en pilule. Le ton est assuré et lumineux, plus chaleureux que strict ; l'or apporte la note d'hospitalité haut de gamme.

- **Élément signature** : le chiffre monumental en Red Hat Display Light (200 à 340px), un seul par page.
- **Formes** : cadres photo et lignes accentuées en pilule (`radius-rounded` du site) ; plaque bleue à un angle arrondi sur les intercalaires.
- **Rythme** : bleu nuit, champagne, photo plein cadre, blanc, crème ; jamais trois pages de même gabarit à la suite.
- **À éviter** : reproduire ou évoquer le monogramme du Groupe, motifs décoratifs, or clair en petit texte, cartes arrondies à ombre.

## Colors

C1 désigne le CSS f95bde1c5c069a6b.css ; chaque valeur figure dans une classe couleur explicite :

- primary / text-dark : #050033, classes .bg-blue / .text-blue et couleur du body.
- brand-gold : #B88D5B, classes .bg-gold / .text-gold ; l’or de décoration observé.
- accent : #9C6D36, classe .text-gold-accessible ; choix du dépôt pour les accents de texte.
- background / text-light : #FFFFFF, classes .bg-white / .text-white.
- surface-cream : #EDE4D4 et surface-champagne : #FBF8F4, classes homonymes.

Le canevas blanc des slides est un choix du dépôt utilisant une couleur sourcée. Le CSS capturé
ne déclare pas un fond de body explicite : ne pas le présenter comme un style calculé mesuré.
Utiliser l’or clair seulement en filets ou décoration ; vérifier tout contraste sur le fond réellement retenu.

## Typography

C1 relie --font-red-hat-dislpay (orthographe réelle de la variable) à la famille générée __redHatDisplay_6ce207,
et --font-montserrat à __montserrat_278a1a. Les familles lisibles sont Red Hat Display et Montserrat.
Les titres .heading-* et .kpi utilisent la première, le body et .text-* la seconde.

Les titres sont légers (300), le corps régulier (400). Le site possède également un .headline à 500,
mais ce rôle n’est pas activé dans les exports ; aucun fichier de poids approximatif n’est substitué.

**Unités.** html{font-size:.625em} donne 10px/rem avec une base navigateur de 16px. Les tokens de ce fichier
sont exprimés en px pour préserver cette échelle. Les valeurs desktop s’appliquent dès 768px :
h2 4rem → 40px, h3 3.6rem → 36px, KPI 11.5rem → 115px. Le mobile utilise d’autres valeurs,
conservées dans l’annexe Preuves CSS de SOURCES.md ; elles ne sont pas confondues avec les valeurs desktop.
Les préférences de taille de l’utilisateur peuvent modifier les rem dans le navigateur.

### Polices de substitution

Aucune pour les rôles exportés : deux TTF statiques libres distribuées avec leurs licences OFL 1.1,
issues des dépôts des auteurs RedHatOfficial/RedHatFont et JulietaUla/Montserrat.
Les révisions et SHA-256 exacts sont dans fonts/PROVENANCE.json. Les versions peuvent différer des WOFF2
historiques du site ; aucune identité binaire ou métrique parfaite avec ces webfonts n’est revendiquée.
Aucun WOFF2 du site, aucune fonte de logo ni aucun fichier propriétaire n’est distribué.
Dans Claude / Artifacts, les deux familles se chargent par Google Fonts (Red Hat Display 300, Montserrat 400),
sans installation : elles figurent dans l’export PowerPoint de Slides. Les TTF servent au modèle `.potx` du chemin C.

## Layout

C1 déclare une grille de 4 colonnes sur mobile et 12 dès 992px, avec des gouttières de 16px puis 24px.
Le conteneur principal est limité à 1200px avec 16px puis 32px de padding ; le conteneur extérieur à 1440px.
Le HTML H1 utilise des sections et titres distincts, des zones d’image et un bloc de marques sur fond champagne.
Les images et logos ne sont pas repris dans ce dépôt. La transposition 16:9 est définie sous Slides.

## Elevation & Depth

Aucune règle globale d’ombre n’est établie par les extraits retenus. Ne pas en déduire que tout le site est sans ombres.
Pour les rapports, le dépôt choisit une hiérarchie sobre par espace, typographie et filets ; ce choix n’est pas une règle Accor.

## Shapes

C1 fournit .radius-s à 8px et .radius-rounded à 9999px. Ces utilitaires ne prouvent pas que chaque composant est arrondi.
Les tableaux du dépôt restent rectangulaires ; ne pas transformer le rayon pill en règle générale de slide.

## Components

Le HTML H1 et le CSS C2 montrent un bouton primaire à fond blanc et bordure gold-accessible ;
le survol utilise brand-gold et l’état actif gold-accessible, avec texte blanc. Ce comportement décrit l’archive,
pas une recommandation de contraste à recopier sans contrôle.
Les composants slide-title, slide-accent-title, kpi-number et table-highlight sont des adaptations du dépôt,
référençant les tokens sourcés ; ce ne sont pas des templates internes officiels Accor.

## Do's and Don'ts

### Do
- Utiliser Red Hat Display Light pour les titres et les grands chiffres ; Montserrat Regular pour la lecture.
- Préférer le bleu pour les petits textes et l’or foncé pour un accent sur blanc, après contrôle de contraste.
- Conserver des espaces généreux, peu d’éléments et un seul message fort par slide : choix du dépôt.
- Annoncer le statut brouillon et la date de l’archive avant utilisation.

### Don't
- Ne pas utiliser l’or clair en petit texte ni supposer sa lisibilité sur champagne.
- Ne pas importer la palette ALL / Welcome ni les polices d'un autre style pour compléter ce style.
- Ne pas inventer d’italique ou de corps en Unna à partir d’anciennes références.
- Ne pas dessiner ou importer de logo ; ne pas utiliser de chiffres réels d’hôtel dans les exemples.
- Ne pas annoncer une validation de la charte officielle ou du site actuel.

## Slides

Règles du dépôt pour la transposition, pas des prescriptions Accor : format 16:9 ; corps au moins 18pt,
titres au moins 28pt, notes au moins 12pt ; colonnes numériques alignées à droite et écarts avec signes.
Fond blanc, titres et chiffres bleus, accent texte or foncé, or clair réservé aux filets.
Les sept gabarits communs sont conservés ; tableau KPI de 6 lignes × 5 colonnes au maximum,
graphique simple de 3 séries au maximum, aucun graphique 3D ni interface simulée.

### Bords de slide (choix du dépôt)

Les pages de contenu portent un bord bleu ; la couverture et les pleines pages suivent la grammaire ci-dessous, sans bord. Un seul style par présentation, jamais de cadre autour de la slide.

| Style | Statut | Description | Aperçu |
|---|---|---|---|
| **Socle** | défaut | bandeau `primary` de 128px en pied de slide (1920×1080), filet `brand-gold` de 4px au-dessus ; source en `surface-cream` et numéro « nn / total » en Red Hat Display Light blanc dans le bandeau ; contenu au-dessus (padding bas 224px) | [image](/docs/images/accor-bord-socle.png) |
| **Colonne** | option | colonne `primary` de 240px à gauche : numéro de section en Red Hat Display Light blanc (88px), filet `brand-gold`, nom du chapitre en `surface-cream` ; largeur utile 1472px, cellules de tableau resserrées | [image](/docs/images/accor-bord-colonne.png) |
| **Lisière** | option | bord droit en trois bandes verticales `surface-champagne` 24px, `surface-cream` 48px, `primary` 160px, traversées par trois filets `brand-gold` de 1px ; largeur utile 1472px ; le plus décoratif | [image](/docs/images/accor-bord-lisiere.png) |

L’utilisateur choisit l’option en le demandant (« bord colonne », « bord lisière ») ; sinon, socle.

### Grammaire de mise en page (choix du dépôt)

Gabarits propres au style Accor, validés le 26 novembre 2026 sur la maquette « Rapport mensuel propriétaire, style Accor v2 ». Ils précisent les sept gabarits communs. Canevas 1920×1080 ; le socle s'applique aux pages de contenu.

| Gabarit | Gabarit commun | Mise en page |
|---|---|---|
| **Couverture pilule** | titre | fond `primary` ; titre 112px Light blanc, date 56px `brand-gold` ; grande pilule photo verticale à droite (624 × 888px) ; emplacement logo vide en haut à gauche |
| **Sommaire en pilules** | titre | fond `surface-champagne` ; quatre pilules photo (368 × 440px) en rangée, numéro de chapitre 72px Light `accent` et intitulé 32px dessous |
| **Intercalaire photo** | visuel-plein-cadre | photo plein cadre avec légende de lieu en haut à droite ; plaque `primary` en bas à gauche (1280 × 480px, angle haut droit arrondi 240px) portant numéro `brand-gold` et titre 96px blanc |
| **Chiffre monumental** | message-chiffre | un chiffre de 260px Light `primary` avec libellé et écart en `accent` ; colonne `surface-champagne` de 640px à droite avec trois indicateurs secondaires de 88px |
| **Tableau à ligne pilule** | tableau-kpi | tableau de 1100px, en-tête `accent` sur filet `brand-gold` ; ligne clé en pilule `surface-cream` ; écart clé de 150px `brand-gold` à droite |
| **Colonnes à sommet arrondi** | graphique-simple | budget en contour `primary`, réel en `primary` plein, le réel principal en `brand-gold` ; axe depuis zéro ; légende en haut à droite |
| **Affirmation monumentale** | conclusion | fond `primary` ; chiffre de 300px Light `brand-gold` à gauche, phrase 56px blanche à droite |
| **Points sur piste** | avant-apres | piste pilule `surface-cream` graduée (axe non nul, d'où des points et non des barres) ; N-1 en contour, budget plein, réel en grand point `brand-gold` |
| **Tableau sur crème** | tableau-kpi | fond `surface-cream` pleine page, tableau pleine largeur, filets blancs, ligne clé en pilule |
| **Décisions en pilules** | conclusion | perspectives en texte ; décisions dans des pilules `surface-champagne` cernées de `brand-gold`, numérotées en 72px Light `accent` |

Aperçus : `/docs/images/accor-grammaire-1.png` (pages 1 à 5) et `/docs/images/accor-grammaire-2.png` (pages 6 à 10).

### Export vers PowerPoint

Les tailles web en px sont converties à 0,75pt/px puis remontées aux minima lisibles ci-dessous.
Ainsi h1 48px devient 36pt ; body 16px passerait à 12pt mais est porté à 18pt pour la projection.
Les chiffres tabulaires du tableau sont une règle du dépôt. Les fontes exportées restent droites.

```yaml
export-slides:
  layouts: [titre, message-chiffre, visuel-plein-cadre, avant-apres, conclusion, tableau-kpi, graphique-simple]
  roles:
    title: "{typography.h1}"
    accent: "{typography.h2}"
    body: "{typography.body}"
    kpi: "{typography.number-big}"
    table: "{typography.table-number}"
  minimumPt: {title: 28, accent: 24, body: 18, kpi: 48, table: 18}
  italicTokens: []
```

## Known Gaps

- CSS en ligne recoupé le 25 novembre 2026 (voir SOURCES.md, W4) ; le site peut évoluer après cette date.
- Les rôles extraits proviennent d’un site corporate, pas d’une charte interne officielle de présentation.
- Les familles sont confirmées dans l’archive, mais la révision des webfonts historiques n’est pas identifiée.
- Aucun rôle headline 500 dans le pack initial ; ne pas substituer un poids approchant sans l’annoncer.
- Les contrôles de contraste doivent être refaits si l’on utilise crème ou champagne comme fond.
- Rendu PowerPoint, incorporation des polices et tests propres Artifacts / Slides, B et C encore à réaliser.
- Accor reste brouillon ; les exports générés n’autorisent pas la publication ni le statut teste.
