# Modèles de rapports — communs à tous les groupes

Ces modèles donnent **le fond et la structure** ; le groupe (`brands/<groupe>/DESIGN.md`) donne
**la forme**. « Un rapport mensuel propriétaire au style Marriott » =
`rapport-mensuel-proprietaire.md` + `brands/marriott/DESIGN.md`.

| Fichier | Rapport | Public | Slides |
|---|---|---|---|
| `rapport-mensuel-proprietaire.md` | Rapport mensuel propriétaire | propriétaire, asset manager | 8 |
| `revue-budgetaire.md` | Revue budgétaire | propriétaire, direction régionale | 9 |
| `point-gm.md` | Point GM | GM, comité de direction | 6 |
| `suivi-projet.md` | Suivi de projet | comité de pilotage | 6 |
| `presentation-libre.md` | Présentation libre (page produit) | tout public | 6 |

## Anatomie d'un modèle

- **Partie A — Préparation** : les données à demander, dans l'ordre, et les règles de calcul.
  Elle ne part jamais dans Claude Design.
- **Partie B — Version de mise en page** : le seul contenu à produire (`CONTENU-<rapport>.md`) et
  à téléverser. Elle ne contient que ce qui s'affiche, plus les consignes « À mettre en avant ».

## Ajouter un modèle

1. Copier `point-gm.md` (le plus court) et garder la même anatomie.
2. Utiliser uniquement les gabarits de la section `## Slides` des DESIGN.md : titre, message +
   chiffre, tableau KPI (6 × 5 max), graphique simple, avant / après, conclusion.
3. Un seul chiffre mis en avant par slide.
4. Ajouter la ligne au tableau ci-dessus et à `SKILL.md`.
