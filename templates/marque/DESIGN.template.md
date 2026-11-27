---
version: alpha                  # version du format design.md (Google) ; la version du groupe est dans SOURCES.md
name: [Groupe]-style-non-officiel
description: >
  [5 lignes : qui est le groupe, quel registre visuel (luxe, lifestyle, économique, charme,
  corporate…), couleur de fond, couleur de marque, accent, contraste typographique.
  Préciser la source et la date : « extrait du CSS public de <url>, copié le AAAA-MM-JJ ».
  Style non officiel, reconstitué à partir de sources publiques.]
colors:
  # Noms SÉMANTIQUES obligatoires (primary, accent, background…) : preview.html et les gabarits
  # de slides s'appuient dessus. Le nom de la variable CSS d'origine va en commentaire.
  # --- CONFIRMÉ (source : …, AAAA-MM-JJ) ---
  primary: "#......"        # --variable-css-origine — rôle, où elle apparaît
  accent: "#......"         # --… — rôle
  background: "#......"     # fond par défaut — blanc pur ? à vérifier, ne pas supposer
  text-dark: "#......"      # texte sur fond clair
  text-light: "#......"     # texte sur fond sombre
  # --- À TRANCHER (conflit entre sources, voir Known Gaps) ---
typography:
  # fontFamily = pile CSS : « police officielle, substitut libre, générique ».
  # Police propriétaire → nom seulement, jamais le fichier ; substitut expliqué en prose
  # (§ Typography › Polices de substitution). Italique : non supporté par le format → en prose.
  h1:         {fontFamily: "Officielle, Substitut, sans-serif", fontWeight: 700, fontSize: "…rem", lineHeight: 1.2}
  h2:         {fontFamily: "…", fontWeight: …, fontSize: "…rem", lineHeight: …}
  body:       {fontFamily: "…", fontWeight: 400, fontSize: "1rem", lineHeight: …}
  label:      {fontFamily: "…", fontWeight: …, fontSize: "…rem", lineHeight: …}
  number-big: {fontFamily: "…", fontWeight: …, fontSize: "…rem", lineHeight: 1, fontFeature: "tnum"}
  table-number: {fontFamily: "…", fontWeight: 400, fontSize: "…rem", lineHeight: 1.3, fontFeature: "tnum"}
rounded: {}                     # uniquement si border-radius observé ; sinon déclarer dans omitted
spacing: {}
components:
  # Composants observés sur le site (sous-tokens autorisés : backgroundColor, textColor,
  # typography, rounded, padding, size, height, width). États (survol…) = composant séparé.
  # Composants de présentation (slide-*, kpi-*) : définis par ce dépôt à partir des tokens
  # confirmés, pas observés sur le site — l'indiquer en commentaire.
  slide-title:     {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.h1}"}
  kpi-number:      {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.number-big}"}
  table-highlight: {textColor: "{colors.text-dark}", backgroundColor: "{colors.background}", typography: "{typography.table-number}"}
omitted:
  # Sections volontairement absentes, avec la raison (reprise dans Known Gaps).
  - section: rounded
    reason: "[ex. aucun border-radius observé dans le CSS copié le AAAA-MM-JJ]"
---

## Overview
[Le registre du groupe en prose. C'est ce paragraphe qui guide Claude Design sur tout ce que
les tokens ne couvrent pas. Rappeler : style non officiel, aucun logo.]

