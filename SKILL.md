---
name: hotel-brand-design
description: Produit des rapports et présentations PowerPoint au style d'un groupe hôtelier (Accor, Marriott, Hilton, IHG, Hyatt, groupes français…) à partir d'une bibliothèque de design systems non officiels (brands/) et de modèles de rapports communs (templates/rapports/ — rapport mensuel propriétaire, revue budgétaire, point GM, suivi de projet), et construit le design system d'un nouveau groupe à partir de son CSS public pour Claude Design. Utiliser ce skill DÈS QUE l'utilisateur demande un rapport, un deck, des slides ou un template « au style de » / « aux couleurs de » un hôtel ou un groupe hôtelier (ex. « fais un rapport mensuel propriétaire style Marriott », « prepare a monthly owner report in Hilton style »), veut ajouter un groupe, créer un DESIGN.md ou une charte pour Claude Design, ou demande comment déployer une charte dans Claude Design — même si les mots « design system » ou « Claude Design » ne sont pas prononcés.
---

# Style de groupe hôtelier → rapport PowerPoint

## Choix du chemin

- **A : Claude / Artifacts, en priorité** — Slides pour les rapports et présentations, Design pour les visuels et prototypes ; créer le design system dans une conversation. Réutiliser `brands/<groupe>/exports/upload-claude-design/` (nom historique, compatible avec cette préparation).
- **Recours limité à Claude Design autonome** — uniquement après une limite constatée dans Artifacts, et si la fonction requise est effectivement disponible dans l’application autonome. Expliquer la limite, le travail à y poursuivre et le retour au contrôle qualité. Ne pas y envoyer systématiquement l’utilisateur ; fermeture le 14 décembre 2026. Voir docs/02 pour les droits et les solutions de repli.
- **B : IA générique** — même préparation Part A, puis contenu Part B uniquement ; utiliser `exports/prompt-kit.md`, `prompts/03-generation-universelle.md` et `docs/06-chemin-b-ia-generique.md`.
- **C : PowerPoint sans IA** — ouvrir le `.potx` généré, remplir le rapport ; suivre `docs/07-chemin-c-powerpoint.md`.

Les exports sont générés depuis les tokens YAML de DESIGN.md. Ne jamais les modifier manuellement.
Une marque brouillon reste annoncée comme telle ; la création des exports ne vaut pas validation A/B/C.


Trois couches, strictement séparées :

| Couche | Dossier | Change quand… |
|---|---|---|
| **Méthode** | `SKILL.md`, `docs/`, `prompts/`, `scripts/` | on améliore la procédure |
| **Groupes** (la forme) | `brands/<groupe>/` : `DESIGN.md`, `PARAMETRES.md`, `SOURCES.md` | un site de groupe change |
| **Rapports** (le fond) | `templates/rapports/` : un modèle par type de rapport, commun à tous les groupes | un besoin métier change |

Changer une couleur ne touche que `DESIGN.md` ; changer la structure d'un rapport ne touche que
son modèle.

## Parcours rapide — « rapport X au style Y »

C'est le cas le plus fréquent. Le dérouler dans l'ordre, sans le demander à l'utilisateur :

1. **Groupe.** Identifier Y et ouvrir `brands/<y>/SOURCES.md`.
   - Dossier absent → le dire, proposer de l'ajouter (phases 0-4 ci-dessous) ou de choisir un
     groupe existant. Ne jamais improviser un style.
   - Statut `brouillon` (🔓) → prévenir en une phrase que ce style n'est pas encore testé.
   - `readiness: research` → sources ou tokens encore incomplets : ne pas générer de design, de preview de marque ni d’exports, même avec `--draft`. Expliquer les lacunes depuis SOURCES.md / DESIGN.md et poursuivre la collecte.
   - Toujours annoncer la **date d'extraction** : les valeurs peuvent avoir changé depuis.
   - Si `date_archive` est renseignée, annoncer aussi cette date et la provenance indirecte ; ne pas présenter le jour de lecture de l’archive comme une vérification du CSS actuel.
2. **Rapport.** Choisir le modèle dans `templates/rapports/` (index : `templates/rapports/README.md`).
   Si la demande est ambiguë, proposer le plus proche et le dire.
3. **Données.** Dérouler la **Partie A** du modèle : une question à la fois. Si l'utilisateur n'a
   pas de données ou veut un exemple, proposer un **hôtel et des chiffres fictifs**, cohérents
   entre eux, et le mentionner sur la couverture.
4. **Contenu.** Produire `CONTENU-<rapport>.md` = **Partie B uniquement**, remplie. Rien d'autre
   dans ce fichier (pas de Partie A, pas de sources, pas de notes).
5. **Mise en forme.** Trois chemins :
   - **Voie A — Artifacts / Slides** (recommandée) : continuer dans Claude avec le design system
     du groupe actif, joindre `CONTENU-<rapport>.md` et utiliser `prompts/03-mise-en-page-deck.md`.
     Si le design system manque, le créer depuis la conversation avec DESIGN.md (polices chargées par lien
     Google Fonts, aucun fichier à installer ; docs/02 § Polices), puis comparer au `preview.html` (docs/02). Faire la conception, les retouches et l’export dans
     Artifacts dès que ces fonctions y sont disponibles. Pour les autres visuels, choisir Design.
     Une limite réelle doit être décrite avant de proposer un recours ciblé à l’application autonome ;
     ne pas supposer qu’elle contourne les permissions ou les limites du forfait.
   - **Voie B — IA générique** : transmettre le kit généré et le contenu Part B uniquement au chat autorisé. Obtenir titres, textes, tableaux et séries par gabarit ; reporter dans le `.potx` (docs/06).
   - **Voie C — PowerPoint sans IA** : ouvrir le `.potx`, choisir ses dispositions et remplir les zones selon le modèle métier (docs/07).
