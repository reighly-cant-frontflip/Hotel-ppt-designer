# -*- coding: utf-8 -*-
"""
Aperçu visuel d'un DESIGN.md → preview.html
============================================
Usage :  python scripts/generer_apercu.py brands/<groupe>/DESIGN.md
         python scripts/generer_apercu.py --tous          (tous les groupes ayant un DESIGN.md)

Produit brands/<groupe>/preview.html : palette (avec contraste sur le fond), échelle
typographique, composants, et deux slides 16:9 d'exemple (hôtel et chiffres FICTIFS) construites
uniquement avec les tokens du fichier. Sert à vérifier un DESIGN.md avant de le déployer dans
Claude Design ; ce n'est pas un rendu officiel.

Rôles de couleur attendus (noms sémantiques) : primary, accent, background, text-dark.
Dépendance : PyYAML (pip install pyyaml).
"""
import html
import os
import re
import sys
from pathlib import Path
from demo_data import load_demo, format_fr
from design_model import read_design
from fontTools.ttLib import TTFont

try:
    import yaml
except ImportError:
    sys.exit("PyYAML manquant : pip install pyyaml")

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GENERIQUES = {"serif", "sans-serif", "monospace", "cursive", "fantasy", "system-ui",
              "-apple-system", "ui-sans-serif", "ui-serif"}
REF = re.compile(r"^\{(colors|typography)\.([\w-]+)\}$")


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        texte = f.read()
    m = re.match(r"---\n(.*?)\n---", texte, re.S)
    if not m:
        sys.exit("Pas de front matter YAML dans " + chemin)
    brut = m.group(1)
    tokens = yaml.safe_load(brut) or {}
    # commentaires de rôle des couleurs (ce qui suit « # » sur la ligne du token)
    roles, dans_couleurs = {}, False
    for ligne in brut.splitlines():
        if re.match(r"^colors:\s*$", ligne):
            dans_couleurs = True
            continue
        if dans_couleurs and re.match(r"^\S", ligne):
            dans_couleurs = False
        mc = re.match(r'^\s+([\w-]+):\s*"?(#[0-9A-Fa-f]{3,8})"?\s*(?:#\s*(.*))?$', ligne) if dans_couleurs else None
        if mc:
            roles[mc.group(1)] = (mc.group(3) or "").strip()
    return tokens, roles


def lum(hexa):
    h = hexa.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def css_typo(t):
    if not isinstance(t, dict):
        return ""
    parts = []
    if "fontFamily" in t:
        parts.append("font-family:{}".format(t["fontFamily"]))
    for cle, prop in (("fontWeight", "font-weight"), ("fontSize", "font-size"),
                      ("lineHeight", "line-height"), ("letterSpacing", "letter-spacing")):
        if cle in t:
            parts.append("{}:{}".format(prop, t[cle]))
    if t.get("_italic"):
        parts.append("font-style:italic")
    if "fontFeature" in t:
        parts.append("font-feature-settings:\"{}\"".format(t["fontFeature"]))
    return ";".join(parts)


def resoudre(val, tokens):
    m = REF.match(str(val)) if val is not None else None
    if not m:
        return val
    return (tokens.get(m.group(1)) or {}).get(m.group(2))


def familles(tokens):
    vues = []
    for t in (tokens.get("typography") or {}).values():
        for fam in str((t or {}).get("fontFamily", "")).split(","):
            fam = fam.strip().strip("'\"")
            if fam and fam.lower() not in GENERIQUES and fam not in vues:
                vues.append(fam)
    return vues


