# Leçons apprises — cas d'origine

| # | Constat | Règle qui en découle |
|---|---|---|
| 1 | La sauvegarde HTML de la page d'accueil ne contenait pas les feuilles de style du thème. | Récupérer le CSS réel (`:root`) via les outils développeur, pas la page enregistrée. |
| 2 | Le favicon donnait un bleu `#002A90`, le CSS réel `#003D9B`. | Deux sources réelles en conflit : les afficher côte à côte, faire trancher, noter en Known Gaps. |
| 3 | L'idée de départ « blanc / bleu / orange » était fausse : fond beige `#F7F4EE`, accent terracotta mat `#BB7147`. | Ne jamais partir d'une impression visuelle ; présenter explicitement les écarts à l'utilisateur. |
| 4 | Le registre réel (condensé gras + serif italique) était « hôtellerie de charme », pas « SaaS ». | Décrire le registre en prose dans `Overview` : c'est ce qui guide les choix non couverts par les tokens. |
| 5 | Un seul composant réel capturé (bouton contour). | Ne pas généraliser un composant ; lister ce qui manque. |
| 6 | Première version du contenu rejetée : trop longue, trop de slides. | Structure page produit (douleur → promesse → démo → preuve → action), 5-6 slides. |
| 7 | Contenus candidats et sources laissés en fin de fichier risquaient d'être mis en page. | Fichier de contenu = uniquement ce qui doit être à l'écran + consignes explicites. |
| 8 | Consignes de mise en page dans le contenu pouvaient contredire le design system. | Hiérarchie écrite en tête : DESIGN.md pour la forme, contenu pour le fond. |
| 9 | Référence client à mettre en avant, sans logo officiel. | Marque tierce en texte, jamais de logo dessiné. |
| 10 | Slide démo sans captures disponibles. | Cadres vides réservés, jamais d'interface simulée. |
| 11 | Polices non fournies → substitution silencieuse. | Téléverser les TTF/OTF avec DESIGN.md. |
| 12 | Premier lint officiel du DESIGN.md d'origine : 26 avertissements (pas de `primary`, `fontStyle` et sous-tokens de bouton hors format). | Noms de couleur sémantiques, italique et détails CSS en prose, états en composants séparés ; lint obligatoire. |
| 13 | Le lint signale le terracotta à 3,44:1 sur le beige. | Couleur < 4,5:1 : texte ≥ 24 pt ou filet uniquement, règle écrite dans Do's and Don'ts. |

---

# Pilote Accor

> À remplir pendant le pilote. Chaque ligne indique où la règle a été corrigée ; une ligne sans
> correction dans `SKILL.md` ou `docs/` n'est pas terminée.

| # | Étape | Constat | Règle qui en découle | Corrigé dans |
|---|---|---|---|---|
| A1 | | | | |
