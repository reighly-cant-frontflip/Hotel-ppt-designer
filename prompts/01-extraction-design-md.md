# Prompt 1 — Extraction du DESIGN.md

> À coller dans Claude (claude.ai, Cowork ou Claude Code) avec le skill importé,
> en joignant le CSS du thème et/ou la charte PDF.

```
Construis brands/[groupe]/DESIGN.md pour le groupe [GROUPE] en suivant la phase 2 du skill
hotel-ppt-designer.

Sources jointes : [theme.css / charte.pdf / captures]. Page d'origine : [URL]. Copiée le : [date].

Règles :
- Pars de templates/marque/DESIGN.template.md. Couleurs aux noms sémantiques (primary,
  accent, background, text-dark…), variable CSS d'origine en commentaire.
- Sections dans l'ordre du format officiel (Overview, Colors, Typography, Layout,
  Elevation & Depth, Shapes, Components, Do's and Don'ts) puis Slides et Known Gaps.
- Section absente des sources → omitted avec la raison, et ligne dans Known Gaps.
- Chaque valeur commentée avec sa source. Aucune valeur inventée.
- Police propriétaire : pile fontFamily « Officielle, Substitut Google Fonts, générique »,
  choix expliqué dans « Polices de substitution ». Je valide le substitut.
- Chiffres des tableaux et KPI : fontFeature "tnum".
- À la fin : lance npx @google/design.md lint et scripts/generer_apercu.py, et donne-moi
  les erreurs, les avertissements de contraste et ce qu'ils changent dans Do's and Don'ts.
- Remplis aussi SOURCES.md (sources datées, tableau des polices, conflits).
- Si deux sources donnent deux valeurs différentes pour le même rôle, ne tranche pas :
  mets-les dans Known Gaps et pose-moi UNE question.
- Commence par me dire en 3 lignes ce qui diffère de l'idée qu'on se fait de la marque
  au premier regard (fond, couleur d'accent, registre typographique).
```
