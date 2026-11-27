---
groupe: "Marriott International"
dossier: "marriott"
version: "0.1"
statut: "brouillon"
readiness: "ready"
date_extraction: "2026-11-25"
url_reference: "https://www.marriott.com/marriott/aboutmarriott.mi"
type: "corporate : CSS en ligne lu le 2026-11-25"
---

# Sources — Marriott International, page corporate

Périmètre confirmé par l’utilisateur : page « About Marriott International » (option A), pas le News Center. **Données de pages web uniquement ; aucune charte PDF publique trouvée.**

## Provenance et dates

Lecture dans un navigateur réel (panneau navigateur de Claude) le 25 novembre 2026, fenêtre émulée à 1440×900 : styles calculés des éléments visibles, surfaces de fond, variables de thème --t-*, règles CSS chargées.

## Sources collectées

| ID | Source | Rôle / limite |
|---|---|---|
| C1 | https://www.marriott.com/mi-assets/mi-global/global-styles/12.0.0/marriot.global.css — 417 327 caractères, SHA-256 fb33b53ccdffa432b348ee328e6e7d720d3a4e1df0a1ae458da30ee651300a09 | Variables de thème --t-* (couleurs, échelle des titres), @font-face Swiss-721 |
| W1 | Styles calculés, https://www.marriott.com/marriott/aboutmarriott.mi à 1440px | Échelle desktop, couleurs, surfaces |
| W2 | https://news.marriott.com (lu, non retenu) | Open Sans, #465872, #F2F5F7 : identité du News Center écartée par l’utilisateur |

Les fichiers CSS et les webfonts ne sont pas redistribués.

## Valeurs relevées

| Sujet | Observation | Retenu |
|---|---|---|
| Noir encre | --t-brand-fg-color #1c1c1c, --system-base-10 ; 2e plus grande surface (sections sombres) | primary, text-dark #1C1C1C |
| Blanc | --t-brand-bg-color #ffffff | background, text-light #FFFFFF |
| Gris | --t-brand-alt-color #707070 ; textes secondaires calculés rgb(112,112,112) | text-muted #707070 |
| Gris clair | fond calculé rgb(244,244,244) | surface-light #F4F4F4 |
| Taupe | .m-header__black-strip rgb(150,138,131) | accent #968A83 |
| Corail | --t-accent-color, --t-icon-color-decorative #ff8d6b | brand-coral #FF8D6B |
| Titres | Swiss-721 : h1 55px/60.5px 700 ; h2 40px/44px 500 ; h3 29px/31.9px 700 ; sous-titre 22px 700 ; --t-title-xl-font-size-viewport-l 4.688rem (75px) 700 | h1, h2, h3, subtitle, number-big |
| Corps | Swiss-721 500 16px/24px ; 14px/21px gris ; libellés 12px 700 majuscules 1.296px | body, small, label |

## Polices

| Rôle exporté | Police officielle (site) | Famille Google Fonts retenue | Correspondance | Licence | Fichier fourni (chemin C) |
|---|---|---|---|---|---|
| Titres, accent, KPI | Swiss 721 Bold, 700 (Bitstream / Monotype, propriétaire) | Arimo, 700 | similaire (hors liste à nom réservé) | SIL OFL 1.1 | Arimo-Bold.ttf |
| Corps, tableaux | Swiss 721 Medium, 500 (propriétaire) | Arimo, 400 à l’export (500 en variable dans Artifacts) | similaire (hors liste à nom réservé) | SIL OFL 1.1 | Arimo-Regular.ttf |

Nom officiel conservé en tête de pile ; l’utilisateur licencié peut installer Swiss 721. Révision et SHA-256 dans fonts/PROVENANCE.json.

## Conflits et choix

- Deux identités corporate : page About (Swiss 721, monochrome) retenue ; News Center (Open Sans, bleu-gris) écarté — décision de l’utilisateur du 2026-11-25.
- Corail #FF8D6B, accent officiel du thème, illisible en texte sur blanc : rôle décoratif ; l’accent de texte retenu est le taupe #968A83 (≥ 24px).

## Sources de l'atmosphère visuelle

Supports consultés pour la section « Atmosphère visuelle » et la grammaire de mise en page de DESIGN.md (26 novembre 2026). Lecture d'ambiance seulement : **aucune couleur, police ni taille n'en est tirée** ; les tokens restent ceux du CSS ci-dessus.

| Support | URL | Ce qui a été observé |
|---|---|---|
| Security Analyst Meeting, 27 septembre 2023 (présentations) | https://marriottinvestorday.gcs-web.com/presentation | photos d'hôtels recadrées par une grande courbe, titres sombres très gras |
| Page corporate « About Marriott International » | https://www.marriott.com/marriott/aboutmarriott.mi | registre monochrome et éditorial (source des tokens) |

## Historique des tests

| Date | Chemin | Environnement | Assets | Résultat |
|---|---|---|---|---|
| 2026-11-25 | A — Artifacts : design system + Slides | Compte de l'auteur, pas un environnement propre | DESIGN.md v0.1, Arimo 400/700 par lien Google Fonts | ✅ Rendu : design system « Marriott International — style non officiel » (tokens, README, 3 composants Slides, 3 bords, couverture) ; rapport mensuel propriétaire 7 slides sur demo/hotel-demo.csv, bord socle ; rendu local vérifié. Export PPTX à contrôler. |

Pas de test propre A, ni de test B ou Office C. Aucun statut teste.

## À terminer

Créer le design system et un rapport test dans Artifacts, vérifier l’export PPTX. Test propre du chemin A avant tout statut teste.
