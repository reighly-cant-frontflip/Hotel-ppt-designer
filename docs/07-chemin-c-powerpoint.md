# Chemin C · PowerPoint sans IA

## Pour l'utilisateur

Télécharger le `.potx` de la marque et l'ouvrir dans PowerPoint de bureau pour créer une présentation.
Les sept dispositions se trouvent sous **Accueil → Nouvelle diapositive / Disposition**.
Remplir les zones modifiables ; insérer un tableau KPI, un graphique simple ou une image dans le placeholder dédié.
Le visuel remplit la diapositive bord à bord ; le titre est superposé. Recadrer l’image et vérifier le contraste du titre dans PowerPoint.
Le modèle contient sept slides de démarrage, une par disposition. Dupliquer ou supprimer selon le rapport Part A / Part B.
Enregistrer le rapport en `.pptx`, en gardant le modèle `.potx` pour les prochains rapports.

Si PowerPoint signale une substitution de police, installer les TTF statiques fournies, si la politique IT l'autorise.
Sinon demander leur installation au support IT, ou utiliser une police de repli autorisée et vérifier à nouveau l'ensemble de la présentation.
Le rendu PowerPoint web et les restrictions d'entreprise doivent être testés dans l'environnement réel.

## Pour le mainteneur : incorporation des polices (facultative)

Depuis le 2026-11-25, cette étape n’est plus exigée pour publier (docs/05). Sans elle, le `.potx` nomme les polices
sans les contenir : un utilisateur des chemins B ou C qui ne les a pas installées voit une police de repli de PowerPoint.

1. Ajouter les TTF statiques sous `brands/<marque>/fonts/<famille>/`, avec le véritable OFL.txt de chaque famille.
2. Générer les exports avec `python scripts/generer_exports.py --brand <marque>`.
3. Installer ces polices, puis ouvrir le `.potx` provisoire dans PowerPoint de bureau.
4. Dans les options d'enregistrement, choisir **Incorporer les polices dans le fichier**, puis **Incorporer tous les caractères**. Ne pas se limiter aux caractères utilisés.
5. Enregistrer comme modèle `.potx` dans `brands/<marque>/powerpoint/<marque>-embedded.potx`. Conserver les sept dispositions, la palette et les zones ; ne pas modifier le contenu.
6. Relancer le script avec la copie PowerPoint, puis vérifier la publication :

```sh
python scripts/generer_exports.py --brand <marque> --powerpoint-copy
python scripts/verifier_depot.py --brand <marque> --powerpoint-copy --release
```

La copie PowerPoint est un **intrant de finalisation**, à conserver dans le dépôt pour permettre la régénération.
Seul le script copie cette version contrôlée dans exports/. Aucune retouche manuelle dans exports/.
Après modification de DESIGN.md, régénérer le modèle de base sans `--powerpoint-copy`, puis refaire l'incorporation.
Le vérificateur compare les dispositions, les zones, les textes, les couleurs et les familles, puis contrôle les relations OOXML et les TTF réellement incorporées.
Il exige la couverture complète des caractères des TTF effectivement utilisées par les rôles du modèle C ; les autres variantes du pack A ne sont pas exigées dans le .potx. Les charges utiles obfusquées ou illisibles sont refusées explicitement ; elles nécessitent un support supplémentaire, pas une validation automatique.
Cette validation structurelle doit être complétée par un contrôle visuel dans PowerPoint. Aucun essai réel de ce .potx v3 dans PowerPoint n’a encore été effectué. Les comparaisons de style sont conservatrices : si PowerPoint réécrit la structure, examiner le rejet avant toute modification du vérificateur.

Les rôles sont conservés : titre condensé gras, sous-titre serif italique, corps Fira Sans et chiffre clé Cormorant Infant italique. La conversion CSS → points et les minima sont déclarés dans DESIGN.md/Slides. Tableau : six lignes × cinq colonnes au maximum ; graphique : trois séries au maximum, sans 3D. Après insertion, aligner les chiffres à droite et vérifier la typographie du tableau.

PowerPoint utilise les noms de famille Windows des TTF : un poids ExtraBold peut apparaître comme une famille dédiée. Les styles gras/italique sont adaptés aux métadonnées TTF pour éviter une graisse ou un italique synthétique supplémentaire. Les tokens du DESIGN.md restent inchangés.
