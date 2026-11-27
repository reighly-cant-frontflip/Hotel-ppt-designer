# -*- coding: utf-8 -*-
"""
Vérification du dépôt + tableau des groupes pour le README
==========================================================
Usage :  python scripts/verifier_depot.py              → contrôle et affiche le tableau
         python scripts/verifier_depot.py --maj-readme → réécrit le tableau dans README.md

Contrôles :
  - chaque dossier brands/<groupe>/ contient PARAMETRES.md et SOURCES.md ;
  - SOURCES.md a un front matter avec groupe, version, statut, date_extraction ;
  - un groupe au statut « teste » a un DESIGN.md, une date d'extraction et au moins une ligne
    dans « Historique des tests » ;
  - TTF statiques sous fonts/ avec OFL.txt seulement ; aucun logo ;
  - exports synchronisés avec DESIGN.md ;
  - --release : statut « teste » et au moins un test du chemin A en environnement propre réussi
    (ligne de « Historique des tests » : Chemin commençant par A, Environnement « propre » sans
    « pas », Résultat avec ✅). Le .potx incorporé (chemin C) est facultatif depuis le 2026-11-25.

  - chaque DESIGN.md passe le linter officiel du format (`npx @google/design.md lint`) :
    erreur = échec ; avertissements affichés. Sans Node.js, ce contrôle est sauté (signalé).

Dépendances : requirements.txt et npm ci (lint officiel épinglé). Code de sortie 1 si une
erreur est trouvée.
"""
import argparse
import json
from pathlib import Path
import os
import re
import shutil
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRANDS = os.path.join(RACINE, "brands")
README = os.path.join(RACINE, "README.md")
DEBUT, FIN = "<!-- TABLE-GROUPES:DEBUT -->", "<!-- TABLE-GROUPES:FIN -->"
INTERDITS = (".ttf", ".otf", ".woff", ".woff2", ".eot")
STATUTS = {"teste": "✅ testé", "brouillon": "🔓 brouillon"}


def front_matter(chemin):
    with open(chemin, encoding="utf-8") as f:
        texte = f.read()
    m = re.match(r"---\n(.*?)\n---", texte, re.S)
    meta = {}
    if m:
        for ligne in m.group(1).splitlines():
            if ":" in ligne:
                cle, val = ligne.split(":", 1)
                meta[cle.strip()] = val.split(" #")[0].strip().strip('"')
    return meta, texte


def tests_consignes(texte):
    bloc = texte.split("## Historique des tests", 1)
    if len(bloc) < 2:
        return 0
    lignes = [l for l in bloc[1].splitlines() if l.startswith("|")][2:]
    return sum(1 for l in lignes if l.strip("| ").strip())


def test_a_propre(texte):
    """Lignes de l'historique : chemin A, environnement propre, résultat ✅."""
    bloc = texte.split("## Historique des tests", 1)
    if len(bloc) < 2:
        return 0
    lignes = [l for l in bloc[1].splitlines() if l.startswith("|")]
    if len(lignes) < 3:
        return 0
    entete = [c.strip().lower() for c in lignes[0].strip("|").split("|")]
    try:
        i_ch, i_env, i_res = (next(i for i, c in enumerate(entete) if c.startswith(n)) for n in ("chemin", "environnement", "résultat"))
    except StopIteration:
        return 0
    n = 0
    for l in lignes[2:]:
        cells = [c.strip() for c in l.strip("|").split("|")]
        if len(cells) <= max(i_ch, i_env, i_res):
            continue
        env = cells[i_env].lower()
        if cells[i_ch].upper().startswith("A") and "propre" in env and "pas" not in env and "✅" in cells[i_res]:
            n += 1
    return n


def lint_design(chemin):
    """Use the pinned official linter; unavailable or malformed output never counts as passing."""
    local = Path(RACINE) / "node_modules" / ".bin" / "design.md"
    command = [str(local)] if local.is_file() else (["npx", "--no-install", "@google/design.md@0.4.0"] if shutil.which("npx") else None)
    if command is None:
        return None
    try:
        result = subprocess.run(command + ["lint", chemin], capture_output=True, text=True, timeout=60)
        rapport = json.loads(result.stdout)
        summary = rapport["summary"]
        if not isinstance(summary.get("errors"), int):
            return None
        messages = ["{} {} : {}".format(f["severity"], f.get("path", ""), f["message"])
                    for f in rapport.get("findings", []) if f["severity"] in ("error", "warning")]
        errors = summary["errors"]
        if result.returncode and not errors:
            return None
        return errors, summary.get("warnings", 0), messages
    except (OSError, subprocess.SubprocessError, ValueError, KeyError):
        return None



