---
groupe: "Accor"
dossier: "accor"
version: "0.3"
statut: "brouillon"
readiness: "ready"
date_extraction: "2026-11-25"
date_archive: "2025-12-29"
url_reference: "https://group.accor.com/en"
type: "corporate : CSS en ligne recoupé 2026-11-25"
---

# Sources — Accor Groupe, reconstitution du site corporate archivé

Périmètre Groupe confirmé par l’utilisateur. **Données de pages web uniquement ; aucun PDF téléchargé.**
readiness: ready signifie que les rôles nécessaires aux exports sont renseignés ; le statut reste brouillon,
sans validation du CSS actuel, de la charte interne ou du rendu A/B/C.

## Provenance et dates

Les déclarations ont été lues le 21 octobre 2026 dans une **archive tierce** du site corporate.
Le commit d’archive est daté du 29 décembre 2025 ; le jour exact de capture n’est pas connu.
Ne pas présenter le jour de lecture comme le jour de capture ni comme une vérification de la version en ligne.
Les URL originales figurent dans le journal du collecteur, mais les fichiers CSS originaux n’ont pas pu être relus en direct avec le lecteur web disponible.

## Sources collectées

| ID | Source | Rôle / limite |
|---|---|---|
| C1 | [CSS global archivé](https://github.com/tunglinwood/WebClone-results/blob/256db39d77e134675135d3934fabb154b9c5a545/www.accor.com/css/f95bde1c5c069a6b.css) | Familles générées, variables de police, classes de typographie/couleur, html, body, grille |
| C2 | [CSS composants archivé](https://github.com/tunglinwood/WebClone-results/blob/256db39d77e134675135d3934fabb154b9c5a545/www.accor.com/css/3590b5e47c76764f.css) | Boutons primaires et états survol/actif |
| H1 | [HTML archivé](https://github.com/tunglinwood/WebClone-results/blob/256db39d77e134675135d3934fabb154b9c5a545/www.accor.com/index.html) | Racine utilisant les deux variables de police ; titres et sections liés aux classes CSS |
| L1 | [Journal de collecte](https://github.com/tunglinwood/WebClone-results/blob/256db39d77e134675135d3934fabb154b9c5a545/logs/www.accor.com.log) | Relie les noms de fichiers aux URL originales sous group.accor.com/_next/static/css/ ; preuve indirecte |
| R1 | [Commit de l’archive](https://github.com/tunglinwood/WebClone-results/commit/256db39d77e134675135d3934fabb154b9c5a545) | 2025-12-29T06:05:48Z ; intégrité de l’archive et date exacte de capture non confirmées indépendamment |
| W1 | [Site corporate actuel](https://group.accor.com/en) | Périmètre institutionnel et contenu consultés ; pas de lecture des styles calculés actuels |
| W2 | [Kaliop, réalisation du site corporate](https://www.kaliop.com/en/case-studies/accor) | Le prestataire décrit la refonte corporate et son positionnement premium ; aucune valeur hex ou taille fournie |
| W4 | [Site corporate en ligne](https://group.accor.com/en) — lecture navigateur du 2026-11-25 | Styles calculés de html, body, h1–h3, bouton ; règles des feuilles chargées (voir « Vérification du CSS en ligne ») |
| W3 | [Typofacto, typographie de marque Accor](https://typofacto.com/accor-group-typographie-marque/) | Le créateur confirme un travail spécifique de lettrage de marque avec Brandimage ; ne prouve pas une police de corps ni une licence de redistribution |

Les originales C1/C2 sont respectivement https://group.accor.com/_next/static/css/f95bde1c5c069a6b.css et
https://group.accor.com/_next/static/css/3590b5e47c76764f.css selon L1.
L’annexe **Preuves CSS** ci-dessous conserve les empreintes exactes, déclarations sélectionnées, offsets et contextes HTML.
Le code complet du site, les photos, les logos et les fontes web historiques ne sont pas redistribués.

## Valeurs relevées

| Sujet | Déclaration / rôle | Conclusion limitée à l’archive |
|---|---|---|
| Bleu | .bg-blue / .text-blue ; body color | #050033 |
| Or | .bg-gold / .text-gold | #B88D5B ; décoratif dans les slides |
| Or foncé | .bg-gold-accessible / .text-gold-accessible | #9C6D36 ; accent de texte du dépôt |
| Surfaces | .bg-white / .bg-cream / .bg-champagne | #FFFFFF / #EDE4D4 / #FBF8F4 |
| Titres / KPI | --font-red-hat-dislpay ; .heading-* / .kpi ; font-weight:300 | Red Hat Display Light |
| Corps | --font-montserrat ; body / .text-* ; font-weight:400 | Montserrat Regular |
| Racine | html{font-size:.625em} | 10px/rem avec base navigateur 16px ; tokens du DESIGN en px |
| Desktop | min-width:768px ; h2:4rem ; kpi:11.5rem | 40px et 115px avant adaptation projection |
| Grille | .grid et .container | 4 puis 12 colonnes ; gouttières 16px puis 24px dès 992px |

Le canevas blanc, les tailles de projection, les tableaux et les sept gabarits sont des **choix de transposition du dépôt**,
pas des règles officielles Accor. Le fond calculé de body n’a pas été mesuré.

## Polices

| Rôle exporté | Police officielle (site) | Famille Google Fonts retenue | Correspondance | Licence | Fichier fourni (chemin C) |
|---|---|---|---|---|---|
| Titres, accent, KPI | Red Hat Display Light, 300 | Red Hat Display, 300 | identique (hors liste à nom réservé) | SIL OFL 1.1 vérifiée | RedHatDisplay-Light.ttf |
| Corps, tableaux | Montserrat Regular, 400 | Montserrat, 400 | identique (hors liste à nom réservé) | SIL OFL 1.1 vérifiée | Montserrat-Regular.ttf |

Sources : dépôts des auteurs [RedHatOfficial/RedHatFont](https://github.com/RedHatOfficial/RedHatFont) et
[JulietaUla/Montserrat](https://github.com/JulietaUla/Montserrat). Révisions et SHA-256 dans fonts/PROVENANCE.json.
Fichiers statiques sans table fvar, droits d’incorporation vérifiés. Pas de substitut pour les rôles exportés.
Les versions fournies peuvent différer des webfonts historiques ; aucune identité métrique parfaite revendiquée.
Le .headline à 500 est documenté mais non activé dans les exports ; aucune approximation de poids n’est utilisée.

## Vérification du CSS en ligne — 2026-11-25

Lecture dans un navigateur réel (panneau navigateur de Claude), page https://group.accor.com/en, le 25 novembre 2026.
Les noms de fichiers CSS ont changé depuis l’archive (build Next.js), mais les déclarations des classes utilisées sont identiques.

| Contrôle | Archive C1 (2025-12-29) | En ligne (2026-11-25) | Résultat |
|---|---|---|---|
| .bg-blue / .text-blue / body color | #050033 | rgb(5, 0, 51) | identique |
| .bg-gold / .text-gold | #B88D5B | rgb(184, 141, 91) | identique |
| .text-gold-accessible / .bg-gold-accessible | #9C6D36 | rgb(156, 109, 54) / #9c6d36 | identique |
| .bg-white / .bg-cream / .bg-champagne | #FFFFFF / #EDE4D4 / #FBF8F4 | identiques en rgb | identique |
| .radius-s / .radius-rounded | 8px / 9999px | 8px / 9999px | identique |
| html font-size | .625em | 0.625em (10px calculé) | identique |
| --font-red-hat-dislpay | redHatDisplay | "redHatDisplay", "redHatDisplay Fallback" | identique (faute d’orthographe conservée) |
| body : famille / graisse / taille / interligne | Montserrat 400, 1.6rem | montserrat, 400, 16px, 22.4px | identique |
| .heading-1 | 4.8rem, 300, 1.2 | 4.8rem, 300, 1.2 (h1 calculé 48px) | identique |
| .heading-2 desktop | 4rem | 4rem (min-width:768px) | identique |
| .heading-3 desktop | 3.6rem | 3.6rem | identique |
| .heading-4 desktop | 2.8rem | **2.6rem** | **modifié → h4 = 26px** (rôle non exporté) |
| .heading-5 desktop | 2.4rem | 2.4rem | identique |
| .text-giga / .kpi desktop | 7.2rem / 11.5rem | 7.2rem / 11.5rem | identique |
| .text-large / -medium / -small | 2.4 / 1.8 / 1.4rem | 2.4 / 1.8 / 1.4rem | identique |
| .headline | 500, majuscules | 1.4rem→1.6rem, 500, uppercase | identique ; toujours non exporté |
| body background | non déclaré | rgba(0, 0, 0, 0) calculé | fond blanc par défaut du navigateur ; canevas blanc du dépôt cohérent |

Feuilles chargées et empreintes SHA-256 du texte UTF-8 renvoyé par le serveur :

| Fichier | Caractères | SHA-256 | Contenu utile |
|---|---|---|---|
| 0do1i6zyoyn95.css | 56 743 | c570b296ed41aa3765e901805fc88429b738d48a68f7b44056785000ad61cf1c | équivalent de C1 : variables de police, html, body, .heading-*, .text-*, .kpi, couleurs |
| 0omzab5g-kl-z.css | 121 206 | 470e5f8a4a5a0ab55a7ac34d1d0cf2117753f680d38d0088fa5c8ca260ddbf4c | modules de composants |
| 0v780e-4ycy7p.css | 121 961 | 2095cf38a41e81fd41fa1cbf4c43b512dc996a934273ed89868f533223d2e3b3 | modules de composants |
| 3be95dl7p0-g6.css | 100 198 | ca3913f9256947f8cb3aec65261aa3146df302b71d917ff9939b1c4f7c69ed5b | sans couleur de marque |
| 38-1278x9on5z.css | 4 121 | 6a0e4d859565cf47e809e77c9b3317627a0ef6daf056978c7c10cf8f4c191a20 | petit module |
| 1oe6atdn11pd8.css | 381 | 8abe390e3c0224be56fb05483a0e0d978364c7c4f9e416039fb20a422831b95e | sans valeur retenue |

Limites : une seule page (accueil EN) ; viewport du panneau, règles desktop lues dans les media queries.
Les fichiers CSS ne sont pas redistribués. Polices chargées : montserrat et redHatDisplay (webfonts du site, non redistribuées).

## Conflits et choix

- ALL / Welcome : écarté du périmètre. Ses couleurs et ses exemples Montserrat / Roboto / Unna ne sont pas les sources des tokens corporate.
- Anciennes références Montserrat / Unna : ne remplacent pas la paire Red Hat Display / Montserrat réellement présente dans C1 et H1.
- Marque / site / slides : un site corporate n’est pas une charte de présentation. La reconstitution est annoncée comme telle.
- Or clair / or foncé : deux rôles CSS distincts conservés ; or clair en décoration, or foncé pour l’accent de texte sur blanc après calcul de contraste.
- Fond : la classe bg-white est sourcée ; son adoption comme canevas des slides est un choix du dépôt.

## Sources de l'atmosphère visuelle

Supports consultés pour la section « Atmosphère visuelle » et la grammaire de mise en page de DESIGN.md (26 novembre 2026). Lecture d'ambiance seulement : **aucune couleur, police ni taille n'en est tirée** ; les tokens restent ceux du CSS ci-dessus. Le monogramme et les motifs du Groupe ne sont pas repris.

| Support | URL | Ce qui a été observé |
|---|---|---|
| Résultats financiers (présentations) | https://group.accor.com/en/finance/financial-results | aplats bleu nuit, titres légers, chiffres très grands |
| Documents & Publications (Group Overview, Integrated Report) | https://group.accor.com/en/documents-publications | photos plein cadre légendées du lieu |
| Site Groupe | https://group.accor.com/ | boutons arrondis en pilule (`radius-rounded`, voir CSS) |

## Historique des tests

| Date | Chemin | Environnement | Assets | Résultat |
|---|---|---|---|---|
| 2026-11-25 | A — Artifacts : design system + Slides | Compte de l'auteur, **pas un environnement propre** (historique et dépôt en contexte) | DESIGN.md v0.3, pack upload-claude-design, Red Hat Display Light + Montserrat Regular (TTF OFL) | ✅ Rendu : design system « Accor Groupe — style non officiel » créé (tokens, README, 3 composants Slides, couverture) ; rapport mensuel propriétaire de 7 slides sur demo/hotel-demo.csv, polices chargées, palette et chiffres conformes. Ne vaut pas test propre (docs/05, critères 1–2 non évalués) ; export PPTX non contrôlé. |
| 2026-11-25 | A — export PPTX depuis Slides | Compte de l'auteur, pas un environnement propre | Deck de test, polices par lien Google Fonts | ✅ Polices emportées : `ppt/presentation.xml` déclare Montserrat et Red Hat Display en `embeddedFont`, quatre fichiers dans `ppt/fonts/` ; les diapositives n'utilisent que ces deux familles. Fichiers incorporés obfusqués (format Office) : graisse non contrôlée automatiquement. |

Pas de test propre A, ni de test B ou Office C consigné. Aucun statut teste.
Les vérifications automatiques contrôlent les fontes, la provenance, la synchronisation et les sept dispositions,
ainsi que le blocage de publication pour les drafts ; elles ne valent pas validation de marque ni test PowerPoint.

## À terminer

CSS en ligne recoupé le 2026-11-25 ; refaire ce contrôle avant chaque nouvelle version.
Contrôler le preview, puis le rendu Office et l’incorporation des polices. Tester les chemins A/B/C en environnement propre
et consigner compte, date, version des assets et résultat avant tout statut teste. Aucune publication publique automatique.

## Preuves CSS

Données extraites de l’archive ; les limites de provenance ci-dessus restent applicables.

```json
{
  "schemaVersion": 1,
  "retrieved": "2026-10-21",
  "originalSite": "https://group.accor.com/en",
  "archiveRepository": "tunglinwood/WebClone-results",
  "archiveRevision": "256db39d77e134675135d3934fabb154b9c5a545",
  "archiveCommittedAt": "2025-12-29T06:05:48Z",
  "originalCaptureDate": "unknown; no later than archive commit",
  "liveCssVerified": false,
  "method": "Read archived HTML/CSS through GitHub connector; no PDF fetched. Rules selected by exact CSS selectors; not a computed-style browser capture.",
  "sources": [
    {
      "archivePath": "www.accor.com/css/3590b5e47c76764f.css",
      "originalUrl": "https://group.accor.com/_next/static/css/3590b5e47c76764f.css",
      "gitBlobSha": "1a26c7bea972a94b43a4c5a001cabc916349e4e5",
      "sha256": "c1cbab90fcc0481a1b35b789dcfd1c023374dcb0f5183906890c966e51f3a194",
      "bytes": 73444
    },
    {
      "archivePath": "www.accor.com/css/f95bde1c5c069a6b.css",
      "originalUrl": "https://group.accor.com/_next/static/css/f95bde1c5c069a6b.css",
      "gitBlobSha": "c1e39461d07aba2c65f5d96ffc456c594ffbfb4d",
      "sha256": "dd94bbda02f8435bfc10b30116ef8ea5bcc9107e36e55f5d3c2f6ef07feb808d",
      "bytes": 70171
    }
  ],
  "rootFontSize": {
    "selector": "html",
    "css": ".625em",
    "assumption": "browser initial font size 16px; respects user settings",
    "remPx": 10
  },
  "rules": [
    {
      "selector": ".__variable_278a1a",
      "declarations": "--font-montserrat:\"__montserrat_278a1a\",\"__montserrat_Fallback_278a1a\"",
      "offset": 756
    },
    {
      "selector": ".__variable_6ce207",
      "declarations": "--font-red-hat-dislpay:\"__redHatDisplay_6ce207\",\"__redHatDisplay_Fallback_6ce207\"",
      "offset": 1234
    },
    {
      "selector": "body",
      "declarations": "margin:0",
      "offset": 1465
    },
    {
      "selector": ".weight-light",
      "declarations": "font-weight:300",
      "offset": 11701
    },
    {
      "selector": ".weight-regular,body",
      "declarations": "font-weight:400",
      "offset": 11731
    },
    {
      "selector": ".weight-medium",
      "declarations": "font-weight:500",
      "offset": 11768
    },
    {
      "selector": ".heading-1,.heading-2,.heading-3,.heading-4,.heading-5,.headline,.kpi,.text-giga",
      "declarations": "font-family:var(--font-red-hat-dislpay)",
      "offset": 11954
    },
    {
      "selector": ".text-body,.text-large,.text-medium,.text-small,body",
      "declarations": "font-family:var(--font-montserrat)",
      "offset": 12075
    },
    {
      "selector": ".heading-1",
      "declarations": "font-size:4.8rem;font-weight:300;line-height:1.2",
      "offset": 12163
    },
    {
      "selector": ".heading-2",
      "declarations": "font-size:2.8rem;font-weight:300;line-height:1.3",
      "offset": 12223
    },
    {
      "selector": ".heading-2",
      "declarations": "font-size:4rem;line-height:1.2",
      "offset": 12307
    },
    {
      "selector": ".heading-3",
      "declarations": "font-size:2.4rem;font-weight:300;line-height:1.3",
      "offset": 12350
    },
    {
      "selector": ".heading-3",
      "declarations": "font-size:3.6rem;line-height:1.2",
      "offset": 12434
    },
    {
      "selector": ".heading-4",
      "declarations": "font-size:2.2rem;font-weight:300;line-height:1.3",
      "offset": 12479
    },
    {
      "selector": ".heading-4",
      "declarations": "font-size:2.8rem;line-height:1.2",
      "offset": 12563
    },
    {
      "selector": ".heading-5",
      "declarations": "font-size:2rem;font-weight:300;line-height:1.3",
      "offset": 12608
    },
    {
      "selector": ".heading-5",
      "declarations": "font-size:2.4rem;line-height:1.2",
      "offset": 12690
    },
    {
      "selector": ".headline",
      "declarations": "font-size:1.4rem;font-weight:500;line-height:1.3;letter-spacing:.14rem;text-transform:uppercase",
      "offset": 12735
    },
    {
      "selector": ".headline",
      "declarations": "font-size:1.6rem;line-height:1.2;letter-spacing:.16rem",
      "offset": 12865
    },
    {
      "selector": ".kpi",
      "declarations": "font-size:10rem;font-weight:300;line-height:1.2",
      "offset": 12931
    },
    {
      "selector": ".kpi",
      "declarations": "font-size:11.5rem",
      "offset": 13008
    },
    {
      "selector": ".text-giga",
      "declarations": "font-size:4.8rem;font-weight:300;line-height:1.2",
      "offset": 13032
    },
    {
      "selector": ".text-giga",
      "declarations": "font-size:7.2rem",
      "offset": 13116
    },
    {
      "selector": ".text-large",
      "declarations": "font-size:2.4rem;line-height:1.4",
      "offset": 13145
    },
    {
      "selector": ".text-medium",
      "declarations": "font-size:1.8rem;line-height:1.4",
      "offset": 13190
    },
    {
      "selector": ".text-body,body",
      "declarations": "font-size:1.6rem;line-height:1.4",
      "offset": 13236
    },
    {
      "selector": ".text-small",
      "declarations": "font-size:1.4rem;line-height:1.4",
      "offset": 13285
    },
    {
      "selector": "html",
      "declarations": "box-sizing:border-box",
      "offset": 13330
    },
    {
      "selector": "html",
      "declarations": "font-size:.625em;scroll-behavior:smooth;scroll-padding-top:200px",
      "offset": 14145
    },
    {
      "selector": "body",
      "declarations": "-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;color:#050033",
      "offset": 14215
    },
    {
      "selector": ".container",
      "declarations": "--layout-width:1200px;--layout-padding:16px;display:grid;grid-template-columns:1fr min(100% - var(--layout-padding)*2,var(--layout-width)) 1fr",
      "offset": 14681
    },
    {
      "selector": ".container",
      "declarations": "--layout-padding:32px;grid-template-columns:1fr min(100% - var(--layout-padding)*2,var(--layout-width)) 1fr",
      "offset": 14889
    },
    {
      "selector": ".grid",
      "declarations": "--grid-columns-number:4;--grid-gap:16px;display:grid;grid-template-columns:repeat(var(--grid-columns-number),1fr);grid-column-gap:var(--grid-gap);column-gap:var(--grid-gap)",
      "offset": 15453
    },
    {
      "selector": ".grid",
      "declarations": "--grid-columns-number:12;--grid-gap:24px",
      "offset": 15656
    },
    {
      "selector": ".radius-s",
      "declarations": "border-radius:8px",
      "offset": 15704
    },
    {
      "selector": ".radius-rounded",
      "declarations": "border-radius:9999px",
      "offset": 15732
    },
    {
      "selector": ".bg-blue",
      "declarations": "background-color:#050033",
      "offset": 16308
    },
    {
      "selector": ".text-blue",
      "declarations": "color:#050033",
      "offset": 16342
    },
    {
      "selector": ".bg-gold",
      "declarations": "background-color:#b88d5b",
      "offset": 16401
    },
    {
      "selector": ".text-gold",
      "declarations": "color:#b88d5b",
      "offset": 16435
    },
    {
      "selector": ".bg-gold-accessible",
      "declarations": "background-color:#9c6d36",
      "offset": 16494
    },
    {
      "selector": ".text-gold-accessible",
      "declarations": "color:#9c6d36",
      "offset": 16539
    },
    {
      "selector": ".bg-cream",
      "declarations": "background-color:#ede4d4",
      "offset": 16620
    },
    {
      "selector": ".bg-champagne",
      "declarations": "background-color:#fbf8f4",
      "offset": 16716
    },
    {
      "selector": ".bg-white",
      "declarations": "background-color:#fff",
      "offset": 17688
    },
    {
      "selector": ".text-white",
      "declarations": "color:#fff",
      "offset": 17720
    }
  ],
  "markupContexts": [
    {
      "element": "html",
      "class": "__variable_278a1a __variable_6ce207",
      "style": null
    },
    {
      "element": "section",
      "class": "uiMainHero_root__6dI81 uiMainHero_root--animation-enabled__ldMjD container HomePreviewRenderer_hero__Rgplh",
      "style": null
    },
    {
      "element": "h1",
      "class": "uiMainHero_title__Un1CV mb-7 text-giga weight-light text-white",
      "style": null
    },
    {
      "element": "a",
      "class": "uiButton_root__xVOUj px-3 py-2 pa-sm-3 bg-white border-thin border-gold-accessible g-1 uiButton_primary__aMkse uiMainHero_cta__hyy2m",
      "style": null
    },
    {
      "element": "section",
      "class": "uiGlobe_root__KI_oZ",
      "style": null
    },
    {
      "element": "h2",
      "class": "title heading-2 text-blue",
      "style": null
    },
    {
      "element": "a",
      "class": "uiButton_root__xVOUj px-3 py-2 pa-sm-3 bg-white border-thin border-gold-accessible g-1 uiButton_primary__aMkse",
      "style": null
    },
    {
      "element": "section",
      "class": "uiFlagships_root__cdqER",
      "style": "height:nulldvh"
    },
    {
      "element": "h2",
      "class": "uiFlagships_title__MVXm3 mb-1 mb-md-2 heading-2 text-blue",
      "style": null
    },
    {
      "element": "section",
      "class": "uiOtherBrands_root__PaeUL container bg-champagne pb-5 pt-5 pt-sm-12 Flagships_brand-slider__1dPqP mt-5",
      "style": null
    },
    {
      "element": "h2",
      "class": "uiOtherBrands_title__yk5q5 heading-2 text-gold mb-5",
      "style": null
    },
    {
      "element": "a",
      "class": "uiButton_root__xVOUj px-3 py-2 pa-sm-3 bg-white border-thin border-gold-accessible g-1 uiButton_primary__aMkse uiOtherBrands_button__undcu mt-4",
      "style": null
    },
    {
      "element": "section",
      "class": "uiRebounce_root__qI9Qr uiRebounce_root--slider-md__ObzHA container",
      "style": null
    },
    {
      "element": "h2",
      "class": "title heading-2",
      "style": null
    },
    {
      "element": "h3",
      "class": "uiCard_title__DVBIG heading-2 text-gold-accessible",
      "style": null
    },
    {
      "element": "h3",
      "class": "uiCard_title__DVBIG heading-2 text-gold-accessible",
      "style": null
    },
    {
      "element": "h3",
      "class": "uiCard_title__DVBIG heading-2 text-gold-accessible",
      "style": null
    },
    {
      "element": "section",
      "class": "uiBento_root__gE3Uo container",
      "style": null
    },
    {
      "element": "h2",
      "class": "title heading-2 text-blue",
      "style": null
    },
    {
      "element": "h3",
      "class": "headline",
      "style": null
    },
    {
      "element": "h3",
      "class": "headline",
      "style": null
    },
    {
      "element": "h3",
      "class": "headline",
      "style": null
    },
    {
      "element": "h3",
      "class": "headline",
      "style": null
    },
    {
      "element": "a",
      "class": "uiButton_root__xVOUj px-3 py-2 pa-sm-3 bg-white border-thin border-gold-accessible g-1 uiButton_primary__aMkse uiFooter_newsletter-button__Xklfj",
      "style": null
    },
    {
      "element": "h3",
      "class": "",
      "style": null
    },
    {
      "element": "h3",
      "class": "",
      "style": null
    },
    {
      "element": "h3",
      "class": "",
      "style": null
    },
    {
      "element": "h3",
      "class": "",
      "style": null
    }
  ],
  "desktopBreakpointPx": 768,
  "limitations": [
    "Third-party archive of original corporate webpage data; current live CSS and independent archive integrity not verified.",
    "Global typography desktop overrides at min-width 768px; rules include both mobile and desktop values.",
    "No logo, source image, complete site code or proprietary webfont redistributed.",
    "Web-to-slide adaptation and readability minima are repository decisions, not Accor brand rules."
  ],
  "componentRules": [
    {
      "selector": ".uiButton_primary__aMkse .uiButton_label__q1Eff,.uiButton_secondary__xTxyO .uiButton_label__q1Eff",
      "declarations": "font-weight:400!important",
      "offset": 1074
    },
    {
      "selector": ".uiButton_primary__aMkse:hover:not(:disabled)",
      "declarations": "background-color:#b88d5b;border-color:#b88d5b;color:#fff",
      "offset": 1306
    },
    {
      "selector": ".uiButton_primary__aMkse:active:not(:disabled)",
      "declarations": "background-color:#9c6d36;border-color:#9c6d36;color:#fff",
      "offset": 1566
    },
    {
      "selector": ".uiButton_primary__aMkse:disabled",
      "declarations": "background-color:#e5e7eb;border-color:#e5e7eb;color:#8f95a0;cursor:not-allowed",
      "offset": 1828
    }
  ],
  "htmlSource": {
    "originalEntryUrl": "https://www.accor.com",
    "archivePath": "www.accor.com/index.html",
    "gitBlobSha": "706b9e4ebfb28a6905600a9eb2d8e906a6cc2ef5",
    "sha256": "23c4f05b0d8a80f9003e576656b5886bba6d49b078a3c3ec327a470e3cbacb30"
  }
}
```

## Validation de cette version

20 tests Python réussis ; deux fontes statiques OFL vérifiées ; sept dispositions PowerPoint et exports synchronisés.
La racine 10px/rem est conservée avant application des minima de projection. Contraste sur blanc : bleu 19,92:1, or foncé 4,51:1.
Le preview est généré ; Chromium local ne peut pas démarrer dans le sandbox, donc aucun contrôle visuel n’est revendiqué.
Lint officiel à confirmer par le CI. Rendu Office, incorporation et essais propres A/B/C restent à faire.
