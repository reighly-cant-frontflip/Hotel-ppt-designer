#!/usr/bin/env python3
"""Check export synchronization, static OFL fonts and PowerPoint embedding."""
from __future__ import annotations

import io
import posixpath
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from fontTools.ttLib import TTFont
from pptx import Presentation

from generer_exports import A, LAYOUTS, P, R, ROOT, canonical_zip, expected_exports


def package(data: bytes) -> dict[str, bytes]:
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if len(archive.namelist()) != len(set(archive.namelist())):
            raise ValueError("Entrées ZIP dupliquées.")
        return {name: archive.read(name) for name in archive.namelist()}


def load_template(parts: dict[str, bytes]):
    # python-pptx's public loader rejects .potx. Adapt only an in-memory copy.
    temporary = dict(parts)
    types = ET.fromstring(temporary["[Content_Types].xml"])
    for node in types:
        if node.attrib.get("PartName") == "/ppt/presentation.xml":
            node.set("ContentType", "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml")
    temporary["[Content_Types].xml"] = ET.tostring(types)
    return Presentation(io.BytesIO(canonical_zip(temporary)))


def style_snapshot(parts: dict[str, bytes]):
    # Compare visible template content without relying on Office XML serialization.
    prs = load_template(parts)
    def shapes(items):
        return [(s.name, int(s.left), int(s.top), int(s.width), int(s.height),
                 s.placeholder_format.idx if s.is_placeholder else None,
                 s.text if s.has_text_frame else None,
                 tuple((n.tag, tuple(sorted(n.attrib.items()))) for n in s._element.iter()
                       if n.tag in (f"{{{A}}}defRPr", f"{{{A}}}rPr", f"{{{A}}}latin", f"{{{A}}}srgbClr"))) for s in items]
    theme = ET.fromstring(parts["ppt/theme/theme1.xml"])
    colors = theme.find(f".//{{{A}}}clrScheme")
    palette = [(n.tag, tuple((c.tag, sorted(c.attrib.items())) for c in n)) for n in colors]
    fontfaces = [n.attrib.get("typeface") for n in theme.findall(f".//{{{A}}}fontScheme//{{{A}}}latin")]
    layouts = [(l.name, shapes(l.shapes),
                tuple(n.attrib.get("val") for n in l._element.iter(f"{{{A}}}srgbClr"))) for l in prs.slide_layouts]
    slides = [shapes(s.shapes) for s in prs.slides]
    return (int(prs.slide_width), int(prs.slide_height), layouts, slides, palette, fontfaces)


def font_identity(raw: bytes):
    with TTFont(io.BytesIO(raw)) as font:
        if "fvar" in font:
            raise ValueError("Police incorporée variable.")
        names = {n.toUnicode() for n in font["name"].names if n.nameID == 6}
        return names, set((font.getBestCmap() or {}).keys())


def validate_powerpoint_copy(candidate: Path, generated: bytes, data: dict, fonts: dict):
    parts = package(candidate.read_bytes())
    base = package(generated)
    if style_snapshot(parts) != style_snapshot(base):
        raise ValueError("Copie PowerPoint désynchronisée : contenu, géométrie, palette ou polices différents. Régénérer et réincorporer.")
    check_template(parts)
    root = ET.fromstring(parts["ppt/presentation.xml"])
    entries = root.findall(f"{{{P}}}embeddedFontLst/{{{P}}}embeddedFont")
    if not entries:
        raise ValueError(".potx : aucune police incorporée.")
    rels = ET.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    mapping = {n.attrib["Id"]: n.attrib for n in rels}
    embedded = []
    for entry in entries:
        declaration = entry.find(f"{{{P}}}font")
        declared_family = declaration.attrib.get("typeface") if declaration is not None else None
        if not declared_family:
            raise ValueError("Famille de police incorporée non déclarée.")
        for node in entry:
            if node.tag == f"{{{P}}}font":
                continue
            relationship = mapping.get(node.attrib.get(f"{{{R}}}id"), {})
            if relationship.get("TargetMode") == "External" or not relationship.get("Type", "").endswith("/font"):
                raise ValueError("Relation de police incorporée invalide.")
            target = relationship.get("Target", "")
            resolved = posixpath.normpath(target.lstrip("/") if target.startswith("/") else "ppt/" + target)
            if resolved not in parts:
                raise ValueError("Données de police incorporée absentes.")
            try:
                identity = font_identity(parts[resolved])
                with TTFont(io.BytesIO(parts[resolved])) as actual_font:
                    family_names = {n.toUnicode() for n in actual_font["name"].names if n.nameID in (1, 16)}
            except Exception as exc:
                raise ValueError("Données de police illisibles : ce vérificateur exige une TTF incorporée lisible, sans obfuscation.") from exc
            if declared_family not in family_names:
                raise ValueError("La famille OOXML déclarée ne correspond pas à la TTF incorporée.")
            embedded.append(identity)
    required = {style["fontFile"] for style in data["roles"].values() if "fontFile" in style}
    inputs = [font_identity(value) for name, value in fonts.items() if name in required]
    if not inputs:
        raise ValueError("Aucune police OFL source pour vérifier l'incorporation.")
    for names, glyphs in inputs:
        if not any(names & embedded_names and glyphs <= embedded_glyphs for embedded_names, embedded_glyphs in embedded):
            raise ValueError("Police source absente ou incorporée partiellement. Sélectionner « Incorporer tous les caractères ».")


def check_template(parts: dict[str, bytes]):
    types = ET.fromstring(parts["[Content_Types].xml"])
    if not any(n.attrib.get("PartName") == "/ppt/presentation.xml" and
               n.attrib.get("ContentType", "").endswith("presentationml.template.main+xml") for n in types):
        raise ValueError("Le fichier doit être un modèle .potx, pas un .pptx renommé.")
    prs = load_template(parts)
    if [l.name for l in prs.slide_layouts] != [x[0] for x in LAYOUTS]:
        raise ValueError("Le modèle doit contenir exactement les sept gabarits attendus.")


def verify(brand: Path, release: bool = False, draft: bool = False, powerpoint_copy: bool = False):
    # Depuis le 2026-11-25, la copie PowerPoint incorporée (chemin C) n'est plus exigée pour publier :
    # la publication repose sur le test propre du chemin A (verifier_depot.py). TTF/OFL restent exigées.
    if release and draft:
        raise ValueError("Publication bloquée : TTF/OFL requises (sans --draft).")
    expected = expected_exports(brand, draft, powerpoint_copy)
    target = brand / "exports"
    actual = {p.relative_to(target).as_posix(): p.read_bytes() for p in target.rglob("*") if p.is_file()}
    mismatches = sorted(set(expected) ^ set(actual))
    mismatches += sorted(name for name in expected.keys() & actual.keys() if expected[name] != actual[name])
    if mismatches:
        raise ValueError("Exports désynchronisés : " + ", ".join(mismatches))
    check_template(package(actual[brand.name + ".potx"]))
