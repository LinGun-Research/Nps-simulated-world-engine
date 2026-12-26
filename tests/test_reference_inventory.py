"""Check the published inventory without importing or running the REV02 candidate."""
import ast
import csv
import hashlib
import json
import unittest
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

# Counts alone cannot detect swapping two six-row tables or two seven-row tables.
POINTERS = {
    "mean_moon_angle_vectors": "/wp04/moon_mean_j2000_days_degrees",
    "mean_noon_meridian_vectors": "/wp04/geo_greenwich_mean_UT_hour_longitude_positive_east",
    "seven_heng_rational_vectors": "/wp04/geo_qiheng_li_rational",
    "jie_axes": "/wp05/jie_axes",
    "excluded_zhongqi_vectors": "/wp05/zhongqi_negative_tests",
    "supplied_term_instants": "/wp05/m01_jie",
    "supplied_boundary_pillars": "/wp05/m01_pillars",
    "synthetic_cross_year_terms": "/wp05/synthetic_cross_year_jie",
    "synthetic_selection_vectors": "/wp05/synthetic_select",
    "solar_clock_vectors": "/wp05/solar_clock",
    "edition_comparison_rows": "/wp06/rows",
    "negative_vectors": "/wp06/negatives",
    "cyclic_shift_vectors": "/wp06/cyclic_shifts",
}


class ReferenceInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inventory = json.loads((DOCS / "reference-inventory.json").read_bytes())
        cls.groups = cls.inventory["groups"]
        cls.vectors = json.loads((ROOT / cls.inventory["source"]).read_bytes())

    def test_release_files_and_provenance(self):
        inv = self.inventory
        manifest = json.loads((ROOT / "SOURCE_MANIFEST.json").read_bytes())
        released = {r["file"]: r["staged_sha256"] for r in manifest
                    if r["file"].startswith("calendrical/")}
        recorded = {inv["source"]: inv["source_sha256"]}
        for role in ("candidate", "suite"):
            recorded[inv[role]["file"]] = inv[role]["sha256"]
        self.assertEqual(recorded, released)
        for path, digest in recorded.items():
            with self.subTest(path=path):
                self.assertEqual(hashlib.sha256((ROOT / path).read_bytes()).hexdigest(), digest)
        self.assertEqual(inv["identity"], self.vectors["identity"])
        self.assertEqual(inv["provenance"], self.vectors["provenance"])
        self.assertEqual({k: v["pins"] for k, v in self.groups.items() if "pins" in v}, {
            "supplied_term_instants": ["M01"],
            "edition_comparison_rows": ["L1", "L2"],
        })
        self.assertEqual(self.groups["edition_comparison_rows"]["editions"], {
            "L1": "ZAO_MING_L4647", "L2": "MING_LI_L65_183",
        })

    def test_group_locations_and_counts(self):
        self.assertEqual({k: v["pointer"] for k, v in self.groups.items()}, POINTERS)
        counts = defaultdict(dict)
        for name, pointer in POINTERS.items():
            _, section, key = pointer.split("/")
            rows = self.vectors[section][key]
            self.assertIsInstance(rows, list, pointer)
            counts[section][name] = len(rows)
        self.assertEqual(self.inventory["counts"], dict(counts))

    def test_direct_consumers_match_suite_and_catalog(self):
        suite = self.inventory["suite"]["file"]
        with (DOCS / "case-catalog.csv").open(encoding="utf-8", newline="") as stream:
            catalog = {r["id"] for r in csv.DictReader(stream)
                       if r["suite"] == "calendrical" and r["source"] == suite}

        # The frozen runner binds p4, p5 and p6 to these three fixture sections.
        sections = {"p4": "wp04", "p5": "wp05", "p6": "wp06"}
        consumers = defaultdict(set)
        tree = ast.parse((ROOT / suite).read_bytes())
        for method in ast.walk(tree):
            if not isinstance(method, ast.FunctionDef) or not method.name.startswith("test_"):
                continue
            for node in ast.walk(method):
                if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name):
                    section = sections.get(node.value.id)
                    if section:
                        key = ast.literal_eval(node.slice)
                        consumers[f"/{section}/{key}"].add(method.name)
        self.assertEqual(set(consumers), set(POINTERS.values()))
        for name, pointer in POINTERS.items():
            with self.subTest(group=name):
                self.assertCountEqual(self.groups[name]["tests"], consumers[pointer])
                self.assertFalse(consumers[pointer] - catalog)


if __name__ == "__main__":
    unittest.main()
