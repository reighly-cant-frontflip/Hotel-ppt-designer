#!/usr/bin/env python3
"""Generate A/B/C exports from DESIGN.md; never edit exports by hand."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from fontTools.ttLib import TTFont
from design_model import read_design, GENERIC_FONTS
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import PP_PLACEHOLDER
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
LAYOUTS = (
    ("titre", "Titre du rapport", "Période · Hôtel · Auteur"),
    ("message-chiffre", "Message + chiffre", "Chiffre clé · unité · comparaison · commentaire"),
    ("visuel-plein-cadre", "Visuel plein cadre", "Visuel · source · légende"),
    ("avant-apres", "Avant / après", "Avant · Après · période comparable"),
    ("conclusion", "Conclusion", "Décision · responsable · échéance"),
    ("tableau-kpi", "Tableau KPI", "KPI · Réel · Budget · Écart · N-1"),
    ("graphique-simple", "Graphique simple", "Série · période · unité · source"),
)
GENERATED = "GÉNÉRÉ AUTOMATIQUEMENT — modifier DESIGN.md puis relancer le script."
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def font_inputs(brand: Path, data: dict, draft: bool = False) -> dict[str, bytes]:
    folder = brand / "fonts"
    result = {}
    if (folder / "PROVENANCE.json").exists():
        result["fonts/PROVENANCE.json"] = (folder / "PROVENANCE.json").read_bytes()
    files = sorted(folder.rglob("*")) if folder.exists() else []
    fonts = [p for p in files if p.suffix.lower() in (".ttf", ".otf", ".woff", ".woff2", ".eot")]
    if not fonts and not draft:
        raise ValueError("Aucune police statique TTF/OFL fournie. --draft pour prévisualiser seulement.")
    families = set()
    for path in fonts:
        if path.is_symlink() or path.suffix.lower() != ".ttf":
            raise ValueError(f"Seules les polices statiques TTF sont admises : {path.name}.")
        license_path = path.parent / "OFL.txt"
        if not license_path.is_file() or license_path.is_symlink():
            raise ValueError(f"Licence OFL.txt manquante pour {path.name}.")
        license_text = license_path.read_text(encoding="utf-8")
        if "SIL OPEN FONT LICENSE" not in license_text.upper() or "1.1" not in license_text:
            raise ValueError(f"Licence OFL 1.1 invalide pour {path.name}.")
        with TTFont(path) as font:
            if "fvar" in font:
                raise ValueError(f"Police variable interdite : {path.name}.")
            if "OS/2" in font and font["OS/2"].fsType & (0x0002 | 0x0200):
                raise ValueError(f"Police non incorporable : {path.name}.")
            families.update(n.toUnicode() for n in font["name"].names if n.nameID in (1, 16))
        result[path.relative_to(brand).as_posix()] = path.read_bytes()
        result[license_path.relative_to(brand).as_posix()] = license_path.read_bytes()
    if "fonts/PROVENANCE.json" in result:
        provenance = json.loads(result["fonts/PROVENANCE.json"])
        for entry in provenance["files"]:
            key = "fonts/" + entry["file"]
            if key not in result or digest(result[key]) != entry["sha256"]:
                raise ValueError(f"Provenance de police désynchronisée : {entry['file']}")
    return result


def resolve_roles(data, fonts):
    catalog = []
    for name, raw in fonts.items():
        if not name.endswith(".ttf"):
            continue
        with TTFont(io.BytesIO(raw)) as font:
            names = font["name"]
            families = {n.toUnicode() for n in names.names if n.nameID in (1, 16)}
            family_record = next((n for n in names.names if n.nameID == 1 and n.platformID == 3),
                                 next(n for n in names.names if n.nameID == 1))
            legacy = family_record.toUnicode()
            subfamily = next((n.toUnicode() for n in names.names if n.nameID == 2 and n.platformID == family_record.platformID), "Regular")
            catalog.append((families, font["OS/2"].usWeightClass,
                            bool(font["OS/2"].fsSelection & 1), legacy, name, "bold" in subfamily.lower()))
    for role, style in data["roles"].items():
        matches = []
        for family in style["fontFamily"]:
            matches = [x for x in catalog if family in x[0] and x[1] == style["weight"] and x[2] == style["italic"]]
            if matches:
                break
        if matches:
            style["powerpointFamily"] = matches[0][3]
            style["fontFile"] = matches[0][4]
            style["powerpointBold"] = matches[0][5]
        elif catalog:
            raise ValueError(f"TTF/OFL manquante pour {role} : {style['fontFamily']} {style['weight']} italic={style['italic']}")
        else:
            style["powerpointFamily"] = style["fontFamily"][0]


def style_for_placeholder(layout_name, index, data):
    role = "title" if index == 0 else ("kpi" if layout_name == "message-chiffre" and index == 1
           else "accent" if layout_name == "titre" and index == 1
           else "table" if layout_name == "tableau-kpi" and index == 1 else "body")
    return data["roles"][role]


def placeholder(layout, index, kind, label, x, y, width, height, data):
    shape = OxmlElement("p:sp")
    nv = OxmlElement("p:nvSpPr")
    prop = OxmlElement("p:cNvPr")
    prop.set("id", str(index + 2))
    prop.set("name", label)
    nv.append(prop)
    sp = OxmlElement("p:cNvSpPr")
    locks = OxmlElement("a:spLocks")
    locks.set("noGrp", "1")
    sp.append(locks)
    nv.append(sp)
    nvp = OxmlElement("p:nvPr")
    ph = OxmlElement("p:ph")
    ph.set("type", kind)
    ph.set("idx", str(index))
    nvp.append(ph)
    nv.append(nvp)
    shape.append(nv)
    props = OxmlElement("p:spPr")
    transform = OxmlElement("a:xfrm")
    for tag, attributes in (("a:off", {"x": Inches(x), "y": Inches(y)}),
                            ("a:ext", {"cx": Inches(width), "cy": Inches(height)})):
        item = OxmlElement(tag)
        for key, value in attributes.items():
            item.set(key, str(value))
        transform.append(item)
    props.append(transform)
    shape.append(props)
    body = OxmlElement("p:txBody")
    body.append(OxmlElement("a:bodyPr"))
    body.append(OxmlElement("a:lstStyle"))
    paragraph = OxmlElement("a:p")
    pp = OxmlElement("a:pPr")
    default = OxmlElement("a:defRPr")
    style = style_for_placeholder(layout.name, index, data)
    default.set("sz", str(round(style["sizePt"] * 100)))
    default.set("b", "1" if style.get("powerpointBold", style["weight"] >= 700) else "0")
    default.set("i", "1" if style["italic"] else "0")
    fill = OxmlElement("a:solidFill")
    color = OxmlElement("a:srgbClr")
    color_key = "primary" if index == 0 or layout.name == "message-chiffre" and index == 1 else "accent" if layout.name == "titre" else "text"
    color.set("val", data["colors"][color_key].lstrip("#"))
    fill.append(color)
    default.append(fill)
    latin = OxmlElement("a:latin")
    latin.set("typeface", style["powerpointFamily"])
    default.append(latin)
    pp.append(default)
    paragraph.append(pp)
    run = OxmlElement("a:r")
    txt = OxmlElement("a:t")
    txt.text = label
    run.append(txt)
    paragraph.append(run)
    body.append(paragraph)
    shape.append(body)
    layout.shapes._spTree.insert_element_before(shape, "p:extLst")


def canonical_zip(parts: dict[str, bytes]) -> bytes:
    output = io.BytesIO()
    # ZIP_STORED : octets identiques quelle que soit la bibliothèque zlib (zlib, zlib-ng…).
    with zipfile.ZipFile(output, "w", zipfile.ZIP_STORED) as archive:
        for name, body in sorted(parts.items()):
            info = zipfile.ZipInfo(name, (2000, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED
            info.external_attr = 0o644 << 16
            archive.writestr(info, body)
    return output.getvalue()


def powerpoint(data: dict) -> bytes:
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333333), Inches(7.5)
    ids = prs.slide_masters[0]._element.sldLayoutIdLst
    for entry in list(ids)[7:]:
        prs.slide_masters[0].part.drop_rel(entry.rId)
        ids.remove(entry)
    for layout, (slug, title, subtitle) in zip(prs.slide_layouts, LAYOUTS):
        layout.name = slug
        layout._element.set("type", "cust")
        for shape in list(layout.shapes):
            layout.shapes._spTree.remove(shape._element)
        layout.background.fill.solid()
        layout.background.fill.fore_color.rgb = RGBColor.from_string(data["colors"]["background"][1:])
        placeholder(layout, 0, "title", title, .5, .35, 12.3, .9, data)
        if slug == "avant-apres":
            placeholder(layout, 1, "body", "Avant", .5, 1.5, 5.9, 5.4, data)
            placeholder(layout, 2, "body", "Après", 6.9, 1.5, 5.9, 5.4, data)
        elif slug == "visuel-plein-cadre":
            placeholder(layout, 1, "pic", subtitle, 0, 0, 13.333333, 7.5, data)
            title_shape = layout.shapes[0]._element
            layout.shapes._spTree.remove(title_shape)
            layout.shapes._spTree.insert_element_before(title_shape, "p:extLst")
        elif slug == "message-chiffre":
            placeholder(layout, 1, "body", "Chiffre clé", .7, 1.6, 11.9, 2.2, data)
            placeholder(layout, 2, "body", "Message · période · unité · référence", .7, 4.1, 11.9, 1.7, data)
        else:
            kind = {"tableau-kpi": "tbl", "graphique-simple": "chart"}.get(slug, "body")
            placeholder(layout, 1, kind, subtitle, .5, 1.5, 12.3, 5.4, data)
        slide = prs.slides.add_slide(layout)
        slide.shapes.title.text = title
        for shape in slide.placeholders:
            if shape.has_text_frame:
                for paragraph in shape.text_frame.paragraphs:
                    idx = shape.placeholder_format.idx
                    style = style_for_placeholder(slug, idx, data)
                    paragraph.font.name = style["powerpointFamily"]
                    paragraph.font.size = Pt(style["sizePt"])
                    paragraph.font.bold = style.get("powerpointBold", style["weight"] >= 700)
                    paragraph.font.italic = style["italic"]
                    color_key = "primary" if idx == 0 or slug == "message-chiffre" and idx == 1 else "accent" if slug == "titre" else "text"
                    paragraph.font.color.rgb = RGBColor.from_string(data["colors"][color_key][1:])
        slide.notes_slide.notes_text_frame.text = f"{GENERATED}\nGabarit : {slug}\n{subtitle}\nStyle non officiel · Aucun logo."
    prs.core_properties.title = data["name"] + " — modèle non officiel"
    prs.core_properties.author = "hotel-ppt-designer"
    from datetime import datetime
    prs.core_properties.created = prs.core_properties.modified = datetime(2000, 1, 1)
    buffer = io.BytesIO()
    prs.save(buffer)
    with zipfile.ZipFile(io.BytesIO(buffer.getvalue())) as archive:
        parts = {n: archive.read(n) for n in archive.namelist()}
    types = ET.fromstring(parts["[Content_Types].xml"])
    for node in types:
        if node.attrib.get("PartName") == "/ppt/presentation.xml":
            node.set("ContentType", "application/vnd.openxmlformats-officedocument.presentationml.template.main+xml")
    parts["[Content_Types].xml"] = ET.tostring(types, encoding="utf-8", xml_declaration=True)
    theme = ET.fromstring(parts["ppt/theme/theme1.xml"])
    scheme = theme.find(f".//{{{A}}}clrScheme")
    for key, value in {"dk1": "text", "lt1": "background", "dk2": "text", "lt2": "text-light",
                       "accent1": "primary", "accent2": "accent", "accent3": "primary",
                       "accent4": "accent", "accent5": "text", "accent6": "background",
                       "hlink": "primary", "folHlink": "text"}.items():
        node = scheme.find(f"{{{A}}}{key}")
        for child in list(node):
            node.remove(child)
        ET.SubElement(node, f"{{{A}}}srgbClr", {"val": data["colors"][value][1:]})
    for tag, role in (("majorFont", "title"), ("minorFont", "body")):
        theme.find(f".//{{{A}}}{tag}/{{{A}}}latin").set("typeface", data["roles"][role]["powerpointFamily"])
    parts["ppt/theme/theme1.xml"] = ET.tostring(theme, encoding="utf-8", xml_declaration=True)
    return canonical_zip(parts)


def expected_exports(brand: Path, draft: bool = False, powerpoint_copy: bool = False) -> dict[str, bytes]:
    raw, data = read_design(brand)
    fonts = font_inputs(brand, data, draft)
    resolve_roles(data, fonts)
    result = {"upload-claude-design/DESIGN.md": raw.encode("utf-8"), "upload-claude-design/SOURCES.md": (brand / "SOURCES.md").read_bytes()}
    result.update({"upload-claude-design/" + name: value for name, value in fonts.items()})
    layouts = "\n".join(f"{i}. `{slug}` — {title} : {hint}" for i, (slug, title, hint) in enumerate(LAYOUTS, 1))
    prompt = f"""<!-- {GENERATED} -->
