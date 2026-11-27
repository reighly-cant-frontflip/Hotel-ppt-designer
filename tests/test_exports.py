"""Real licensed font fixtures; automated checks do not claim a PowerPoint UI test."""
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests/fixtures/marque-fictive"
sys.path.insert(0, str(ROOT / "scripts"))
from demo_data import load_demo
from design_model import read_design
from generer_exports import A, P, R, LAYOUTS, canonical_zip, digest, expected_exports, font_inputs, generate, resolve_roles
from export_support import load_template, package, validate_powerpoint_copy, verify
from fontTools.ttLib import TTFont, newTable
import verifier_depot
from verifier_depot import lint_design


class MigrationTest(unittest.TestCase):
    def test_original_reports_preserved_byte_for_byte(self):
        hashes = json.loads((ROOT / "tests/fixtures/original-report-hashes.json").read_text())
        for name, expected in hashes.items():
            self.assertEqual(digest((ROOT / name).read_bytes()), expected, name)

    def test_common_demo_financial_consistency(self):
        data = load_demo()
        for row in data.values():
            self.assertEqual(row["revpar_eur"], row["occupancy_pct"] / 100 * row["adr_eur"])
        actual = data["actual"]
        self.assertEqual(actual["occupancy_pct"], Decimal(70))
        self.assertEqual(actual["adr_eur"], Decimal(150))
        self.assertEqual(actual["revpar_eur"], Decimal(105))
        self.assertEqual(actual["gop_margin_pct"], Decimal(30))
        self.assertEqual(actual["fb_cost_pct"], Decimal(30))

    def test_bad_lint_output_is_not_a_pass(self):
        failed = subprocess.CompletedProcess([], 1, stdout="", stderr="tool failed")
        with patch("verifier_depot.subprocess.run", return_value=failed):
            self.assertIsNone(lint_design(str(ROOT / "tests/fixtures/marque-fictive/DESIGN.md")))


class AccorWebTest(unittest.TestCase):
    def test_archived_root_scale_and_font_weights(self):
        brand = ROOT / "brands/accor"
        _, model = read_design(brand)
        self.assertEqual(model["colors"]["primary"], "#050033")
        # Archived html is 10px/rem: 4.8rem = 48px = 36pt, not 57.6pt.
        self.assertEqual(model["roles"]["title"]["sizePt"], 36)
        self.assertEqual(model["roles"]["accent"]["sizePt"], 30)
        self.assertEqual(model["roles"]["body"]["sizePt"], 18)
        self.assertEqual(model["roles"]["kpi"]["sizePt"], 86.25)
        self.assertEqual(model["roles"]["title"]["weight"], 300)
        self.assertEqual(model["roles"]["body"]["weight"], 400)
        fonts = font_inputs(brand, model)
        resolve_roles(model, fonts)
        self.assertEqual(model["roles"]["title"]["fontFile"], "fonts/redhatdisplay/RedHatDisplay-Light.ttf")
        self.assertEqual(model["roles"]["body"]["fontFile"], "fonts/montserrat/Montserrat-Regular.ttf")

    def test_exports_match_archived_brand_design(self):
        verify(ROOT / "brands/accor")


class ResearchTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.brands = self.root / "brands"
        self.brand = self.brands / "accor"
        self.brand.mkdir(parents=True)
        for name in ("PARAMETRES.md", "SOURCES.md", "DESIGN.md"):
            shutil.copy2(ROOT / "brands/accor" / name, self.brand / name)
        source = self.brand / "SOURCES.md"
        source.write_text(source.read_text().replace('readiness: "ready"', 'readiness: "research"'))
        (self.brand / "exports").mkdir()
        (self.brand / "exports/README.md").write_text("Research only; no generated exports.")

    def check_repo(self, **kwargs):
        with patch.object(verifier_depot, "BRANDS", str(self.brands)), patch.object(verifier_depot, "RACINE", str(self.root)), patch.object(verifier_depot, "lint_design") as lint:
            try:
                verifier_depot.main(**kwargs)
            finally:
                lint.assert_not_called()  # Never imply an active-design lint for a research document.

    def test_research_is_not_exportable_even_as_draft(self):
        for draft in (False, True):
            with self.assertRaisesRegex(ValueError, "recherche"):
                expected_exports(self.brand, draft=draft)

    def test_research_checks_do_not_claim_design_validation(self):
        self.check_repo(require_lint=True)
        with self.assertRaises(SystemExit) as result:
            self.check_repo(release=True)
        self.assertEqual(result.exception.code, 1)

    def test_research_rejects_fake_exports_and_tested_status(self):
        (self.brand / "exports/accor.potx").write_bytes(b"fake")
        with self.assertRaises(SystemExit):
            self.check_repo()
        (self.brand / "exports/accor.potx").unlink()
        source = self.brand / "SOURCES.md"
        source.write_text(source.read_text().replace('statut: "brouillon"', 'statut: "teste"'))
        with self.assertRaises(SystemExit):
            self.check_repo()


class ExportTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.brand = Path(self.temp.name) / "marque-fictive"
        self.brand.mkdir()
        for name in ("DESIGN.md", "SOURCES.md"):
            shutil.copy2(FIXTURE / name, self.brand / name)
        shutil.copytree(FIXTURE / "fonts", self.brand / "fonts")

    def test_yaml_and_role_typography_preserved(self):
        raw, model = read_design(self.brand)
        self.assertEqual(model["colors"]["background"], "#F5F1EA")
        self.assertEqual(model["roles"]["title"]["weight"], 800)
        self.assertTrue(model["roles"]["kpi"]["italic"])
        self.assertEqual(model["roles"]["table"]["sizePt"], 18)
        self.assertEqual(model["tokens"]["typography"]["number-big"]["fontFeature"], "tnum")

    def test_three_paths_seven_actual_layouts_and_no_extra_palette(self):
        exports = expected_exports(self.brand)
        prs = load_template(package(exports["marque-fictive.potx"]))
        self.assertEqual([l.name for l in prs.slide_layouts], [x[0] for x in LAYOUTS])
        self.assertEqual(len(prs.slides), 7)
        title = prs.slides[0].shapes.title.text_frame.paragraphs[0].font
        self.assertEqual(title.size.pt, 36)
        self.assertIn("ExtraBold", title.name)
        self.assertFalse(title.bold)  # weight 800 is already baked into this Windows family.
        self.assertEqual(prs.slide_layouts[5].placeholders[1].placeholder_format.type.name, "TABLE")
        self.assertEqual(prs.slide_layouts[6].placeholders[1].placeholder_format.type.name, "CHART")
        self.assertTrue(prs.slides[1].placeholders[1].text_frame.paragraphs[0].font.italic)
        theme = ET.fromstring(package(exports["marque-fictive.potx"])["ppt/theme/theme1.xml"])
        _, model = read_design(self.brand)
        palette = {v[1:].upper() for k, v in model["colors"].items() if k != "primary-favicon"}
        scheme = theme.find(f".//{{{A}}}clrScheme")
        self.assertTrue({n.attrib["val"].upper() for n in scheme.iter(f"{{{A}}}srgbClr")} <= palette)
        self.assertEqual(exports["upload-claude-design/DESIGN.md"], (self.brand / "DESIGN.md").read_bytes())
        self.assertIn("prompt-kit.md", exports)

    def test_reproducible_and_manual_edits_rejected(self):
        self.assertEqual(expected_exports(self.brand), expected_exports(self.brand))
        generate(self.brand)
        verify(self.brand)
        (self.brand / "exports/prompt-kit.md").write_text("manual edit")
        with self.assertRaisesRegex(ValueError, "désynchronisés"):
            verify(self.brand)

    def test_color_change_updates_all_three_paths(self):
        before = expected_exports(self.brand)
        path = self.brand / "DESIGN.md"
        path.write_text(path.read_text().replace("#1B4F8C", "#1C4F8C"))
        after = expected_exports(self.brand)
        for name in ("upload-claude-design/DESIGN.md", "prompt-kit.md", "marque-fictive.potx"):
            self.assertNotEqual(before[name], after[name])

    def test_missing_and_extra_generated_files_rejected(self):
        generate(self.brand)
        (self.brand / "exports/extra.txt").write_text("unexpected")
        with self.assertRaisesRegex(ValueError, "extra.txt"):
            verify(self.brand)
        generate(self.brand)
        (self.brand / "exports/marque-fictive.potx").unlink()
        with self.assertRaisesRegex(ValueError, "marque-fictive.potx"):
            verify(self.brand)

    def test_missing_and_invalid_license_rejected(self):
        path = self.brand / "fonts/firasans/OFL.txt"
        original = path.read_bytes()
        path.unlink()
        with self.assertRaisesRegex(ValueError, "manquante"):
            expected_exports(self.brand)
        path.write_text("Not a license")
        with self.assertRaisesRegex(ValueError, "Licence OFL 1.1 invalide"):
            expected_exports(self.brand)
        path.write_bytes(original)

    def test_variable_font_rejected(self):
        path = self.brand / "fonts/firasans/FiraSans-Regular.ttf"
        with TTFont(path) as font:
            font["fvar"] = newTable("fvar")
            font["fvar"].axes, font["fvar"].instances = [], []
            output = io.BytesIO()
            font.save(output)
        path.write_bytes(output.getvalue())
        with self.assertRaisesRegex(ValueError, "variable interdite"):
            expected_exports(self.brand)

    def test_provenance_changed_license_rejected(self):
        path = self.brand / "fonts/inter/OFL.txt"
        path.write_bytes(path.read_bytes() + b"\nchanged\n")
        with self.assertRaisesRegex(ValueError, "Provenance"):
            expected_exports(self.brand)

    def test_invalid_generation_preserves_previous_exports(self):
        generate(self.brand)
        before = (self.brand / "exports/manifest.json").read_bytes()
        path = self.brand / "DESIGN.md"
        path.write_text(path.read_text().replace('background: "#F5F1EA"', 'background: "invalid"'))
        with self.assertRaises(ValueError):
            generate(self.brand)
        self.assertEqual(before, (self.brand / "exports/manifest.json").read_bytes())

    def test_release_no_longer_requires_embedding(self):
        generate(self.brand)
        verify(self.brand, release=True)  # chemin C facultatif depuis 2026-11-25
        with self.assertRaisesRegex(ValueError, "Publication bloquée"):
            verify(self.brand, release=True, draft=True)

    def test_release_requires_clean_path_a_test(self):
        import verifier_depot
        head = "## Historique des tests\n\n| Date | Chemin | Environnement | Assets | Résultat |\n|---|---|---|---|---|\n"
        self.assertEqual(verifier_depot.test_a_propre(head + "| 2026-11-25 | A — Slides | Compte de l'auteur, pas un environnement propre | v0.3 | ✅ Rendu |\n"), 0)
        self.assertEqual(verifier_depot.test_a_propre(head + "| 2026-12-01 | B | Environnement propre | v0.3 | ✅ |\n"), 0)
        self.assertEqual(verifier_depot.test_a_propre(head + "| 2026-12-01 | A — Slides | Environnement propre, projet neuf | v0.3 | ⚠️ 7/9 |\n"), 0)
        self.assertEqual(verifier_depot.test_a_propre(head + "| 2026-12-01 | A — Slides | Environnement propre, projet neuf | v0.3 | ✅ 9/9 |\n"), 1)

    def embedded_fixture(self):
        base = expected_exports(self.brand)["marque-fictive.potx"]
        raw, model = read_design(self.brand)
        fonts = font_inputs(self.brand, model)
        resolve_roles(model, fonts)
        parts = package(base)
        root = ET.fromstring(parts["ppt/presentation.xml"])
        entries = ET.SubElement(root, f"{{{P}}}embeddedFontLst")
        rels = ET.fromstring(parts["ppt/_rels/presentation.xml.rels"])
        types = ET.fromstring(parts["[Content_Types].xml"])
        ET.SubElement(types, "{http://schemas.openxmlformats.org/package/2006/content-types}Default",
                      {"Extension": "fntdata", "ContentType": "application/x-fontdata"})
        required = sorted({s["fontFile"] for s in model["roles"].values()})
        for i, name in enumerate(required):
            entry = ET.SubElement(entries, f"{{{P}}}embeddedFont")
            style = next(s for s in model["roles"].values() if s["fontFile"] == name)
            ET.SubElement(entry, f"{{{P}}}font", {"typeface": style["powerpointFamily"]})
            ET.SubElement(entry, f"{{{P}}}{'italic' if style['italic'] else 'regular'}", {f"{{{R}}}id": f"rIdFont{i}"})
            target = f"fonts/font{i}.fntdata"
            ET.SubElement(rels, "{http://schemas.openxmlformats.org/package/2006/relationships}Relationship",
                          {"Id": f"rIdFont{i}", "Type": R + "/font", "Target": target})
            parts["ppt/" + target] = fonts[name]
        parts["ppt/presentation.xml"] = ET.tostring(root)
        parts["ppt/_rels/presentation.xml.rels"] = ET.tostring(rels)
        parts["[Content_Types].xml"] = ET.tostring(types)
        candidate = self.brand / "embedded.potx"
        candidate.write_bytes(canonical_zip(parts))
        return candidate, base, model, fonts, parts

    def test_embedding_requires_real_valid_payloads(self):
        candidate, base, model, fonts, parts = self.embedded_fixture()
        validate_powerpoint_copy(candidate, base, model, fonts)
        parts["ppt/fonts/font0.fntdata"] = b"not a font"
        candidate.write_bytes(canonical_zip(parts))
        with self.assertRaisesRegex(ValueError, "illisibles"):
            validate_powerpoint_copy(candidate, base, model, fonts)

    def test_stale_embedded_copy_rejected_after_typography_change(self):
        candidate, base, model, fonts, parts = self.embedded_fixture()
        path = self.brand / "DESIGN.md"
        path.write_text(path.read_text().replace('fontSize: "3rem"', 'fontSize: "4rem"'))
        current = expected_exports(self.brand)["marque-fictive.potx"]
        with self.assertRaisesRegex(ValueError, "désynchronisée"):
            validate_powerpoint_copy(candidate, current, model, fonts)


if __name__ == "__main__":
    unittest.main()
