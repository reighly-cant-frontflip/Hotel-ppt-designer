# Claude / Artifacts en priorité — design system, Slides et Design

> Documentation officielle vérifiée le 20 octobre 2026 ; procédure mise à jour le 21 octobre.
> Le nom de ce fichier et celui de `upload-claude-design/` sont conservés pour les liens et exports existants.

## 1. Choisir le bon artifact

Effectuer dans **Artifacts** toutes les étapes qu’il prend en charge, depuis une conversation Claude ou l’onglet Artifacts :

- **Slides** : rapports hôteliers et présentations ; édition sur le canevas, présentation et export PowerPoint / PDF.
- **Design** : visuels, prototypes, one-pagers et autres compositions visuelles.
- **Design system** : demander sa création dans une conversation à partir des fichiers de marque ; le sélectionner pour les designs et decks suivants.

La présence du nom « Claude Design » ne signifie pas qu’il faut ouvrir l’application autonome.
Ne pas imposer de transfert entre applications quand Artifacts permet de poursuivre le travail.

## 2. Préparer les fichiers et vérifier les droits

Utiliser `brands/<groupe>/exports/upload-claude-design/` : DESIGN.md et SOURCES.md suffisent pour Artifacts.
Les TTF du pack servent au chemin C et à la provenance ; dans Artifacts, les polices se chargent par Google Fonts (ci-dessous).
Ce nom historique désigne aussi le pack à fournir à Claude / Artifacts ; aucune copie manuelle des exports.
Ajouter éventuellement des captures autorisées. Aucun logo fourni ni généré.

Vérifier que **Cloud code execution and file creation** et les templates Artifacts nécessaires sont activés.
Les design systems sont en bêta sur Pro, Max, Team et Enterprise ; sur Enterprise, un propriétaire doit les activer.
Sur Team / Enterprise, vérifier aussi les permissions de création, publication et choix du système par défaut.
La disponibilité de Design ne garantit pas celle des design systems. Si le compte ne permet pas une étape,
expliquer le droit ou le forfait requis ; ne pas affirmer que l’application autonome contourne la restriction.

### Polices : Google Fonts, rien à installer

Tout le chemin A se fait dans Claude : le lecteur n’installe aucune police sur son ordinateur.
Dans le design system, un deck ou un design, chaque famille de DESIGN.md est déclarée par un **lien Google Fonts**, jamais par un fichier :

```
https://fonts.googleapis.com/css2?family=<Famille+Avec+Plus>:wght@<poids>&display=swap
```

- Les polices s’affichent alors dans l’artifact, en présentation et dans le PDF exporté.
- L’export PowerPoint de Slides **emporte** les familles Google Fonts liées, sauf celles dont la licence réserve le nom
  (liste tenue par le type Slides, ex. IBM Plex Sans, Playfair Display, Lora, Source Serif 4) et les familles CJK.
  Une famille de cette liste ne doit pas servir de police de marque ou de substitut (docs/04).
- Dans le `tokens.json` du design system : `type.fonts` vide, familles nommées dans `type.families` ; le README du système donne les liens.
- Contrôle : ouvrir le PPTX exporté et vérifier que les familles s’affichent sans substitution, ou que `ppt/fonts/` du fichier les contient.

## 3. Créer ou sélectionner le design system dans Claude

1. Continuer dans la conversation ou ouvrir Artifacts ; joindre les fichiers du pack.
2. Utiliser `prompts/02-creation-design-system.md` pour créer « <Groupe> — style non officiel ».
3. Comparer au DESIGN.md et à `brands/<groupe>/preview.html` : valeurs hex, familles, poids, fond, grilles et composants Slides.
4. Vérifier une slide test. Toute substitution de police doit être signalée et conforme au substitut libre déclaré.
5. Gérer les systèmes dans **Settings > Design systems** ; publier pour l’équipe si nécessaire et autorisé.
6. Sélectionner le bon système pour chaque marque. Ne pas remplacer le défaut d’une organisation sans nécessité.

