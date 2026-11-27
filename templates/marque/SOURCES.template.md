---
groupe: "[Nom du groupe]"
dossier: "[slug, ex. accor]"
version: "0.1"
statut: "brouillon"          # brouillon (🔓) | teste (✅) — « teste » uniquement après docs/05
date_extraction: "AAAA-MM-JJ" # date à laquelle le CSS / la charte ont été copiés
url_reference: "https://…"
---

# Sources — [Nom du groupe]

> Traçabilité de chaque valeur de `DESIGN.md`. Les sites changent : toute valeur est datée.
> Les **Known Gaps** restent dans `DESIGN.md` (Claude Design les lit) ; ce fichier ne garde que
> la provenance, les conflits tranchés et l'historique des tests.

## Sources collectées

| Rang | Type | Détail (URL, fichier CSS, page de la charte) | Date de copie | Copié par |
|---|---|---|---|---|
| 1 | Charte PDF | | | |
| 2 | CSS `:root` du thème | | | |
| 2 | Règles `body`, `h1`–`h6` | | | |
| 5 | Captures (ressenti uniquement) | | | |

Les fichiers bruts (CSS copié, PDF) **ne sont pas versionnés** : ils restent en local dans
`upload-<groupe>/` (ignoré par git).

## Polices

| Rôle | Police officielle (nom seul) | Licence | Famille Google Fonts retenue | Correspondance | Source |
|---|---|---|---|---|---|
| Titres | | propriétaire / libre | | identique / similaire | Google Fonts |
| Corps | | | | | |
| Chiffres | | | | | |

TTF statiques SIL OFL 1.1 sous fonts/ uniquement, avec leur véritable OFL.txt. Aucun fichier propriétaire ni variable. Consigner les URL, versions et SHA-256 des polices distribuées.

## Conflits tranchés

| Élément | Valeur A (source) | Valeur B (source) | Retenue | Par qui, quand |
|---|---|---|---|---|
| | | | | |

## Historique des tests (docs/05)

| Date | Environnement | Phrase de test | Résultat | Remarques |
|---|---|---|---|---|
| | | | | |
