<!-- GÉNÉRÉ AUTOMATIQUEMENT — modifier DESIGN.md puis relancer le script. -->
# Prompt kit · Accor

Style non officiel. Source SHA-256 : `2576ed7a09ef11811994e947c0a704256842fa5edf4fec8098ab5735c76c0463`.

Copier ce fichier dans votre IA, puis fournir le contenu rempli de la Partie B uniquement. La Partie A sert à préparer les données, pas à la mise en page.
Ne transmettre que des données autorisées par votre entreprise.

Tu prépares le contenu d'un rapport hôtelier en français, destiné à PowerPoint.
Respecte la structure de la Partie B fournie. N'invente aucune donnée manquante :
écris « À compléter ». Distingue faits, hypothèses et recommandations.
Pour chaque diapositive, fournis : numéro, identifiant de gabarit, titre, contenu,
unité, période, source, commentaire et notes orateur. N'affirme pas avoir créé un fichier PowerPoint.
Pour tableau-kpi : un tableau Markdown. Pour graphique-simple : les séries sous forme de CSV.
Utilise + / − et des libellés explicites pour les écarts ; ne code pas le sens par rouge/vert.

## Gabarits disponibles
1. `titre` — Titre du rapport : Période · Hôtel · Auteur
2. `message-chiffre` — Message + chiffre : Chiffre clé · unité · comparaison · commentaire
3. `visuel-plein-cadre` — Visuel plein cadre : Visuel · source · légende
4. `avant-apres` — Avant / après : Avant · Après · période comparable
5. `conclusion` — Conclusion : Décision · responsable · échéance
6. `tableau-kpi` — Tableau KPI : KPI · Réel · Budget · Écart · N-1
7. `graphique-simple` — Graphique simple : Série · période · unité · source

