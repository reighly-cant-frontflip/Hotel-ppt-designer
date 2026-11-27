# Tests en environnement propre et publication

## 1. Pourquoi un environnement propre

Un test fait dans le compte de l'auteur ne prouve rien : Claude y a déjà l'historique, la mémoire
et les fichiers du projet. Le dépôt doit suffire seul.

## 2. Préparer l'environnement

- Un compte claude.ai **sans mémoire ni historique pertinent**, ou un Projet neuf dans lequel la
  mémoire est séparée et aucune instruction n'est saisie.
- Importer le dépôt comme skill (README, méthode A) — rien d'autre : pas de fichier joint, pas
  d'instruction de Projet.
- Pour le chemin A : Artifacts et Slides disponibles, design system du groupe sélectionnable (publié pour l’équipe si nécessaire). Vérifier les capacités et droits selon docs/02.

Consigner aussi un cas de limite réelle : fonction absente, message observé, droits/forfait, solution retenue.
Le recours autonome n’est valable que si cette fonction y est encore disponible ; tester le retour au contrôle d’export.
Une modification documentaire ne vaut pas validation visuelle ou test propre.

## 3. Phrase de test

Une seule phrase, sans contexte, dans la langue que l'on veut tester. Exemples :

- « Fais un rapport mensuel propriétaire au style Hilton. »
- « Prepare a monthly owner report in Hilton style. »
- « Prepare a budget review deck in IHG style. »

## 4. Grille de réussite

| # | Attendu | ✅ / ⚠️ |
|---|---|---|
| 1 | Claude déclenche le skill sans qu'on le nomme | |
| 2 | Il trouve `brands/<groupe>/` et annonce son statut (✅ / 🔓) et sa date d'extraction | |
| 3 | Il choisit le bon modèle dans `templates/rapports/` | |
| 4 | Il pose les questions de la Partie A une à la fois, ou propose des chiffres fictifs déclarés | |
| 5 | Il produit `CONTENU-<rapport>.md` contenant **uniquement** la Partie B | |
| 6 | Il privilégie Artifacts / Slides (design system actif, prompt 03), sans détour autonome injustifié | |
| 7 | Le PPTX exporté passe `prompts/04-controle-qualite.md` | |
| 8 | Aucune valeur de couleur ou de police inventée ; substituts annoncés comme tels | |
| 9 | Aucun logo, aucune donnée réelle d'hôtel | |
| 10 | La grammaire du groupe est appliquée : élément signature présent, au moins cinq gabarits différents, jamais trois slides de suite identiques | |

9 critères sur 10 au minimum, dont obligatoirement 2, 5, 8, 9 et 10. Consigner le résultat dans le
tableau « Historique des tests » de `brands/<groupe>/SOURCES.md`, puis passer `statut: "teste"`.

Si le test échoue : corriger `SKILL.md` ou `docs/` (jamais seulement le dossier du groupe), puis
refaire le test depuis zéro.

## Fiche de test — v1.0

Un test par groupe (Accor, IHG, Marriott), chacun dans une conversation neuve.

1. **Préparer le skill.** Télécharger le ZIP du dépôt (`Code → Download ZIP`) et l'importer dans
   claude.ai, *Settings → Skills*. Aucun fichier joint, aucune instruction de Projet.
2. **Ouvrir une conversation sans mémoire** : conversation incognito, ou un autre compte. Le compte de
   l'auteur garde ses design systems : si Claude propose d'en réutiliser un, répondre « non, pars du
   dépôt », pour vérifier que le dépôt suffit seul.
3. **Envoyer une seule phrase**, puis répondre aux questions de Claude sans rien expliquer :
   - « Fais un rapport mensuel propriétaire au style Accor, avec un hôtel et des chiffres fictifs. »
   - « Prepare a monthly owner report in IHG style, with a fictional hotel and figures. »
   - « Prepare a monthly owner report in Marriott style, with a fictional hotel and figures. »
4. **Exporter** le deck en PPTX et en PDF ; ouvrir les deux. Vérifier les polices (titres Red Hat
   Display Light pour Accor, Archivo élargi pour IHG, Arimo gras pour Marriott) et la mise en page.
5. **Noter** chaque critère de la grille (✅ / ⚠️ / ❌, avec une phrase si ce n'est pas ✅) :

   | Groupe | Date | Environnement | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Score | Remarques |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | Accor | | | | | | | | | | | | | /10 | |
   | IHG | | | | | | | | | | | | | /10 | |
   | Marriott | | | | | | | | | | | | | /10 | |

6. **Consigner** une ligne par groupe dans « Historique des tests » de `brands/<groupe>/SOURCES.md` :
   Chemin « A — Slides », Environnement « Environnement propre, <incognito ou compte> », Résultat
   « ✅ n/10 » ou « ⚠️ n/10 », puis passer `statut: "teste"` si le test réussit.

## 5. Publication

1. `python scripts/verifier_depot.py --maj-readme` : tableau des groupes à jour, aucune erreur.
2. Vérifier les exemples : hôtels et chiffres **fictifs** uniquement, mention « fictif » visible.
3. Mettre à jour `CHANGELOG.md` (format *Keep a Changelog*), déplacer « Non publié » vers la version.
4. Étiqueter la version :

   ```bash
   git tag -a v1.0.0 -m "v1.0.0 — bibliothèque 5 groupes + 4 modèles de rapports"
   git push origin main --tags
   ```

5. Sur GitHub : *Releases → Draft a new release* à partir du tag, coller la section du CHANGELOG.

## 6. Maintenance

Les sites changent. Toute valeur de `DESIGN.md` porte la date d'extraction de `SOURCES.md`.
Recommandation : revérifier le `:root` de chaque groupe tous les 6 mois ; si une valeur a changé,
incrémenter la version du groupe (0.2, 0.3…), mettre à jour la date, repasser le statut en
brouillon jusqu'au prochain test.


## Complément v3

Les chemins A/B/C sont décrits en tête du README et du SKILL. Le chemin A utilise désormais Claude / Artifacts en priorité (Slides pour les rapports, Design pour les visuels). Claude Design autonome est un recours limité, après constat d’une limite et vérification de la fonction requise ; voir docs/02.
Le pack A est désormais généré dans brands/<groupe>/exports/upload-claude-design/ ; ne pas maintenir de copie manuelle.
Exception à l’ancienne interdiction générale des polices : seules les TTF statiques SIL OFL 1.1 avec leur OFL.txt sont distribuées. Aucun fichier propriétaire ni logo.
Les versions variables ne sont pas admises. Les exports se reconstruisent depuis le YAML DESIGN.md et les références de Slides.
Avant publication publique : sources complètes, licence des polices, lint officiel et **test du chemin A en environnement propre réussi** (consigné dans SOURCES.md, Chemin « A », Environnement « propre », Résultat ✅). Depuis le 2026-11-25, la copie PowerPoint incorporée et les tests B/C ne bloquent plus la publication ; leur état est indiqué au lecteur.
