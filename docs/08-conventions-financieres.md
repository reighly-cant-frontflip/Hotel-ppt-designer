# Conventions financières

Données de démonstration entièrement fictives : `demo/hotel-demo.csv`. Même jeu de données pour toutes les marques.
Les définitions suivantes sont les conventions du projet. La version USALI et le mapping comptable doivent être confirmés pour chaque hôtel ; ce fichier ne remplace pas la norme.

| KPI | Calcul | Hôtel Démo |
|---|---|---|
| Occupation | chambres vendues / chambres disponibles | 70,0 % |
| ADR | revenu chambres / chambres vendues | 150,00 € |
| RevPAR | revenu chambres / chambres disponibles | 105,00 € |
| GOP | résultat opérationnel brut selon le mapping approuvé de l'hôtel | 135 000 € |
| Marge GOP | GOP / revenu total | 30,0 % |
| Coût F&B | coûts F&B / revenu F&B, périmètre constant | 30,0 % |

Les inputs GOP et coûts F&B doivent être définis par la politique comptable : inclusions/exclusions, taxes, charges centrales et traitement des chambres gratuites ou hors service.
Un dénominateur nul produit « N/A », jamais zéro par défaut. Vérifier les mêmes périodes, périmètres et devises avant comparaison.

Écart absolu = réel − référence ; écart relatif = (réel − référence) / référence lorsque la référence est positive.
Pour un taux, exprimer l'écart en **points de pourcentage** (70 % − 68 % = +2,0 pp), pas en pourcentage relatif.
Indiquer explicitement favorable/défavorable : un coût plus élevé n'est pas favorable du seul fait de son signe positif.
Utiliser + / −, des flèches et des libellés ; aucune dépendance au rouge/vert.

Présentation française : espace pour les milliers, virgule décimale, symbole € après le montant, espace avant %, taux à une décimale ; ADR/RevPAR à deux décimales.
Les CSV conservent des nombres sans symbole, avec un point décimal si nécessaire. Ne pas arrondir les inputs avant calcul.
Chaque tableau ou graphique indique période, unité, source et référence de comparaison.


## Autres indicateurs présents dans les modèles historiques

- Flow-through = (GOP réel − GOP budget) / (CA réel − CA budget). Si ΔCA = 0 : N/A. Un ratio avec ΔCA négatif doit être expliqué, pas présenté seul comme preuve de performance.
- Masse salariale / CA : conserver le même périmètre de charges de personnel entre réel, budget et N-1.
- MPI = occupation hôtel / occupation compset × 100 ; ARI = ADR hôtel / ADR compset × 100 ; RGI = RevPAR hôtel / RevPAR compset × 100. Source et composition du compset doivent être indiquées.
- Résultat propriétaire : passage GOP → frais contractuels → réserve FF&E selon le contrat ; ne pas assimiler automatiquement GOP, EBITDA et flux de trésorerie.
- Occupation exprimée en fraction dans RevPAR = occupation × ADR (70 % = 0,70).
- Toute incohérence entre chiffre fourni et formule est signalée avant correction ; aucun recalcul silencieux.

Le jeu CSV contient réel, budget et N-1, CA départemental, GOP et coûts F&B. Les autres données non fournies restent « À compléter ».
La fonction scripts/demo_data.py valide le total du CA et calcule les KPI sans arrondi intermédiaire ; elle alimente le preview commun.