## Paramètres visuels et sources (issus de DESIGN.md)
```json
{
  "schemaVersion": 1,
  "slug": "accor",
  "name": "Accor",
  "status": "brouillon",
  "colors": {
    "primary": "#050033",
    "accent": "#9C6D36",
    "background": "#FFFFFF",
    "text-dark": "#050033",
    "text-light": "#FFFFFF",
    "brand-gold": "#B88D5B",
    "surface-cream": "#EDE4D4",
    "surface-champagne": "#FBF8F4",
    "text": "#050033"
  },
  "typography": {
    "fontFamily": [
      "Montserrat",
      "sans-serif"
    ],
    "titlePt": 36.0,
    "bodyPt": 18
  },
  "roles": {
    "title": {
      "token": "h1",
      "fontFamily": [
        "Red Hat Display",
        "sans-serif"
      ],
      "sizePt": 36.0,
      "weight": 300,
      "italic": false,
      "powerpointFamily": "Red Hat Display Light",
      "fontFile": "fonts/redhatdisplay/RedHatDisplay-Light.ttf",
      "powerpointBold": false
    },
    "accent": {
      "token": "h2",
      "fontFamily": [
        "Red Hat Display",
        "sans-serif"
      ],
      "sizePt": 30.0,
      "weight": 300,
      "italic": false,
      "powerpointFamily": "Red Hat Display Light",
      "fontFile": "fonts/redhatdisplay/RedHatDisplay-Light.ttf",
      "powerpointBold": false
    },
    "body": {
      "token": "body",
      "fontFamily": [
        "Montserrat",
        "sans-serif"
      ],
      "sizePt": 18,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Montserrat",
      "fontFile": "fonts/montserrat/Montserrat-Regular.ttf",
      "powerpointBold": false
    },
    "kpi": {
      "token": "number-big",
      "fontFamily": [
        "Red Hat Display",
        "sans-serif"
      ],
      "sizePt": 86.25,
      "weight": 300,
      "italic": false,
      "powerpointFamily": "Red Hat Display Light",
      "fontFile": "fonts/redhatdisplay/RedHatDisplay-Light.ttf",
      "powerpointBold": false
    },
    "table": {
      "token": "table-number",
      "fontFamily": [
        "Montserrat",
        "sans-serif"
      ],
      "sizePt": 18,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Montserrat",
      "fontFile": "fonts/montserrat/Montserrat-Regular.ttf",
      "powerpointBold": false
    }
  },
  "slides": [
    "titre",
    "message-chiffre",
    "visuel-plein-cadre",
    "avant-apres",
    "conclusion",
    "tableau-kpi",
    "graphique-simple"
  ],
  "sourceMetadata": {
    "groupe": "Accor",
    "dossier": "accor",
    "version": "0.3",
    "statut": "brouillon",
    "readiness": "ready",
    "date_extraction": "2026-11-25",
    "date_archive": "2025-12-29",
    "url_reference": "https://group.accor.com/en",
    "type": "corporate : CSS en ligne recoupé 2026-11-25"
  },
  "knownGaps": "- CSS en ligne recoupé le 25 novembre 2026 (voir SOURCES.md, W4) ; le site peut évoluer après cette date.\n- Les rôles extraits proviennent d’un site corporate, pas d’une charte interne officielle de présentation.\n- Les familles sont confirmées dans l’archive, mais la révision des webfonts historiques n’est pas identifiée.\n- Aucun rôle headline 500 dans le pack initial ; ne pas substituer un poids approchant sans l’annoncer.\n- Les contrôles de contraste doivent être refaits si l’on utilise crème ou champagne comme fond.\n- Rendu PowerPoint, incorporation des polices et tests propres Artifacts / Slides, B et C encore à réaliser.\n- Accor reste brouillon ; les exports générés n’autorisent pas la publication ni le statut teste.",
  "tokens": {
    "version": "alpha",
    "name": "Accor-Groupe-web-archive-style-non-officiel",
    "description": "Reconstitution du site corporate du Groupe Accor à partir de HTML/CSS archivés dans tunglinwood/WebClone-results, commit du 29 décembre 2025, relus le 21 octobre 2026, puis recoupés avec le CSS en ligne de group.accor.com le 25 novembre 2026. Titres Red Hat Display Light, corps Montserrat Regular ; bleu profond, or et surfaces blanc/champagne. Données du site Groupe, pas du thème ALL / Welcome. Style de site web, pas une charte interne ; prototype non officiel sans logo.\n",
    "colors": {
      "primary": "#050033",
      "accent": "#9C6D36",
      "background": "#FFFFFF",
      "text-dark": "#050033",
      "text-light": "#FFFFFF",
      "brand-gold": "#B88D5B",
      "surface-cream": "#EDE4D4",
      "surface-champagne": "#FBF8F4"
    },
    "typography": {
      "h1": {
        "fontFamily": "Red Hat Display, sans-serif",
        "fontWeight": 300,
        "fontSize": "48px",
        "lineHeight": 1.2
      },
      "h2": {
        "fontFamily": "Red Hat Display, sans-serif",
        "fontWeight": 300,
        "fontSize": "40px",
        "lineHeight": 1.2
      },
      "h3": {
        "fontFamily": "Red Hat Display, sans-serif",
        "fontWeight": 300,
        "fontSize": "36px",
        "lineHeight": 1.2
      },
      "h4": {
        "fontFamily": "Red Hat Display, sans-serif",
        "fontWeight": 300,
        "fontSize": "26px",
        "lineHeight": 1.2
      },
      "h5": {
        "fontFamily": "Red Hat Display, sans-serif",
        "fontWeight": 300,
        "fontSize": "24px",
        "lineHeight": 1.2
      },
      "hero": {
        "fontFamily": "Red Hat Display, sans-serif",
        "fontWeight": 300,
        "fontSize": "72px",
        "lineHeight": 1.2
      },
      "body": {
        "fontFamily": "Montserrat, sans-serif",
        "fontWeight": 400,
        "fontSize": "16px",
        "lineHeight": 1.4
      },
      "text-large": {
        "fontFamily": "Montserrat, sans-serif",
        "fontWeight": 400,
        "fontSize": "24px",
        "lineHeight": 1.4
      },
      "text-medium": {
        "fontFamily": "Montserrat, sans-serif",
        "fontWeight": 400,
        "fontSize": "18px",
        "lineHeight": 1.4
      },
      "text-small": {
        "fontFamily": "Montserrat, sans-serif",
        "fontWeight": 400,
        "fontSize": "14px",
        "lineHeight": 1.4
      },
      "number-big": {
        "fontFamily": "Red Hat Display, sans-serif",
        "fontWeight": 300,
        "fontSize": "115px",
        "lineHeight": 1.2
      },
      "table-number": {
        "fontFamily": "Montserrat, sans-serif",
        "fontWeight": 400,
        "fontSize": "16px",
        "lineHeight": 1.4,
        "fontFeature": "tnum"
      }
    },
    "spacing": {
      "page-padding-mobile": "16px",
      "page-padding-desktop": "32px",
      "grid-gap-mobile": "16px",
      "grid-gap-desktop": "24px",
      "header-mobile": "72px",
      "header-desktop": "165px"
    },
    "rounded": {
      "small": "8px",
      "pill": "9999px"
    },
    "components": {
      "slide-title": {
        "textColor": "{colors.primary}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.h1}"
      },
      "slide-accent-title": {
        "textColor": "{colors.accent}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.h2}"
      },
      "kpi-number": {
        "textColor": "{colors.primary}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.number-big}"
      },
      "table-highlight": {
        "textColor": "{colors.text-dark}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.table-number}"
      }
    }
  },
  "exportMapping": {
    "layouts": [
      "titre",
      "message-chiffre",
      "visuel-plein-cadre",
      "avant-apres",
      "conclusion",
      "tableau-kpi",
      "graphique-simple"
    ],
    "roles": {
      "title": "{typography.h1}",
      "accent": "{typography.h2}",
      "body": "{typography.body}",
      "kpi": "{typography.number-big}",
      "table": "{typography.table-number}"
    },
    "minimumPt": {
      "title": 28,
      "accent": 24,
      "body": 18,
      "kpi": 48,
      "table": 18
    },
    "italicTokens": []
  }
}
```

## Travail demandé
Rapport : [type]. Hôtel : [nom]. Période : [période]. Public : [destinataires].
CONTENU-<rapport>.md : [coller la Partie B remplie].
Données et conventions financières : [coller ici].
Reporter ensuite le contenu dans les gabarits correspondants du fichier accor.potx.