Le DESIGN.md est la référence du projet ; vérifier ce que Claude en reprend, sans présumer d’une importation parfaite.
Une lacune reste dans Known Gaps. Ne pas inventer de tokens ni de police proche.

## 4. Produire le rapport dans Artifacts / Slides

1. Préparer `CONTENU-<rapport>.md` avec uniquement la Partie B remplie du modèle métier.
2. Dans Claude, demander un artifact **Slides**, avec le système de la marque sélectionné et le contenu joint.
3. Utiliser `prompts/03-mise-en-page-deck.md` ; corriger par conversation ou directement sur le canevas.
4. Exporter depuis l’artifact en PowerPoint ou PDF, selon le besoin.
5. Contrôler le fichier exporté avec `prompts/04-controle-qualite.md` : polices, placement, tableaux, chiffres et lisibilité.

L’aperçu HTML et les tests automatiques ne prouvent pas le rendu dans PowerPoint.
Le chemin A n’exige aucune action dans PowerPoint de bureau. L’incorporation manuelle des polices ne concerne que le `.potx` du chemin C (docs/07).

## 5. Limites constatées et recours ciblé

| Situation observée | Suite à proposer |
|---|---|
| Artifacts permet conception, retouche ou export demandé | Continuer dans Artifacts ; aucun détour autonome. |
| Une fonction nécessaire manque ou échoue dans Artifacts | Décrire la fonction, le message observé et l’étape bloquée ; vérifier si Claude Design autonome la prend effectivement en charge avant de le proposer. |
| Design system, Slides ou Design indisponible pour le compte | Vérifier les capacités, droits et forfait ; proposer B (kit IA) ou C (PowerPoint) si nécessaire. Aucun contournement de droits présumé. |
| Ancien projet encore hébergé dans la version autonome | L’ouvrir là pour le reprendre ou l’exporter ; sauvegarder les éléments utiles et suivre les instructions de migration officielles. |
| Défaut de police ou de mise en page dans le PPTX exporté | Corriger dans Slides si possible, puis contrôler dans PowerPoint ; l’application autonome n’est pas une solution garantie. |

Avant tout recours autonome, préciser : « Artifacts bloque [étape] pour [raison constatée].
Cette fonction est disponible dans Claude Design autonome ; y poursuivre uniquement [travail], puis contrôler l’export. »
Si la disponibilité n’est pas vérifiée, le dire et proposer le repli B/C adapté.
Ne pas présenter l’application autonome comme une dépendance durable : **fermeture le 14 décembre 2026**.

## 6. Travaux créés dans l’ancienne application

Les design systems existants peuvent être migrés depuis la bannière ou le menu Claude Design de la page Artifacts
(**Migrate team design systems**). Vérifier le périmètre : une migration peut concerner tous les systèmes de l’organisation,
et les systèmes publiés non privés peuvent être partagés avec elle. Vérifier le résultat et le système actif après migration.

Les anciens projets restent dans la version autonome pour le moment ; les voir dans Artifacts ne prouve pas qu’ils ont été migrés.
Sauvegarder les projets, conversations et commentaires utiles avant la fermeture. Les règles de migration peuvent évoluer : consulter la source officielle.

## 7. Validation et sources

Consigner dans SOURCES.md le compte, le chemin Artifacts testé, l’export contrôlé et toute limite rencontrée (docs/05).
Avant publication : sources complètes, licences, lint, copie PowerPoint incorporée et tests propres requis par le dépôt.

- [Artifacts : templates Slides / Design, édition et exports](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them)
- [Claude Design dans Claude et Artifacts](https://support.claude.com/en/articles/14604416-get-started-with-claude-design)
- [Créer et gérer un design system ; forfaits et droits](https://support.claude.com/en/articles/14604397-set-up-your-design-system-in-claude-design)
- [Migration et fermeture de la version autonome](https://support.claude.com/en/articles/17440474-migrate-from-standalone-claude-design-to-claude)
