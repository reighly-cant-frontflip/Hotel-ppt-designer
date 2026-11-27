# Contribuer une marque

Copier brands/_template/ puis renseigner DESIGN.md, PARAMETRES.md et SOURCES.md.
Joindre des URL publiques datées, captures des sources, Known Gaps, résultat du lint officiel DESIGN.md et capture du preview.
Conserver le front matter YAML officiel. Les rôles export-slides référencent les tokens ; ne pas dupliquer les valeurs.
Ne pas inclure de logo ni de police propriétaire. Pour toute TTF statique, joindre son véritable OFL.txt ; aucune police variable.
Générer les exports, finaliser l'incorporation dans PowerPoint et exécuter verifier_depot.py --release --powerpoint-copy.
Tester chaque chemin dans un environnement propre avant de marquer la marque comme validée.
Toute modification de paramètres passe par DESIGN.md. PARAMETRES.md fournit uniquement des explications ; exports/ ne se modifie jamais à la main.
Obtenir l'accord nécessaire avant diffusion d'une marque interne ou d'employeur.

Une marque brouillon sans DESIGN.md (ex. Accor) peut rester dans le dépôt ; elle ne passe pas la validation de publication. Les contrôles techniques ne justifient jamais seuls le statut teste.