# Prompt kit · {data['name']}

Style non officiel. Source SHA-256 : `{digest(raw.encode('utf-8'))}`.

Copier ce fichier dans votre IA, puis fournir le contenu rempli de la Partie B uniquement. La Partie A sert à préparer les données, pas à la mise en page.
Ne transmettre que des données autorisées par votre entreprise.

Tu prépares le contenu d'un rapport hôtelier en français, destiné à PowerPoint.
Respecte la structure de la Partie B fournie. N'invente aucune donnée manquante :
écris « À compléter ». Distingue faits, hypothèses et recommandations.
Pour chaque diapositive, fournis : numéro, identifiant de gabarit, titre, contenu,
unité, période, source, commentaire et notes orateur. N'affirme pas avoir créé un fichier PowerPoint.
Pour tableau-kpi : un tableau Markdown. Pour graphique-simple : les séries sous forme de CSV.
Utilise + / − et des libellés explicites pour les écarts ; ne code pas le sens par rouge/vert.

## Gabarits disponibles
{layouts}

## Paramètres visuels et sources (issus de DESIGN.md)
```json
{json.dumps(data, ensure_ascii=False, indent=2)}
```

## Travail demandé
Rapport : [type]. Hôtel : [nom]. Période : [période]. Public : [destinataires].
CONTENU-<rapport>.md : [coller la Partie B remplie].
Données et conventions financières : [coller ici].
Reporter ensuite le contenu dans les gabarits correspondants du fichier {data['slug']}.potx.
"""
    result["prompt-kit.md"] = prompt.encode("utf-8")
    result[data["slug"] + ".potx"] = powerpoint(data)
    if powerpoint_copy:
        from export_support import validate_powerpoint_copy
        candidate = brand / "powerpoint" / (data["slug"] + "-embedded.potx")
        validate_powerpoint_copy(candidate, result[data["slug"] + ".potx"], data, fonts)
        result[data["slug"] + ".potx"] = candidate.read_bytes()
    result["README.md"] = (f"# Exports · {data['name']}\n\n{GENERATED}\n\n"
        "A : upload-claude-design/ · B : prompt-kit.md · C : modèle .potx.\n\n"
        "Le .potx généré ne contient pas de polices incorporées. Il est provisoire.\n"
        "Installer les TTF/OFL fournis puis incorporer tous les caractères dans PowerPoint.\n"
        "Enregistrer la copie dans brands/<marque>/powerpoint/<marque>-embedded.potx,\n"
        "puis relancer generer_exports.py --powerpoint-copy et verifier_depot.py (voir docs/07).\n"
        "Ne pas modifier ces exports. La validation de publication refuse les polices absentes.\n").encode("utf-8")
    if powerpoint_copy:
        result["README.md"] = result["README.md"].replace(
            "Le .potx généré ne contient pas de polices incorporées. Il est provisoire.".encode(),
            "Le .potx provient de la copie PowerPoint dont les polices ont été contrôlées.".encode())
    manifest = {"schemaVersion": 1, "draft": draft, "designSha256": digest(raw.encode("utf-8")),
                "files": {name: digest(value) for name, value in sorted(result.items())},
                "fontEmbedding": "verified" if powerpoint_copy else "pending-powerpoint",
                "generatorSha256": digest(Path(__file__).read_bytes()),
                "modelSha256": digest((Path(__file__).parent / "design_model.py").read_bytes()),
                "fontCopyValidatorSha256": digest((Path(__file__).parent / "export_support.py").read_bytes())}
    result["manifest.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    return result


def generate(brand: Path, draft: bool = False, powerpoint_copy: bool = False) -> None:
    expected = expected_exports(brand, draft, powerpoint_copy)
    # Build everything before replacing generated output; preserve the previous set on failure.
    with tempfile.TemporaryDirectory(prefix="exports-", dir=brand) as temp:
        staging = Path(temp) / "exports"
        staging.mkdir()
        for name, value in expected.items():
            path = staging / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(value)
        target = brand / "exports"
        backup = Path(temp) / "previous"
        if target.exists():
            if target.is_symlink():
                raise ValueError("exports ne doit pas être un lien symbolique.")
            target.rename(backup)
        try:
            staging.rename(target)
        except Exception:
            if backup.exists():
                backup.rename(target)
            raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brand", required=True, help="Dossier sous brands/, ex. accor")
    parser.add_argument("--draft", action="store_true", help="Autoriser l'absence de TTF ; interdit pour publication")
    parser.add_argument("--powerpoint-copy", action="store_true", help="Contrôler et importer la copie incorporée par PowerPoint")
    args = parser.parse_args()
    brand = ROOT / "brands" / args.brand
    if brand.parent.resolve() != (ROOT / "brands").resolve() or brand.name.startswith("_"):
        parser.error("Marque invalide.")
    try:
        generate(brand, args.draft, args.powerpoint_copy)
    except Exception as exc:
        print(f"ERREUR : {exc}", file=sys.stderr)
        return 1
    print(f"Exports A/B/C générés : {brand / 'exports'} ; polices {'contrôlées' if args.powerpoint_copy else 'en attente'}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