def generer(chemin_design):
    tokens, roles = lire(chemin_design)
    dossier = os.path.dirname(os.path.abspath(chemin_design))
    couleurs = tokens.get("colors") or {}
    typos = tokens.get("typography") or {}
    _, model = read_design(Path(dossier))
    for key in model["exportMapping"].get("italicTokens", []):
        if key in typos:
            typos[key]["_italic"] = True
    comps = tokens.get("components") or {}
    manquants = [r for r in ("primary", "accent", "background", "text-dark") if r not in couleurs]
    fond = couleurs.get("background", "#FFFFFF")
    prim = couleurs.get("primary", "#000000")
    acc = couleurs.get("accent", prim)
    texte = couleurs.get("text-dark", "#000000")

    def typo_de(comp, repli):
        t = resoudre((comps.get(comp) or {}).get("typography"), tokens)
        return css_typo(t) if t else css_typo(typos.get(repli) or next(iter(typos.values()), {}))

    titre_css = typo_de("slide-title", "h1")
    chiffre_css = typo_de("kpi-number", "number-big")
    table_css = typo_de("table-highlight", "table-number")
    corps_css = css_typo(typos.get("body") or typos.get("large") or typos.get("medium") or {})

    date = "—"
    src = os.path.join(dossier, "SOURCES.md")
    if os.path.exists(src):
        m = re.search(r'date_extraction:\s*"([^"]*)"', open(src, encoding="utf-8").read())
        date = (m.group(1) if m else "") or "—"

    e = html.escape
    faces = []
    for font_path in sorted((Path(dossier) / "fonts").rglob("*.ttf")):
        with TTFont(font_path) as font:
            families_here = {n.toUnicode() for n in font["name"].names if n.nameID in (1, 16)}
            weight = font["OS/2"].usWeightClass
            style = "italic" if font["OS/2"].fsSelection & 1 else "normal"
            for family in sorted(families_here):
                faces.append('@font-face{font-family:"%s";src:url("%s") format("truetype");font-weight:%s;font-style:%s;font-display:swap}' %
                             (family, font_path.relative_to(dossier).as_posix(), weight, style))
    liens = "<style>" + "\n".join(faces) + "</style>"

    nuancier = "".join(
        '<div class="sw"><div class="chip" style="background:{v}"></div><b>{n}</b><code>{v}</code>'
        '<small>{r}</small><small>contraste sur le fond : {c:.2f}:1{w}</small></div>'.format(
            n=e(n), v=e(str(v)), r=e(roles.get(n, "")),
            c=contraste(str(v), fond) if str(v).startswith("#") else 0,
            w=(" — fond" if n == "background" else
               " ⚠️ &lt; 4,5 : réservé au texte ≥ 24 pt ou aux aplats"
               if str(v).startswith("#") and contraste(str(v), fond) < 4.5 else ""))
        for n, v in couleurs.items())

    echelle = "".join(
        '<div class="ty"><div class="meta"><b>{n}</b><br><small>{m}</small></div>'
        '<div style="{css};color:{t}">RevPAR 127,01 € · Rapport mensuel</div></div>'.format(
            n=e(n), m=e(", ".join("{}: {}".format(k, v) for k, v in (t or {}).items() if not k.startswith("_"))),
            css=e(css_typo(t)).replace("&quot;", "'"), t=texte)
        for n, t in typos.items())

    composants = ""
    for n, c in comps.items():
        c = c or {}
        bg = resoudre(c.get("backgroundColor"), tokens) or "transparent"
        fg = resoudre(c.get("textColor"), tokens) or texte
        ty = css_typo(resoudre(c.get("typography"), tokens) or {})
        st = "background:{};color:{};{};".format(bg, fg, ty)
        for cle, prop in (("padding", "padding"), ("height", "height"), ("width", "width")):
            if cle in c:
                st += "{}:{};".format(prop, c[cle])
        if "rounded" in c:
            st += "border-radius:{};".format(resoudre(c["rounded"], tokens) or c["rounded"])
        composants += ('<div class="co"><small>{}</small><div class="box" style="{}">Exemple</div></div>'
                       .format(e(n), e(st).replace("&quot;", "'")))

    demo = load_demo()
    actual, budget, prior = demo["actual"], demo["budget"], demo["n-1"]
    lignes = []
    for label, key, suffix, decimals in [("Taux d’occupation", "occupancy_pct", " %", 1),
                                         ("Prix moyen", "adr_eur", " €", 2),
                                         ("RevPAR", "revpar_eur", " €", 2),
                                         ("Marge GOP", "gop_margin_pct", " %", 1),
                                         ("Coût F&B", "fb_cost_pct", " %", 1)]:
        a, b, c = actual[key], budget[key], prior[key]
        if key.endswith("pct"):
            difference, unit = (a - b if a is not None and b is not None else None), " pp"
        else:
            difference, unit = ((a - b) / b * 100 if a is not None and b else None), " %"
        change = ("+" if difference is not None and difference >= 0 else "") + format_fr(difference, 1) + unit
        lignes.append((label, format_fr(a, decimals) + suffix, format_fr(b, decimals) + suffix,
                       change, format_fr(c, decimals) + suffix, key == "revpar_eur"))
    tableau = "".join(
        '<tr{h}><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{f}</td></tr>'.format(
            h=' class="hl"' if hl else "", a=a, b=b, c=c, d=d, f=f) for a, b, c, d, f, hl in lignes)

    page = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aperçu — {nom}</title>
{liens}
<style>
body{{margin:0;background:#fafafa;color:#222;font-family:system-ui,sans-serif}}
main{{max-width:1100px;margin:auto;padding:24px}}
h1{{font-size:1.4rem;margin:0 0 .3rem}} h2{{margin-top:2.2rem;border-bottom:1px solid #ddd;padding-bottom:.3rem;font-size:1.1rem}}
.warn{{background:#fff4d6;border:1px solid #e8c77a;padding:10px 14px;font-size:.85rem}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:14px}}
.sw{{display:flex;flex-direction:column;gap:3px;font-size:.8rem}} .sw small{{color:#666}}
.chip{{height:64px;border:1px solid #ddd}}
.ty{{display:grid;grid-template-columns:230px 1fr;gap:14px;align-items:center;padding:8px 0;border-bottom:1px solid #eee;overflow:hidden}}
.ty .meta{{font-size:.75rem}} .ty>div:last-child{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-height:7rem}}
.co{{display:flex;flex-direction:column;gap:4px;min-width:0}} .box{{overflow:hidden;max-width:100%;box-sizing:border-box;display:flex;align-items:center;justify-content:center;min-height:40px;border:1px dashed #ccc}}
.slide{{aspect-ratio:16/9;background:{fond};color:{texte};position:relative;padding:4.5% 6%;box-sizing:border-box;margin:14px 0;box-shadow:0 1px 6px rgba(0,0,0,.15);overflow:hidden}}
.slide .logo{{position:absolute;top:4%;left:6%;width:11%;height:9%;border:1px dashed {texte}55;font-size:.6rem;display:flex;align-items:center;justify-content:center;opacity:.6}}
.slide .t{{{titre};color:{prim};font-size:clamp(18px,3.2vw,40px);margin-top:9%}}
.slide .n{{{chiffre};color:{prim};font-size:clamp(40px,8vw,110px)}}
.slide .c{{{corps};font-size:clamp(11px,1.4vw,18px)}}
.slide .src{{position:absolute;bottom:4%;left:6%;font-size:.65rem;opacity:.7}}
.slide table{{width:100%;border-collapse:collapse;margin-top:3%;{table};font-size:clamp(10px,1.45vw,19px)}}
.slide th{{text-align:right;font-weight:600;border-bottom:2px solid {prim};padding:.5em .4em}} .slide th:first-child,.slide td:first-child{{text-align:left}}
.slide td{{text-align:right;padding:.55em .4em;border-bottom:1px solid {texte}22}}
.slide tr.hl td{{color:{prim};font-weight:700}} .slide tr.hl td:first-child{{box-shadow:inset 5px 0 0 {acc};padding-left:.9em}}
</style></head><body><main>
<h1>Aperçu — {nom}</h1>
<p style="margin:0 0 12px;color:#555">Extraction : {date} · généré depuis <code>DESIGN.md</code> par <code>scripts/generer_apercu.py</code></p>
<p class="warn"><b>Style non officiel.</b> Reconstitution à partir de sources publiques, sans lien avec le groupe.
Aucun logo. Polices statiques locales sous fonts/ avec OFL.txt ; sinon le navigateur affiche une police de repli.
Hôtel et chiffres des slides : <b>fictifs</b>.{manq}</p>

<h2>Slides d'exemple (16:9)</h2>
<div class="slide"><div class="logo">logo (vide)</div>
<div class="t">L'essentiel du mois</div>
<div class="n">{gop} €</div>
<div class="c">GOP de septembre 2026 — Hôtel Démo (fictif), 100 chambres</div>
<div class="src">Document d'exemple — hôtel et chiffres fictifs</div></div>

<div class="slide">
<div class="t" style="margin-top:0">Hébergement</div>
<table><tr><th>Indicateur</th><th>Réel</th><th>Budget</th><th>Écart</th><th>N-1</th></tr>{tableau}</table>
<div class="src">RevPAR = TO × PM · Hôtel Démo (fictif), septembre 2026 · demo/hotel-demo.csv</div></div>

<h2>Palette</h2><div class="grid">{nuancier}</div>
<h2>Typographie</h2>{echelle}
<h2>Composants</h2><div class="grid">{composants}</div>
</main></body></html>
""".format(nom=e(str(tokens.get("name", "?"))), liens=liens, fond=fond, texte=texte, prim=prim,
           acc=acc, titre=titre_css, chiffre=chiffre_css, corps=corps_css, table=table_css,
           date=e(date), gop=format_fr(actual["gop_eur"], 0), tableau=tableau, nuancier=nuancier, echelle=echelle, composants=composants,
           manq=("<br>⚠️ Rôles de couleur absents : " + ", ".join(manquants)) if manquants else "")
    sortie = os.path.join(dossier, "preview.html")
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(page)
    print("→ " + os.path.relpath(sortie, RACINE))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--tous":
        base = os.path.join(RACINE, "brands")
        for d in sorted(os.listdir(base)):
            if d.startswith(("_", ".")):
                continue
            p = os.path.join(base, d, "DESIGN.md")
            if os.path.exists(p):
                generer(p)
    else:
        generer(sys.argv[1])
