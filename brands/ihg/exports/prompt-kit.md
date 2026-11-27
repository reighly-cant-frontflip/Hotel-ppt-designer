<!-- GÉNÉRÉ AUTOMATIQUEMENT — modifier DESIGN.md puis relancer le script. -->
# Prompt kit · IHG

Style non officiel. Source SHA-256 : `dab6afc8f19f846534da587dc6aa662ca8a9735a1a2eb36502d57103f1bdea9f`.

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
  "slug": "ihg",
  "name": "IHG",
  "status": "brouillon",
  "colors": {
    "primary": "#1F4456",
    "accent": "#E8542C",
    "background": "#FFFFFF",
    "text-dark": "#000000",
    "text-light": "#FFFFFF",
    "surface-grey": "#F0EEED",
    "text-muted": "#707372",
    "text": "#000000"
  },
  "typography": {
    "fontFamily": [
      "Graphik",
      "Inter",
      "sans-serif"
    ],
    "titlePt": 28,
    "bodyPt": 18
  },
  "roles": {
    "title": {
      "token": "h2",
      "fontFamily": [
        "Graphik Wide",
        "Archivo Expanded",
        "sans-serif"
      ],
      "sizePt": 28,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Archivo Expanded",
      "fontFile": "fonts/archivoexpanded/ArchivoExpanded-Regular.ttf",
      "powerpointBold": false
    },
    "accent": {
      "token": "h3",
      "fontFamily": [
        "Graphik Wide",
        "Archivo Expanded",
        "sans-serif"
      ],
      "sizePt": 24,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Archivo Expanded",
      "fontFile": "fonts/archivoexpanded/ArchivoExpanded-Regular.ttf",
      "powerpointBold": false
    },
    "body": {
      "token": "body",
      "fontFamily": [
        "Graphik",
        "Inter",
        "sans-serif"
      ],
      "sizePt": 18,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Inter",
      "fontFile": "fonts/inter/Inter-Regular.ttf",
      "powerpointBold": false
    },
    "kpi": {
      "token": "number-big",
      "fontFamily": [
        "Graphik Wide",
        "Archivo Expanded",
        "sans-serif"
      ],
      "sizePt": 48,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Archivo Expanded",
      "fontFile": "fonts/archivoexpanded/ArchivoExpanded-Regular.ttf",
      "powerpointBold": false
    },
    "table": {
      "token": "table-number",
      "fontFamily": [
        "Graphik",
        "Inter",
        "sans-serif"
      ],
      "sizePt": 18,
      "weight": 400,
      "italic": false,
      "powerpointFamily": "Inter",
      "fontFile": "fonts/inter/Inter-Regular.ttf",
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
    "groupe": "IHG",
    "dossier": "ihg",
    "version": "0.1",
    "statut": "brouillon",
    "readiness": "ready",
    "date_extraction": "2026-11-25",
    "url_reference": "https://www.ihgplc.com/en",
    "type": "corporate : CSS en ligne lu le 2026-11-25"
  },
  "knownGaps": "- Polices officielles propriétaires : rendu par substituts « similaires », jamais identique.\n- Archivo Expanded passe par l'axe de largeur de Google Fonts : à vérifier dans l'export PPTX (la largeur peut revenir à 100).\n- Grille, espacements et arrondis non extraits ; seuls couleurs et typographie sont sourcés.\n- Pages lues : accueil, À propos, Stratégie ; d'autres pages peuvent utiliser d'autres styles.\n- Rendu PowerPoint et tests propres A/B/C restent à faire.",
  "tokens": {
    "version": "alpha",
    "name": "IHG-site-corporate-style-non-officiel",
    "description": "Reconstitution du site corporate d'IHG Hotels & Resorts (ihgplc.com), lu dans un navigateur le 25 novembre 2026 (styles calculés à 1440px et feuille ResourceHandlermergeall.css). Registre corporate sobre : fond blanc, grandes plages bleu profond, titres orange en Graphik Wide, corps Graphik. Polices officielles propriétaires remplacées par Archivo Expanded et Inter (Google Fonts). Style non officiel, sans logo ; couleurs des marques du portefeuille exclues.\n",
    "colors": {
      "primary": "#1F4456",
      "accent": "#E8542C",
      "background": "#FFFFFF",
      "text-dark": "#000000",
      "text-light": "#FFFFFF",
      "surface-grey": "#F0EEED",
      "text-muted": "#707372"
    },
    "typography": {
      "h1": {
        "fontFamily": "Graphik Wide, Archivo Expanded, sans-serif",
        "fontWeight": 400,
        "fontSize": "40px",
        "lineHeight": 1.2
      },
      "h2": {
        "fontFamily": "Graphik Wide, Archivo Expanded, sans-serif",
        "fontWeight": 400,
        "fontSize": "32px",
        "lineHeight": 1.125
      },
      "h3": {
        "fontFamily": "Graphik Wide, Archivo Expanded, sans-serif",
        "fontWeight": 400,
        "fontSize": "28px",
        "lineHeight": 1.07
      },
      "card-title": {
        "fontFamily": "Graphik Wide, Archivo Expanded, sans-serif",
        "fontWeight": 500,
        "fontSize": "20px",
        "lineHeight": 1.5
      },
      "number-big": {
        "fontFamily": "Graphik Wide, Archivo Expanded, sans-serif",
        "fontWeight": 400,
        "fontSize": "60px",
        "lineHeight": 1.1
      },
      "lead": {
        "fontFamily": "Graphik, Inter, sans-serif",
        "fontWeight": 400,
        "fontSize": "22px",
        "lineHeight": 1.36
      },
      "body": {
        "fontFamily": "Graphik, Inter, sans-serif",
        "fontWeight": 400,
        "fontSize": "16px",
        "lineHeight": 1.625
      },
      "label": {
        "fontFamily": "Graphik, Inter, sans-serif",
        "fontWeight": 400,
        "fontSize": "14px",
        "lineHeight": 1.29,
        "letterSpacing": "2px"
      },
      "table-number": {
        "fontFamily": "Graphik, Inter, sans-serif",
        "fontWeight": 400,
        "fontSize": "16px",
        "lineHeight": 1.625,
        "fontFeature": "tnum"
      }
    },
    "components": {
      "slide-title": {
        "textColor": "{colors.primary}",
        "backgroundColor": "{colors.background}",
        "typography": "{typography.h2}"
      },
      "slide-accent-title": {
        "textColor": "{colors.accent}",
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
        "backgroundColor": "{colors.surface-grey}",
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
      "title": "{typography.h2}",
      "accent": "{typography.h3}",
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
Reporter ensuite le contenu dans les gabarits correspondants du fichier ihg.potx.