def main(maj_readme=False, brand=None, release=False, require_lint=False, powerpoint_copy=False, draft=False):
    erreurs, lignes = [], []
    # Règles d'import des skills claude.ai : nom en minuscules, chiffres et tirets, sans « claude » ni « anthropic ».
    chemin_skill = os.path.join(RACINE, "SKILL.md")
    nom_skill = front_matter(chemin_skill)[0].get("name", "") if os.path.exists(chemin_skill) else None
    if nom_skill is not None and (not re.fullmatch(r"[a-z0-9-]{1,64}", nom_skill) or re.search(r"claude|anthropic", nom_skill)):
        erreurs.append("SKILL.md : nom de skill refusé à l'import (« {} »)".format(nom_skill))
    for racine, dossiers, fichiers in os.walk(RACINE):
        dossiers[:] = [d for d in dossiers if d not in (".git", "node_modules", ".venv", "__pycache__")]
        for f in fichiers:
            rel = os.path.relpath(os.path.join(racine, f), RACINE)
            if f.lower().endswith(INTERDITS):
                parts = Path(rel).parts
                allowed = (len(parts) >= 4 and parts[0] == "brands" and
                           (parts[2] == "fonts" or len(parts) >= 6 and parts[2:5] == ("exports", "upload-claude-design", "fonts"))
                           # marque fictive des tests : mêmes règles (TTF OFL), hors bibliothèque
                           or len(parts) >= 5 and parts[:2] == ("tests", "fixtures") and parts[3] == "fonts")
                if not allowed or not f.lower().endswith(".ttf"):
                    erreurs.append("police hors fonts/ ou format non TTF : " + rel)
                elif not Path(racine, "OFL.txt").is_file():
                    erreurs.append("licence OFL.txt manquante : " + rel)
            if rel.startswith("brands") and re.search(r"logo", f, re.I):
                erreurs.append("fichier de logo interdit : " + rel)

    for dossier in sorted(os.listdir(BRANDS)):
        chemin = os.path.join(BRANDS, dossier)
        if not os.path.isdir(chemin) or dossier.startswith(("_", ".")):
            continue
        if brand and dossier != brand:
            continue
        for requis in ("PARAMETRES.md", "SOURCES.md"):
            if not os.path.exists(os.path.join(chemin, requis)):
                erreurs.append("{} : {} manquant".format(dossier, requis))
        if not os.path.exists(os.path.join(chemin, "SOURCES.md")):
            continue
        meta, texte = front_matter(os.path.join(chemin, "SOURCES.md"))
        for cle in ("groupe", "version", "statut", "date_extraction"):
            if cle not in meta:
                erreurs.append("{} : champ « {} » absent de SOURCES.md".format(dossier, cle))
        statut = meta.get("statut", "")
        if statut not in STATUTS:
            erreurs.append("{} : statut inconnu « {} »".format(dossier, statut))
        a_design = os.path.exists(os.path.join(chemin, "DESIGN.md"))
        if meta.get("readiness") == "research":
            if statut != "brouillon":
                erreurs.append(dossier + " : une recherche doit rester brouillon")
            if not a_design:
                erreurs.append(dossier + " : recherche sans DESIGN.md documentant les lacunes")
            export_dir = Path(chemin) / "exports"
            if export_dir.exists() and any(p.is_symlink() or p.is_file() and p.relative_to(export_dir).as_posix() != "README.md" for p in export_dir.rglob("*")):
                erreurs.append(dossier + " : recherche avec exports générés ou fichiers inattendus")
            if release:
                erreurs.append(dossier + " : publication interdite pendant la recherche")
            print("[recherche] {} : aucune validation de design ou d’export ; tokens à collecter".format(dossier))
            lignes.append("| {} | `brands/{}/` | {} | {} | {} | {} |".format(
                meta.get("groupe", dossier), dossier, meta.get("version", "—"),
                meta.get("date_extraction") or "—", STATUTS.get(statut, "?"),
                meta.get("type") or "recherche : tokens à collecter"))
            continue
        if a_design:
            lint = lint_design(os.path.join(chemin, "DESIGN.md"))
            if lint is None:
                print("[lint] {} : non exécuté (installer npm ci ; aucune validation implicite)".format(dossier))
                if require_lint or release:
                    erreurs.append(dossier + " : lint officiel obligatoire mais indisponible")
            else:
                nb_err, nb_warn, messages = lint
                print("[lint] {} : {} erreur(s), {} avertissement(s)".format(dossier, nb_err, nb_warn))
                for m in messages:
                    print("       " + m)
                if nb_err:
                    erreurs.append("{} : DESIGN.md non conforme au format ({} erreur(s))".format(dossier, nb_err))
        if a_design:
            try:
                from export_support import verify
                from generer_exports import font_inputs, read_design
                design_raw, design_data = read_design(Path(chemin))
                font_inputs(Path(chemin), design_data, draft=draft)
                manifest_path = Path(chemin) / "exports" / "manifest.json"
                manifest = json.loads(manifest_path.read_text()) if manifest_path.is_file() else {}
                use_copy = powerpoint_copy or manifest.get("fontEmbedding") == "verified"
                verify(Path(chemin), release=release, draft=draft, powerpoint_copy=use_copy)
                print("[exports] {} : synchronisés ; {}".format(dossier, "polices incorporées contrôlées" if use_copy else "polices PowerPoint non incorporées, prototype uniquement"))
            except Exception as exc:
                erreurs.append("{} : {}".format(dossier, exc))
        elif Path(chemin, "exports").exists():
            erreurs.append(dossier + " : exports présents sans DESIGN.md")
        if release and (not a_design or statut != "teste" or not re.match(r"https://", meta.get("url_reference", ""))):
            erreurs.append(dossier + " : publication requiert DESIGN.md, statut teste et URL de source HTTPS renseignée")
        if release and test_a_propre(texte) == 0:
            erreurs.append(dossier + " : publication requiert un test du chemin A en environnement propre réussi (docs/05)")
        if statut == "teste":
            if not a_design:
                erreurs.append(dossier + " : « teste » sans DESIGN.md")
            if not meta.get("date_extraction"):
                erreurs.append(dossier + " : « teste » sans date d'extraction")
            if tests_consignes(texte) == 0:
                erreurs.append(dossier + " : « teste » sans ligne dans l'historique des tests")
        remarque = meta.get("type", "") or ("" if a_design else "sources à collecter")
        lignes.append("| {} | `brands/{}/` | {} | {} | {} | {} |".format(
            meta.get("groupe", dossier), dossier, meta.get("version", "—") or "—",
            meta.get("date_extraction") or "—", STATUTS.get(statut, "?"), remarque))

    if brand and not lignes:
        erreurs.append("Marque absente : " + brand)

    tableau = "\n".join([
        "| Groupe | Dossier | Version | Extraction CSS | Statut | Remarque |",
        "|---|---|---|---|---|---|"] + lignes)
    print(tableau)

    if maj_readme:
        with open(README, encoding="utf-8") as f:
            texte = f.read()
        if DEBUT in texte and FIN in texte:
            avant, reste = texte.split(DEBUT, 1)
            _, apres = reste.split(FIN, 1)
            with open(README, "w", encoding="utf-8") as f:
                f.write(avant + DEBUT + "\n" + tableau + "\n" + FIN + apres)
            print("\nREADME.md mis à jour.")
        else:
            erreurs.append("marqueurs du tableau absents de README.md")

    if erreurs:
        print("\nERREURS :")
        for e in erreurs:
            print("  - " + e)
        sys.exit(1)
    print("\nAucune erreur.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Vérifier métadonnées, lint officiel, exports et polices")
    parser.add_argument("--maj-readme", action="store_true")
    parser.add_argument("--brand")
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--require-lint", action="store_true")
    parser.add_argument("--powerpoint-copy", action="store_true")
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    if args.brand and (Path(args.brand).name != args.brand or args.brand.startswith(("_", "."))):
        parser.error("Marque invalide")
    if args.maj_readme and args.brand:
        parser.error("--maj-readme requiert toutes les marques (omettre --brand)")
    main(args.maj_readme, args.brand, args.release, args.require_lint, args.powerpoint_copy, args.draft)
