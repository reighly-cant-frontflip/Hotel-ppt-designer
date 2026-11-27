"""Read the existing Google DESIGN.md YAML; keep visual tokens in one place."""
import re
from pathlib import Path

import yaml

LAYOUT_IDS = ["titre", "message-chiffre", "visuel-plein-cadre", "avant-apres", "conclusion", "tableau-kpi", "graphique-simple"]
GENERIC_FONTS = {"serif", "sans-serif", "monospace", "system-ui", "cursive", "fantasy"}


def yaml_document(path):
    raw = Path(path).read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", raw, re.S)
    if not match:
        raise ValueError(f"Front matter YAML manquant : {path}")
    data = yaml.safe_load(match[1])
    if not isinstance(data, dict):
        raise ValueError("Front matter invalide.")
    return raw, data


def family_chain(token):
    chain = token.get("fontFamily", "")
    if not isinstance(chain, str):
        raise ValueError("fontFamily doit rester une pile CSS (chaîne).")
    return [x.strip().strip("\"'") for x in chain.split(",") if x.strip()]


def css_points(value):
    match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?)(rem|px|pt)", str(value))
    if not match:
        raise ValueError(f"fontSize non convertible : {value}")
    result = float(match[1]) * {"rem": 12, "px": .75, "pt": 1}[match[2]]
    if not 0 < result <= 144:
        raise ValueError("Taille de police hors limites.")
    return result


def read_design(brand):
    raw, tokens = yaml_document(brand / "DESIGN.md")
    source_raw, source = yaml_document(brand / "SOURCES.md")
    if source.get("readiness") == "research":
        raise ValueError("Marque en recherche : tokens corporate non confirmés ; génération interdite, même avec --draft.")
    sections = re.findall(r"^## (.+)$", raw, re.M)
    if "Slides" not in sections or "Known Gaps" not in sections:
        raise ValueError("Sections Slides et Known Gaps requises.")
    slides = raw.split("## Slides", 1)[1].split("## Known Gaps", 1)[0]
    blocks = re.findall(r"```yaml\s*\n(.*?)\n```", slides, re.S)
    mappings = [yaml.safe_load(block) for block in blocks]
    mappings = [x["export-slides"] for x in mappings if isinstance(x, dict) and "export-slides" in x]
    if len(mappings) != 1:
        raise ValueError("## Slides doit contenir un bloc YAML export-slides (rôles, pas de palette dupliquée).")
    mapping = mappings[0]
    if mapping.get("layouts") != LAYOUT_IDS:
        raise ValueError("Les sept gabarits doivent être déclarés dans export-slides.layouts.")
    colors = tokens.get("colors", {})
    for key in ("primary", "accent", "background", "text-dark", "text-light"):
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(colors.get(key, ""))):
            raise ValueError(f"Couleur absente/invalide : {key}")
    typography = tokens.get("typography", {})
    roles = {}
    minima = mapping.get("minimumPt", {})
    for role in ("title", "accent", "body", "kpi", "table"):
        reference = mapping.get("roles", {}).get(role)
        if not re.fullmatch(r"\{typography\.[\w-]+\}", str(reference)):
            raise ValueError(f"Référence typography invalide pour {role}.")
        key = reference[len("{typography."):-1]
        if key not in typography:
            raise ValueError(f"Token absent : typography.{key}")
        token = typography[key]
        chain = family_chain(token)
        if not chain:
            raise ValueError(f"Pile de police vide : {key}")
        minimum = minima.get(role)
        if not isinstance(minimum, (float, int)) or not 12 <= minimum <= 72:
            raise ValueError(f"minimumPt invalide : {role}")
        weight = token.get("fontWeight", 400)
        if weight not in range(100, 1000, 100):
            raise ValueError(f"fontWeight invalide : {key}")
        roles[role] = {"token": key, "fontFamily": chain, "sizePt": max(css_points(token["fontSize"]), minimum),
                       "weight": weight, "italic": key in mapping.get("italicTokens", [])}
    gaps = raw.split("## Known Gaps", 1)[1].strip()
    return raw, {"schemaVersion": 1, "slug": brand.name, "name": source.get("groupe", tokens.get("name", brand.name)),
                 "status": source.get("statut", "brouillon"), "colors": {**colors, "text": colors["text-dark"]},
                 "typography": {"fontFamily": roles["body"]["fontFamily"], "titlePt": roles["title"]["sizePt"], "bodyPt": roles["body"]["sizePt"]},
                 "roles": roles, "slides": LAYOUT_IDS, "sourceMetadata": source, "knownGaps": gaps,
                 "tokens": tokens, "exportMapping": mapping}
