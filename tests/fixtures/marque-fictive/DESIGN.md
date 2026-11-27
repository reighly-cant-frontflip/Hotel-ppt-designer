---
version: alpha
name: Marque-fictive-de-test
description: >
  Marque fictive servant uniquement aux tests automatiques des exports A/B/C. Aucune entreprise
  réelle : couleurs et choix typographiques inventés pour couvrir les cas limites (graisse 800,
  italique serif, chiffres tabulaires, sept polices libres).
colors:
  primary: "#1B4F8C"
  accent: "#A8643F"
  background: "#F5F1EA"
  text-dark: "#000000"
  text-link-dark: "#22201A"
  text-light: "#FFFFFF"
  neutral-anthracite: "#3A3835"
  neutral-mid: "#808080"
  neutral-light: "#C0C0C0"
typography:
  h1-bold:      {fontFamily: "Fira Sans Extra Condensed, sans-serif", fontWeight: 800, fontSize: "3rem",     lineHeight: 1.2}
  h2-light:     {fontFamily: "Cormorant, serif",                     fontWeight: 500, fontSize: "3.125rem", lineHeight: 1.2}
  h3-bold:      {fontFamily: "Fira Sans Extra Condensed, sans-serif", fontWeight: 800, fontSize: "2.25rem",  lineHeight: 1.2}
  h4-light:     {fontFamily: "Cormorant, serif",                     fontWeight: 500, fontSize: "2.25rem",  lineHeight: 1.2}
  h5-bold:      {fontFamily: "Fira Sans Extra Condensed, sans-serif", fontWeight: 800, fontSize: "1.375rem", lineHeight: 1.2}
  h6-light:     {fontFamily: "Cormorant, serif",                     fontWeight: 500, fontSize: "1.5rem",   lineHeight: 1.1}
  h7:           {fontFamily: "Fira Sans Extra Condensed, sans-serif", fontWeight: 800, fontSize: "1rem",     lineHeight: 1.2}
  h8:           {fontFamily: "Cormorant, serif",                     fontWeight: 600, fontSize: "1.125rem", lineHeight: 1.2}
  label-light:  {fontFamily: "Fira Sans Condensed, sans-serif",      fontWeight: 500, fontSize: "0.875rem", lineHeight: 1}
  label-bold:   {fontFamily: "Fira Sans Condensed, sans-serif",      fontWeight: 800, fontSize: "0.875rem", lineHeight: 1}
  large:        {fontFamily: "Fira Sans, sans-serif",                fontWeight: 400, fontSize: "1rem",     lineHeight: 1.6}
  large-bis:    {fontFamily: "Fira Sans Condensed, sans-serif",      fontWeight: 700, fontSize: "1rem",     lineHeight: 1.6}
  large-bold:   {fontFamily: "Inter, sans-serif",                    fontWeight: 800, fontSize: "1.25rem",  lineHeight: 1.4}
  medium:       {fontFamily: "Inter, sans-serif",                    fontWeight: 400, fontSize: "1rem",     lineHeight: 1.5}
  medium-semi:  {fontFamily: "Inter, sans-serif",                    fontWeight: 600, fontSize: "1rem",     lineHeight: 1.5}
  small:        {fontFamily: "Fira Sans, sans-serif",                fontWeight: 600, fontSize: "0.75rem",  lineHeight: 1.6}
  small-semi:   {fontFamily: "Inter, sans-serif",                    fontWeight: 600, fontSize: "0.875rem", lineHeight: 1.6}
  tiny:         {fontFamily: "Inter, sans-serif",                    fontWeight: 600, fontSize: "0.625rem", lineHeight: 1.1}
  number-small: {fontFamily: "Cormorant Infant, serif",              fontWeight: 400, fontSize: "4rem",     lineHeight: 0.9, fontFeature: "tnum"}
  number-big:   {fontFamily: "Cormorant Infant, serif",              fontWeight: 400, fontSize: "6rem",     lineHeight: 0.9, fontFeature: "tnum"}
  table-number: {fontFamily: "Fira Sans, sans-serif",                fontWeight: 400, fontSize: "1rem",     lineHeight: 1.6, fontFeature: "tnum"}
components:
  slide-title:     {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.h1-bold}"}
  slide-accent-title: {textColor: "{colors.accent}", backgroundColor: "{colors.background}", typography: "{typography.h2-light}"}
  kpi-number:      {textColor: "{colors.primary}", backgroundColor: "{colors.background}", typography: "{typography.number-big}"}
  table-highlight: {textColor: "{colors.text-dark}", backgroundColor: "{colors.background}", typography: "{typography.table-number}"}
---

## Overview

Marque fictive de test, sans lien avec une entreprise réelle. Fond clair chaud, bleu en couleur principale,
accent brun-orangé ; titres condensés en graisse 800, accents en italique serif.

## Colors

Valeurs inventées pour les tests.

## Typography

Familles libres (SIL OFL 1.1). Les tokens h2, h4, h6, h8 et number-* sont en italique.

## Slides

- Format 16:9.

```yaml
export-slides:
  layouts: [titre, message-chiffre, visuel-plein-cadre, avant-apres, conclusion, tableau-kpi, graphique-simple]
  roles:
    title: "{typography.h1-bold}"
    accent: "{typography.h2-light}"
    body: "{typography.large}"
    kpi: "{typography.number-big}"
    table: "{typography.table-number}"
  minimumPt: {title: 28, accent: 24, body: 18, kpi: 48, table: 18}
  italicTokens: [h2-light, h4-light, h6-light, h8, number-small, number-big]
```

## Known Gaps

- Marque fictive : aucune source réelle, usage limité aux tests.