6. **Contrôle.** Dérouler `prompts/04-controle-qualite.md` sur le fichier exporté.

## Règles permanentes

1. **Aucune valeur inventée.** Une couleur, une police, une taille n'entre dans DESIGN.md que si
   elle vient d'une source réelle et datée (CSS du site, charte PDF publique). Sinon : `Known Gaps`.
2. **Source réelle > impression visuelle.** Toujours lire les variables `:root` avant de conclure
   (cas d'origine : fond beige et terracotta mat, là où l'on attendait blanc / bleu / orange).
3. **Deux sources en conflit → demander.** Les poser côte à côte, UNE question, réponse recommandée.
4. **DESIGN.md fait foi pour la forme, le fichier de contenu pour le fond.**
5. **Style non officiel.** Jamais de logo (ni dessiné, ni importé) ; emplacement laissé vide.
   Ne jamais présenter un rendu comme la charte officielle d'un groupe.
6. **Polices : le nom officiel est conservé, la production se fait en Google Fonts.** Famille identique sur Google Fonts →
   l’utiliser ; sinon le substitut Google Fonts indiqué en deuxième position de la pile `fontFamily`, signalé « substitut ».
   Chargement par lien Google Fonts, jamais par fichier (docs/02 § Polices). Jamais de fichier propriétaire ; TTF libres avec OFL.txt.
7. **Pas de donnée réelle dans les exemples**, pas de fausse interface. Hôtels et chiffres fictifs.
8. **Une question à la fois.** Ce qui se trouve dans un fichier du dépôt se lit, ne se demande pas.
9. **Une grammaire par groupe, tirée de sa culture.** La mise en page d'un groupe ne recolore jamais
   celle d'un autre : elle part de la culture et de l'image du groupe (supports investisseurs, rapport
   annuel, site corporate) et suit la grammaire de son DESIGN.md (§ Atmosphère visuelle et § Grammaire
   de mise en page). Exemples : IHG confiant et direct (aplats francs), Accor moderne et dynamique
   (chiffres monumentaux, pilules), Marriott discret et haut de gamme, posé et rigoureux (noir et blanc,
   courbe photo, inversions). Méthode : docs/04 § Grammaire de mise en page.

## Ajouter un groupe — 6 phases

Détail : `docs/01-workflow.md` ; répartition des rôles, F12 et polices : `docs/04-ajouter-un-groupe.md`.

| Phase | Objet | Sortie |
|---|---|---|
| 0 | Paramètres | `brands/<groupe>/PARAMETRES.md` + `SOURCES.md` (depuis `templates/marque/`) |
| 1 | Collecte des sources (CSS `:root`, charte publique) | sources datées dans `SOURCES.md` |
| 2 | Extraction | `brands/<groupe>/DESIGN.md` (`scripts/extract_css_tokens.py`, `prompts/01`) |
| 3 | Règles de présentation et grammaire propre au groupe | section `## Slides` (dont § Grammaire) et § Atmosphère visuelle de DESIGN.md |
| 4 | Design system dans Claude / Artifacts | design system publié (`docs/02`, `prompts/02`) |
| 5-6 | Premier rapport + test en environnement propre | statut `teste` ✅ (`docs/05`) |

Claude fait les phases 0, 2, 3, 5 et la checklist ; l'utilisateur copie le CSS (F12), déploie dans
Artifacts et exporte si les outils de la session ne permettent pas ces actions. Claude guide les étapes manuelles nécessaires ; il n’impose pas l’application autonome.

## Fichiers

- `brands/<groupe>/` — un dossier par groupe (Accor, IHG, Marriott)
- `templates/rapports/` — modèles de rapports (Partie A préparation, Partie B mise en page)
- `templates/marque/` — modèles DESIGN, PARAMETRES, SOURCES pour un nouveau groupe
- `docs/01-workflow.md` — les 6 phases · `docs/02-…` — Claude Design · `docs/03-…` — leçons
  (dont pilote Accor) · `docs/04-…` — ajouter un groupe · `docs/05-…` — tests et publication
- `prompts/` — textes à coller (extraction, design system, mise en page, contrôle)
- `scripts/extract_css_tokens.py` — brouillon de tokens depuis un CSS
- `scripts/generer_apercu.py` — `preview.html` d'un groupe (palette, typographie, slides fictives)
- `scripts/generer_exports.py` — tokens YAML → assets A, prompt kit B, template C ; `.potx` provisoire jusqu’à incorporation
- `scripts/verifier_depot.py` — contrôles historiques + synchronisation, OFL, polices incorporées et tableau du README
- `brands/<groupe>/preview.html` — aperçu à ouvrir dans un navigateur pour vérifier le style