### Atmosphère visuelle
[Lecture du dépôt, pas une prescription du groupe. Caractère en trois ou quatre mots, tiré de ses
supports publics (présentations investisseurs, rapport annuel, site corporate). Puis :]
- **Élément signature** : [un seul, réservé à quelques pages]
- **Rythme** : [alternance des fonds ; jamais trois pages de même gabarit à la suite]
- **Images** : [traitement des cadres photo ; légende « Photo : … » dans chaque cadre vide]
- **À éviter** : [logo, monogramme, motifs de marque, usages interdits d'une couleur]

## Colors
[Rôle de chaque couleur. Ce qui est interdit (ex. « pas d'orange vif »).]

## Typography
[Logique de hiérarchie : quelle famille pour les titres, les accents, le corps, les chiffres.
Chiffres des tableaux et KPI : `fontFeature: "tnum"` (chiffres tabulaires, colonnes alignées).]

### Polices de substitution
[Pour chaque famille propriétaire : « <Officielle> est propriétaire. Substitut : <Libre>
(Google Fonts), poids …, parce que … (classification, chasse). » Si toutes les familles sont
libres : le dire en une phrase. Dans Artifacts, chaque famille est chargée par lien Google Fonts ;
elle doit pouvoir être emportée par l’export PowerPoint (docs/02 § Polices, docs/04 règle 7).]

## Layout
[Grille, marges, densité.]

## Elevation & Depth
[Ombres observées, ou : « système plat — la hiérarchie passe par … (couleur de fond, filets) ».]

## Shapes
[Arrondis observés, ou renvoi à `omitted`.]

## Components
[Uniquement les composants réellement observés, puis les composants de présentation du dépôt.]

## Do's and Don'ts

### Do
- [Règle positive issue des sources, ex. « réserver l'accent à un seul élément par slide »]

### Don't
- [Interdit issu des sources, ex. « pas d'orange vif : l'accent est un terracotta mat »]
- Ne pas dessiner ni importer de logo du groupe.
- Ne pas ajouter de couleur ou de police absente de ce fichier.
- [Toute couleur dont le lint signale un contraste < 4,5:1 sur le fond : réservée au texte ≥ 24 pt.]

## Slides
- Format 16:9.
- Taille de texte minimale : [ex. 18 pt corps, 28 pt titres, 12 pt sources et notes de tableau].
- Un seul chiffre clé mis en avant par slide, en `number-big`.
- Fond de slide : `{colors.background}` ; titres : `{colors.primary}` ; accent réservé à [un seul usage].
- Écart favorable / défavorable (rapports financiers) : [couleurs issues de la palette, ou
  « non défini par la source → signes + / − et flèches, pas de vert/rouge inventé »].
- Gabarits autorisés :
  - titre · message + chiffre · visuel plein cadre · avant / après · conclusion ;
  - **tableau KPI** : 6 lignes × 5 colonnes au maximum, chiffres en `table-number` alignés à
    droite, une seule ligne ou cellule accentuée (texte `{colors.primary}` en gras + filet
    `{colors.accent}` à gauche : l'accent ne sert pas de couleur de texte courant) ;
  - **graphique simple** : barres ou courbe, 3 séries au maximum, légende en texte, pas de 3D.
- Pas de logo : emplacement laissé vide en haut à gauche de la couverture.
- Interdits : interface logicielle simulée, données financières réelles dans les exemples.

### Grammaire de mise en page (choix du dépôt)
[Dix gabarits propres au groupe, qui précisent les sept gabarits communs ; méthode : docs/04.]

| Gabarit | Gabarit commun | Mise en page |
|---|---|---|
| [Couverture …] | titre | [mesures sur 1920×1080, couleurs par token] |
| [Graphique …] | graphique-simple | [style propre au groupe] |

Aperçus : `/docs/images/<groupe>-grammaire-1.png` et `-2.png`.

### Export vers PowerPoint (règles du dépôt, pas du CSS)

Les rôles ci-dessous référencent les tokens existants. Aucune seconde palette ni seconde définition de police.
Conversion de départ : 1 rem = 12 pt et 1 px = 0,75 pt, puis application des minima lisibles de Slides.
L’italique est transcrit ici depuis les règles Typography, car il n’est pas exprimable dans les tokens officiels.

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
  italicTokens: [] # renseigner uniquement les styles effectivement documentés
```

## Known Gaps
- [Tout ce qui manque ou reste en conflit, avec la source de chaque valeur concurrente.]
