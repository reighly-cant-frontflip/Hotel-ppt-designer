# -*- coding: utf-8 -*-
"""
Pré-extraction des tokens d'un fichier CSS de thème → brouillon YAML pour DESIGN.md
===================================================================================
Usage :  python extract_css_tokens.py theme.css [autre.css ...] [--url URL] [--date AAAA-MM-JJ] > brouillon_tokens.yaml

  --url   page d'où le CSS a été copié (reportée en tête du brouillon, puis dans SOURCES.md)
  --date  date de la copie ; par défaut, la date du jour

Ce que fait le script :
  - liste les variables CSS (--xxx: valeur) déclarées dans :root ;
  - liste toutes les couleurs hexadécimales rencontrées, avec leur nombre d'occurrences ;
  - liste les familles de police (font-family) et les tailles (font-size) utilisées ;
  - relève le background-color de body et les règles h1..h6.

Ce qu'il ne fait PAS : nommer, classer ou interpréter. Le brouillon sert de matière
première à la phase 2 ; chaque valeur retenue dans DESIGN.md doit rester sourcée.

Aucune dépendance (bibliothèque standard uniquement).
"""
import datetime
import re
import sys
from collections import Counter

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

RE_COMMENT = re.compile(r"/\*.*?\*/", re.S)
RE_ROOT = re.compile(r":root\s*\{([^}]*)\}", re.S)
RE_VAR = re.compile(r"(--[\w-]+)\s*:\s*([^;]+);")
RE_HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RE_FONT_FAMILY = re.compile(r"font-family\s*:\s*([^;}]+)")
RE_FONT_SIZE = re.compile(r"font-size\s*:\s*([^;}]+)")
RE_RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")


def normaliser_hex(h):
    h = h.upper()
    if len(h) == 4:  # #abc -> #AABBCC
        h = "#" + "".join(c * 2 for c in h[1:])
    return h


def main(chemins, url="non renseignée", date=None):
    date = date or datetime.date.today().isoformat()
    css = ""
    for chemin in chemins:
        with open(chemin, encoding="utf-8", errors="replace") as f:
            css += "\n" + f.read()
    css = RE_COMMENT.sub("", css)

    variables = {}
    for bloc in RE_ROOT.findall(css):
        for nom, valeur in RE_VAR.findall(bloc + ";"):
            variables[nom] = " ".join(valeur.split())

    couleurs = Counter(normaliser_hex(h) for h in RE_HEX.findall(css))
    familles = Counter(" ".join(v.split()) for v in RE_FONT_FAMILY.findall(css))
    tailles = Counter(" ".join(v.split()) for v in RE_FONT_SIZE.findall(css))

    regles_cles = []
    for selecteur, corps in RE_RULE.findall(css):
        sel = " ".join(selecteur.split())
        if re.fullmatch(r"(html|body|h[1-6])(\s*,\s*(html|body|h[1-6]))*", sel):
            regles_cles.append((sel, " ".join(corps.split())))

    print("# BROUILLON — pré-extraction automatique, à vérifier avant usage")
    print("# Fichiers : " + ", ".join(chemins))
    print("# Page d'origine : " + url)
    print("# Date de copie : " + date)
    print()
    print("root_variables:")
    if variables:
        for nom, valeur in variables.items():
            print('  {}: "{}"'.format(nom, valeur.replace('"', "'")))
    else:
        print("  {}  # aucune variable :root trouvée")
    print()
    print("hex_colors:  # couleur: occurrences")
    for couleur, n in couleurs.most_common():
        print('  "{}": {}'.format(couleur, n))
    print()
    print("font_families:  # famille: occurrences")
    for fam, n in familles.most_common():
        print('  "{}": {}'.format(fam.replace('"', "'"), n))
    print()
    print("font_sizes:  # taille: occurrences")
    for t, n in tailles.most_common(25):
        print('  "{}": {}'.format(t, n))
    print()
    print("key_rules:  # html, body, h1..h6")
    for sel, corps in regles_cles:
        print('  - selector: "{}"'.format(sel))
        print('    body: "{}"'.format(corps.replace('"', "'")))


if __name__ == "__main__":
    args, opts = [], {}
    it = iter(sys.argv[1:])
    for a in it:
        if a in ("--url", "--date"):
            opts[a[2:]] = next(it, "")
        else:
            args.append(a)
    if not args:
        print("Usage : python extract_css_tokens.py theme.css [autre.css ...] [--url URL] [--date AAAA-MM-JJ]")
        sys.exit(1)
    main(args, url=opts.get("url") or "non renseignée", date=opts.get("date"))
