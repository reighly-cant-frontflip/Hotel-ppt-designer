<!-- GÉNÉRÉ AUTOMATIQUEMENT — modifier DESIGN.md puis relancer le script. -->
# Prompt kit · Marriott International

Style non officiel. Source SHA-256 : `2a4bac66d5bc1323a0a2fe24767c926594eba0b1121519bfb75f5b764014d99f`.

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
  "slug": "marriott",
  "name": "Marriott International",
  "status": "brouillon",
  "colors": {
    "primary": "#1C1C1C",
    "accent": "#968A83",
    "background": "#FFFFFF",
    "text-dark": "#1C1C1C",
    "text-light": "#FFFFFF",
    "text-muted": "#707070",
    "surface-light": "#F4F4F4",
    "brand-coral": "#FF8D6B",
    "text": "#1C1C1C"
  },
  "typography": {
    "fontFamily": [
      "Swiss 721",
      "Arimo",
      "sans-serif"
    ],
    "titlePt": 41.25,
    "bodyPt": 18
  },
  "roles": {
    "title": {
      "token": "h1",
      "fontFamily": [
        "Swiss 721",
        "Arimo",
        "sans-serif"
      ],
      "sizePt": 41.25,
      "weight": 700,
      "italic": false,
      "powerpointFamily": "Arimo",
      "fontFile": "fonts/arimo/Arimo-Bold.ttf",
      "powerpointBold": true
    },
    "accent": {
      "token": "h3",
      "fontFamily": [
        "Swiss 721",
        "Arimo",
        "sans-serif"
      ],
      "sizePt": 24,
      "weight": 700,
      "italic": false,
      "powerpointFamily": "Arimo",
      "fontFile": "fonts/arimo/Arimo-Bold.ttf",
      "powerpointBold": true
    },
    "body": {
      "token": "body-export",
      "fontFamily": [
        "Swiss 721",
        "Arimo",
        "sans-serif"
      ],
      "sizePt": 18,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Arimo",
      "fontFile": "fonts/arimo/Arimo-Regular.ttf",
      "powerpointBold": false
    },
    "kpi": {
      "token": "number-big",
      "fontFamily": [
        "Swiss 721",
        "Arimo",
        "sans-serif"
      ],
      "sizePt": 56.25,
      "weight": 700,
      "italic": false,
      "powerpointFamily": "Arimo",
      "fontFile": "fonts/arimo/Arimo-Bold.ttf",
      "powerpointBold": true
    },
    "table": {
      "token": "table-number",
      "fontFamily": [
        "Swiss 721",
        "Arimo",
        "sans-serif"
      ],
      "sizePt": 18,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Arimo",
      "fontFile": "fonts/arimo/Arimo-Regular.ttf",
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
    "groupe": "Marriott International",
    "dossier": "marriott",
    "version": "0.1",
    "statut": "brouillon",
    "readiness": "ready",
    "date_extraction": "2026-11-25",
    "url_reference": "https://www.marriott.com/marriott/aboutmarriott.mi",
    "type": "corporate : CSS en ligne lu le 2026-11-25"
  },
  "knownGaps": "- Police officielle propriétaire : rendu par un substitut « similaire », jamais identique ; corps en Arimo 400 à l'export au lieu de Swiss 721 Medium 500.\n- La page corporate partage le thème global de marriott.com ; d'autres pages peuvent porter des thèmes de marque.\n- Grille, espacements et arrondis non extraits ; seuls couleurs et typographie sont sourcés.\n- Rendu PowerPoint et tests propres A/B/C restent à faire.",
  "tokens": {
    "version": "alpha",
    "name": "Marriott-page-corporate-style-non-officiel",
    "description": "Reconstitution de la page corporate « About Marriott International » (marriott.com), lue dans un navigateur le 25 novembre 2026 (styles calculés à 1440px, variables de thème --t-* et marriot.global.css 12.0.0). Registre monochrome et éditorial : noir encre #1C1C1C, blanc, gris, titres Swiss 721 Bold, accent corail décoratif. Police officielle propriétaire remplacée par Arimo (Google Fonts). Style non officiel, sans logo ; identité Marriott Bonvoy et marques exclues.\n",
    "colors": {
      "primary": "#1C1C1C",
      "accent": "#968A83",
      "background": "#FFFFFF",
      "text-dark": "#1C1C1C",
      "text-light": "#FFFFFF",
      "text-muted": "#707070",
      "surface-light": "#F4F4F4",
      "brand-coral": "#FF8D6B"
    },
    "typography": {
      "h1": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 700,
        "fontSize": "55px",
        "lineHeight": 1.1
      },
      "h2": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 500,
        "fontSize": "40px",
        "lineHeight": 1.1
      },
      "h3": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 700,
        "fontSize": "29px",
        "lineHeight": 1.1
      },
      "subtitle": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 700,
        "fontSize": "22px",
        "lineHeight": 1.1
      },
      "number-big": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 700,
        "fontSize": "75px",
        "lineHeight": 1.05
      },
      "body": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 500,
        "fontSize": "16px",
        "lineHeight": 1.5
      },
      "small": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 500,
        "fontSize": "14px",
        "lineHeight": 1.5
      },
      "label": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 700,
        "fontSize": "12px",
        "lineHeight": 1.33,
        "letterSpacing": "1.3px"
      },
      "body-export": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 400,
        "fontSize": "16px",
        "lineHeight": 1.5
      },
      "table-number": {
        "fontFamily": "Swiss 721, Arimo, sans-serif",
        "fontWeight": 400,
        "fontSize": "16px",
        "lineHeight": 1.5,
        "fontFeature": "tnum"
      }
    },
    "components": {
      "slide-title": {
        "textColor": "{colors.primary}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.h1}"
      },
      "slide-accent-title": {
        "textColor": "{colors.text-dark}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.h3}"
      },
      "kpi-number": {
        "textColor": "{colors.primary}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.number-big}"
      },
      "table-highlight": {
        "textColor": "{colors.text-dark}",
        "backgroundColor": "{colors.surface-light}",
        "typography": "{typography.table-number}"
      },
      "dark-band": {
        "textColor": "{colors.text-light}",
        "backgroundColor": "{colors.primary}",
        "typography": "{typography.subtitle}"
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
      "accent": "{typography.h3}",
      "body": "{typography.body-export}",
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
Reporter ensuite le contenu dans les gabarits correspondants du fichier marriott.potx.
