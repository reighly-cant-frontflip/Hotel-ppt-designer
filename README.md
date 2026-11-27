# hotel-ppt-designer

**Des rapports d’hôtel au style des grands groupes hôteliers, faits avec Claude : une bibliothèque de styles non officiels, des modèles de rapports prêts à l’emploi, et la méthode pour en ajouter.**

**EN —** Hotel reports and decks in the style of major hotel groups, built with Claude: a library of unofficial styles, ready-to-use report templates, and the method to add more groups.

> ⚠️ **Projet non officiel / Unofficial project.** Voir l’[avertissement](#avertissement--disclaimer).

![Même rapport mensuel propriétaire, trois groupes : IHG, Accor, Marriott (hôtel et chiffres fictifs)](docs/images/comparaison-ihg-accor-marriott.png)

*Le même rapport mensuel propriétaire, mêmes chiffres fictifs, dans trois styles. Couleurs et polices viennent du CSS public de chaque groupe ; la mise en page est tirée de sa culture et de son image.*

## Trois groupes, trois caractères

| Groupe | Caractère | Élément signature | Aperçus |
|---|---|---|---|
| IHG | confiant et direct | intercalaire orange pleine page, couverture en mosaïque de photos | [1–5](docs/images/ihg-grammaire-1.png) · [6–10](docs/images/ihg-grammaire-2.png) |
| Accor | moderne et dynamique | chiffres monumentaux très légers, cadres photo en pilule | [1–5](docs/images/accor-grammaire-1.png) · [6–10](docs/images/accor-grammaire-2.png) |
| Marriott International | discret et haut de gamme, posé et rigoureux | photo à bord courbe, inversions blanc sur noir | [1–5](docs/images/marriott-grammaire-1.png) · [6–10](docs/images/marriott-grammaire-2.png) |

Chaque groupe a sa grammaire de mise en page (dix gabarits) dans `brands/<groupe>/DESIGN.md`. Méthode pour un nouveau groupe : [docs/04](docs/04-ajouter-un-groupe.md).

## Démarrer en trois minutes

1. `Code → Download ZIP` sur cette page.
2. Dans claude.ai : **Settings → Skills** → importer le ZIP.
3. Nouvelle conversation : « Fais un rapport mensuel propriétaire au style Accor » (or « Prepare a monthly owner report in IHG style »).
4. Claude pose ses questions, construit le deck dans Slides ; vous l’exportez en PPTX ou PDF.

**Rien à installer** : les polices sont chargées par Google Fonts et suivent l’export.

## Quel outil, quel chemin ? / Which tool, which path?

| Outil disponible | Chemin | Sortie |
|---|---|---|
| Claude avec Artifacts (Slides / Design) | **A · recommandé** | Rapport complet avec la grammaire du groupe ; édition dans le canevas, export PPTX / PDF |
| Copilot, ChatGPT ou autre chat autorisé | **B** | Contenu numéroté par gabarit, à reporter dans le `.potx` |
| PowerPoint de bureau, sans IA | **C** | Rapport à remplir depuis le `.potx` |

- **A** : [guide Artifacts](docs/02-deploiement-claude-design.md). Rapports dans **Slides**, autres visuels dans **Design**, design system créé dans la conversation. Claude Design autonome (fermeture le 14 décembre 2026) n’est qu’un recours ponctuel.
- **B** : [guide IA générique](docs/06-chemin-b-ia-generique.md) et `brands/<groupe>/exports/prompt-kit.md`.
- **C** : [guide PowerPoint](docs/07-chemin-c-powerpoint.md) et `brands/<groupe>/exports/<groupe>.potx`.

**Limites de B et C** : la grammaire propre à chaque groupe n’existe que dans le chemin A. Les `.potx` des chemins B et C portent les couleurs et polices du groupe sur sept gabarits communs ; ils n’incorporent pas les polices (installer les TTF fournies, sinon PowerPoint affiche une police de repli).

## Groupes disponibles

<!-- TABLE-GROUPES:DEBUT -->
| Groupe | Dossier | Version | Extraction CSS | Statut | Remarque |
|---|---|---|---|---|---|
| Accor | `brands/accor/` | 0.3 | 2026-11-25 | 🔓 brouillon | corporate : CSS en ligne recoupé 2026-11-25 |
| IHG | `brands/ihg/` | 0.1 | 2026-11-25 | 🔓 brouillon | corporate : CSS en ligne lu le 2026-11-25 |
| Marriott International | `brands/marriott/` | 0.1 | 2026-11-25 | 🔓 brouillon | corporate : CSS en ligne lu le 2026-11-25 |
<!-- TABLE-GROUPES:FIN -->

✅ testé = rapport généré et contrôlé en environnement propre (`docs/05`) ·
🔓 brouillon = pas encore testé en environnement propre, à utiliser avec prudence.

La v1.0 publie les trois groupes au statut brouillon : utilisables, pas encore validés par un test indépendant. Retours bienvenus dans les issues.
Prochains groupes envisagés : Hilton, Hyatt ou un groupe français (contributions bienvenues).
Tableau généré par `python scripts/verifier_depot.py --maj-readme`.

**Les valeurs datent de leur extraction.** Un site peut changer après cette date.

## Rapports disponibles

| Modèle | Public | Slides |
|---|---|---|
| Rapport mensuel propriétaire | propriétaire, asset manager | 8 |
| Revue budgétaire | propriétaire, direction régionale | 9 |
| Point GM | GM, comité de direction | 6 |
| Suivi de projet | comité de pilotage | 6 |
| Présentation libre | tout public | 6 |

Détail : [`templates/rapports/`](templates/rapports/).

## Principe — trois couches

```
 MÉTHODE                 GROUPES (la forme)             RAPPORTS (le fond)
 SKILL.md, docs/,        brands/<groupe>/               templates/rapports/
 prompts/, scripts/      DESIGN.md · PARAMETRES.md      mensuel propriétaire · budget
                         SOURCES.md                     point GM · suivi de projet
        │                        │                               │
        └──────────── « rapport mensuel propriétaire au style Marriott » ──────┘
                                         ↓
                    CONTENU-<rapport>.md → Artifacts / Slides → .pptx
```

Chaque `DESIGN.md` suit le [format design.md](https://github.com/google-labs-code/design.md)
(ordre des sections, tokens, `omitted`) et passe `npx @google/design.md lint` sans erreur.

Un dossier `readiness: research` documente les sources et lacunes d’un groupe en cours de collecte ; il ne permet pas encore la génération.

Changer une couleur → `brands/<groupe>/DESIGN.md`. Changer la structure d'un rapport →
`templates/rapports/`. Les deux évoluent indépendamment.

## Installation

**Comme skill Claude (recommandé pour A)** — voir « Démarrer en trois minutes ». Selon la version de
l’interface, la section **Skills** se trouve sous *Capabilities* ou *Customize*. Le ZIP GitHub contient
bien un dossier avec `SKILL.md` à sa racine.

**Comme fichiers de Projet Claude** — téléverser `SKILL.md`, `brands/`, `templates/` et `docs/` dans
les fichiers du Projet, puis ajouter dans ses instructions : « Suivre SKILL.md pour toute demande de
rapport ou de présentation au style d'un groupe hôtelier ».

**Directement dans Claude / Artifacts** — prendre `brands/<groupe>/DESIGN.md` et suivre
`docs/02-deploiement-claude-design.md`.

## Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `SKILL.md` | Procédure lue par Claude (parcours rapide + ajout d'un groupe) |
| `brands/<groupe>/` | `DESIGN.md` (format officiel design.md, atmosphère visuelle, grammaire de mise en page, Known Gaps), `PARAMETRES.md`, `SOURCES.md` (sources datées, polices, conflits, tests), `preview.html` (aperçu à ouvrir dans un navigateur) |
| `templates/rapports/` | Modèles de rapports communs à tous les groupes |
| `templates/marque/` | Modèles pour ajouter un groupe |
| `docs/01` à `docs/08` | Workflow, Artifacts et Claude Design, leçons apprises, ajout d'un groupe (dont la grammaire), tests et publication, chemins B et C, conventions financières |
| `prompts/` | 4 textes à coller (extraction, design system, mise en page, contrôle) |
| `scripts/` | `extract_css_tokens.py` (brouillon de tokens) · `generer_apercu.py` (preview.html) · `verifier_depot.py` (contrôles, lint officiel, tableau) |

## Contribuer un groupe

1. Copier le bloc `:root` et les règles `body`, `h1`–`h6` du site du groupe (F12 — voir `docs/04`).
2. Joindre la charte PDF si elle est **publique**.
3. Claude génère `DESIGN.md` sourcé et daté, liste les conflits ; le contributeur tranche.
4. Définir la grammaire de mise en page à partir de la culture du groupe (`docs/04`), la faire valider.
5. Test en environnement propre (`docs/05`) avant de passer en ✅.

Aucun logo ni fichier de police propriétaire. TTF statiques OFL uniquement sous `fonts/`, avec leur véritable `OFL.txt`.

## Règles non négociables

- Aucune couleur, police ou taille inventée : tout vient d'une source publique datée, sinon `Known Gaps`.
- Polices propriétaires : le nom seulement, avec un substitut libre explicitement marqué « substitut ».
- Pas de logo, pas d'interface simulée, pas de donnée réelle d'hôtel : exemples fictifs uniquement.

## Quick overview (English)

- Three layers: the method (`SKILL.md`, `docs/`), the group style library (`brands/<group>/`) and the report templates (`templates/rapports/`).
- Ask “Prepare a monthly owner report in Marriott style”: Claude reads `brands/marriott/DESIGN.md`, applies the monthly owner report template, asks for the figures one at a time (or uses a fictional hotel), builds the deck in Claude’s Slides with Marriott’s layout grammar, and you export it to PPTX or PDF. No font to install.
- Each group has its own layout grammar: IHG confident and direct, Accor modern and dynamic, Marriott understated and upscale, calm and rigorous. A new group starts from its own culture and image (`docs/04`).
- Colours and fonts come only from each group’s public website CSS, with source and date. Licensed fonts are named only; the identical or closest Google Fonts family is used and marked as a substitute. No logos, no proprietary font files.
- Paths B and C (generic AI chat, PowerPoint template) carry the colours, fonts and seven common layouts; the group-specific grammar exists only in path A.
- Status: ✅ tested in a clean environment / 🔓 draft.

## Avertissement / Disclaimer

**FR —** Ce dépôt est un projet personnel et **non officiel**. Il n'est ni affilié, ni approuvé,
ni sponsorisé par aucun des groupes ou marques hôtelières cités. Les noms de groupes et de marques
appartiennent à leurs titulaires et ne sont cités qu'à titre descriptif. Les styles proposés sont
des reconstitutions à partir d'éléments publiquement accessibles (feuilles de style de sites web,
chartes publiées), à une date donnée ; ils ne constituent pas les chartes graphiques officielles
et ne doivent pas être présentés comme telles. Le dépôt **ne contient aucun logo ni aucune police propriétaire** ; seules les TTF statiques SIL OFL 1.1 accompagnées de leur licence sont distribuées. L'utilisateur reste seul responsable de l'usage qu'il fait des supports produits,
notamment du respect des droits de marque et des règles de communication de son employeur.
Tous les exemples utilisent des hôtels et des chiffres fictifs.

**EN —** This is an unofficial personal project, not affiliated with, endorsed or sponsored by any
hotel group or brand mentioned. Brand names belong to their owners and are used descriptively
only. Styles are dated reconstructions from publicly available sources and are not official brand
guidelines. No logos or proprietary fonts are included. Only static SIL OFL 1.1 fonts with their licenses are distributed. Users are responsible for how they use the
generated material. All examples use fictional hotels and figures.

## Crédits

- Format `design.md` (tokens YAML + règles en prose) : google-labs-code.
- Variante Claude Code (annexe du workflow) inspirée de `zarazhangrui/frontend-slides`.
- Déploiement : documentation officielle Claude Design (support.claude.com).

Code : MIT (`LICENSE`). Documentation et paramètres : CC BY 4.0 (`LICENSE-CONTENT`). Polices : SIL OFL 1.1 selon les licences jointes. La licence ne s'étend pas aux
marques, noms ni identités visuelles des groupes cités.

## Exports reproductibles (mainteneur)

```sh
python -m pip install -r requirements.txt
npm ci --ignore-scripts
python scripts/generer_exports.py --brand accor
python scripts/generer_apercu.py brands/accor/DESIGN.md
python scripts/verifier_depot.py --require-lint --maj-readme
python -m unittest discover -s tests -v
```

L’utilisateur B/C n’a pas besoin de Python ou Node : télécharger les exports directement.
DESIGN.md conserve le front matter YAML Google. Les rôles `export-slides` dans Slides référencent ces tokens : aucune palette JSON à maintenir.
Le script génère tous les fichiers dans exports/ ; ne jamais les retoucher à la main.

La copie PowerPoint avec polices incorporées est conservée séparément dans `brands/<marque>/powerpoint/` ; le script la contrôle puis l’importe.
Voir docs/07. `--release` impose lint officiel, sources, statut testé et un test du chemin A en environnement propre réussi ; le `.potx` incorporé est facultatif.
Les sources de marque manquantes figurent dans Known Gaps ; les sources exactes des polices sont dans fonts/PROVENANCE.json.

Ajouter une marque : copier `brands/_template/`. Les modèles historiques `templates/marque/` restent disponibles.
Contributions : [CONTRIBUTING.md](CONTRIBUTING.md). Conventions : [docs/08](docs/08-conventions-financieres.md). Données fictives communes : `demo/hotel-demo.csv`.
