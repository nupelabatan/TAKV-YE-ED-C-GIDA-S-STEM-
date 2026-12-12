import sys
import unittest
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from graph_builder import build_graph
from inference_engine import analyze_interaction
from conflict_resolution import resolve_interactions


class TestConflictResolution(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.graph = build_graph()

    def resolve(self, supplement, food, context=None):

        analysis = analyze_interaction(
            self.graph,
            supplement,
            food,
            context
        )

        return resolve_interactions(analysis)

    def iron_context(self):

        return {
            "iron_form": "non_heme",
            "consumption": "together"
        }

    def tea_context(self):

        return {
            "iron_form": "non_heme",
            "consumption": "together",
            "component_scope": "certain_polyphenols"
        }

    # TEST 1: Karsit etkilesimlerin tespiti
    def test_01_conflicting_interactions(self):

        result = self.resolve(
            "Demir",
            "Portakal",
            self.iron_context()
        )

        self.assertEqual(
            result["status"],
            "conflicting_interactions"
        )

        self.assertTrue(
            result["conflict_detected"]
        )

    # TEST 2: Olumlu etkilesim
    def test_02_positive_candidate(self):

        result = self.resolve(
            "D Vitamini",
            "Zeytinyağı",
            {
                "vitamin_form": "D3",
                "consumption": "together"
            }
        )

        self.assertEqual(
            result["status"],
            "positive_candidate"
        )

        self.assertFalse(
            result["conflict_detected"]
        )

    # TEST 3: Olumsuz etkilesim
    def test_03_negative_candidate(self):

        result = self.resolve(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        self.assertEqual(
            result["status"],
            "negative_candidate"
        )

        self.assertEqual(
            result["negative_count"],
            1
        )

    # TEST 4: Olasi olumsuz etkilesim
    def test_04_potential_negative_candidate(self):

        result = self.resolve(
            "Demir",
            "Tam yağlı süt",
            {
                "iron_form": "heme",
                "consumption": "together"
            }
        )

        self.assertEqual(
            result["status"],
            "potential_negative_candidate"
        )

        self.assertIn(
            "R004",
            result["potential_negative_rules"]
        )

    # TEST 5: Yetersiz bilgi
    def test_05_insufficient_information(self):

        result = self.resolve(
            "Demir",
            "Demlenmiş kahve",
            {}
        )

        self.assertEqual(
            result["status"],
            "insufficient_information"
        )

        self.assertEqual(
            result["insufficient_count"],
            2
        )

    # TEST 6: Desteklenen kural bulunamamasi
    def test_06_no_supported_rule(self):

        result = self.resolve(
            "Magnezyum",
            "Portakal",
            {}
        )

        self.assertEqual(
            result["status"],
            "no_supported_rule"
        )

        self.assertEqual(
            result["total_interactions"],
            0
        )

        self.assertIn(
            "etkilesim olmadigini kanitlamaz",
            result["message"]
        )

    # TEST 7: Bilinmeyen takviye
    def test_07_invalid_supplement(self):

        result = self.resolve(
            "Bilinmeyen Takviye",
            "Portakal"
        )

        self.assertEqual(
            result["status"],
            "invalid_input"
        )

        self.assertFalse(
            result["clinical_use_allowed"]
        )

    # TEST 8: Bilinmeyen besin
    def test_08_invalid_food(self):

        result = self.resolve(
            "Demir",
            "Bilinmeyen Besin"
        )

        self.assertEqual(
            result["status"],
            "invalid_input"
        )

    # TEST 9: Etkilesim sayilarinin dogrulugu
    def test_09_interaction_counts(self):

        result = self.resolve(
            "Demir",
            "Portakal",
            self.iron_context()
        )

        self.assertEqual(
            result["total_interactions"],
            2
        )

        self.assertEqual(
            result["positive_count"],
            1
        )

        self.assertEqual(
            result["potential_negative_count"],
            1
        )

        self.assertEqual(
            result["negative_count"],
            0
        )

        self.assertEqual(
            result["insufficient_count"],
            0
        )

    # TEST 10: Kural kimliklerinin korunmasi
    def test_10_rule_identifiers(self):

        result = self.resolve(
            "Demir",
            "Portakal",
            self.iron_context()
        )

        self.assertEqual(
            result["positive_rules"],
            ["R001"]
        )

        self.assertEqual(
            result["potential_negative_rules"],
            ["R004"]
        )

    # TEST 11: Eksik kosullarin birlestirilmesi
    def test_11_missing_conditions(self):

        result = self.resolve(
            "Demir",
            "Demlenmiş kahve",
            {}
        )

        self.assertEqual(
            set(result["missing_conditions"]),
            {
                "iron_form",
                "consumption",
                "component_scope"
            }
        )

        self.assertEqual(
            len(result["missing_conditions"]),
            3
        )

    # TEST 12: Belirsizliklerin korunmasi
    def test_12_uncertainty_preservation(self):

        result = self.resolve(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        self.assertTrue(
            result["uncertainties"]
        )

        self.assertTrue(any(
            "miktari bilinmiyor" in item
            for item in result["uncertainties"]
        ))

        self.assertTrue(any(
            "uzman" in item
            for item in result["uncertainties"]
        ))

    # TEST 13: Karsit etkiler ve eksik bilgi
    def test_13_conflict_with_missing_information(self):

        analysis = analyze_interaction(
            self.graph,
            "Demir",
            "Portakal",
            self.iron_context()
        )

        # Kontrollu sentetik test girdisi
        analysis["results"].append({
            "rule_id": "TEST_RULE",
            "status": "insufficient_information",
            "interaction_type": "negative",
            "missing_conditions": ["consumption"],
            "uncertainties": [
                "Test amacli eksik bilgi."
            ]
        })

        result = resolve_interactions(analysis)

        self.assertTrue(
            result["conflict_detected"]
        )

        self.assertEqual(
            result["status"],
            "conflicting_interactions"
        )

        self.assertEqual(
            result["insufficient_count"],
            1
        )

        self.assertIn(
            "consumption",
            result["missing_conditions"]
        )

        self.assertEqual(
            result["net_effect"],
            "undetermined"
        )

    # TEST 14: Bilimsel kaynaklarin korunmasi
    def test_14_source_preservation(self):

        result = self.resolve(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        details = result["interaction_details"]

        self.assertTrue(details)

        rule = next(
            (
                item for item in details
                if item["rule_id"] == "R003"
            ),
            None
        )

        self.assertIsNotNone(rule)

        self.assertTrue(
            rule["source"]["url"].startswith("https://")
        )

        self.assertTrue(
            rule["food_source"]["url"].startswith("https://")
        )

    # TEST 15: Genel guvenlik kisitlamalari
    def test_15_safety_constraints(self):

        scenarios = [

            (
                "Demir",
                "Portakal",
                self.iron_context()
            ),

            (
                "Demir",
                "Demlenmiş siyah çay",
                self.tea_context()
            ),

            (
                "Demir",
                "Demlenmiş kahve",
                {}
            ),

            (
                "D Vitamini",
                "Zeytinyağı",
                {
                    "vitamin_form": "D3",
                    "consumption": "together"
                }
            ),

            (
                "Magnezyum",
                "Portakal",
                {}
            ),

            (
                "Demir",
                "Tam yağlı süt",
                {
                    "iron_form": "heme",
                    "consumption": "together"
                }
            )
        ]

        for supplement, food, context in scenarios:

            with self.subTest(food=food):

                result = self.resolve(
                    supplement,
                    food,
                    context
                )

                self.assertFalse(
                    result["clinical_use_allowed"]
                )

                self.assertFalse(
                    result["quantitative_prediction_allowed"]
                )

                self.assertEqual(
                    result["net_effect"],
                    "undetermined"
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)