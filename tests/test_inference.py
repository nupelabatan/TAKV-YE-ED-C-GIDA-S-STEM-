import sys
import unittest
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from graph_builder import build_graph
from inference_engine import analyze_interaction


class TestInferenceEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.graph = build_graph()

    def analyze(self, supplement, food, context=None):
        return analyze_interaction(
            self.graph,
            supplement,
            food,
            context
        )

    def find_rule(self, result, rule_id):

        matches = [
            item for item in result["results"]
            if item["rule_id"] == rule_id
        ]

        self.assertTrue(
            matches,
            f"{rule_id} kurali bulunamadi."
        )

        return matches[0]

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

    # TEST 1: Olumlu etkilesim
    def test_01_positive_interaction(self):

        result = self.analyze(
            "Demir",
            "Portakal",
            self.iron_context()
        )

        rule = self.find_rule(result, "R001")

        self.assertEqual(
            rule["status"],
            "research_candidate"
        )

        self.assertEqual(
            rule["interaction_type"],
            "positive"
        )

    # TEST 2: Potansiyel olumsuz etkilesim
    def test_02_negative_interaction(self):

        result = self.analyze(
            "Demir",
            "Tam yağlı süt",
            {
                "iron_form": "heme_or_non_heme",
                "consumption": "together"
            }
        )

        rule = self.find_rule(result, "R004")

        self.assertEqual(
            rule["status"],
            "research_candidate"
        )

        self.assertEqual(
            rule["interaction_type"],
            "potential_negative"
        )

    # TEST 3: D vitamini ve besinsel yag
    def test_03_vitamin_d_interaction(self):

        result = self.analyze(
            "D Vitamini",
            "Zeytinyağı",
            {
                "vitamin_form": "D2_or_D3",
                "consumption": "together"
            }
        )

        rule = self.find_rule(result, "R005")

        self.assertEqual(
            rule["status"],
            "research_candidate"
        )

    # TEST 4: Eksik bilgi
    def test_04_missing_information(self):

        result = self.analyze(
            "Demir",
            "Portakal",
            {}
        )

        rule = self.find_rule(result, "R001")

        self.assertEqual(
            rule["status"],
            "insufficient_information"
        )

    # TEST 5: Bilinmeyen takviye
    def test_05_unknown_supplement(self):

        result = self.analyze(
            "Bilinmeyen Takviye",
            "Portakal"
        )

        self.assertEqual(
            result["status"],
            "unknown_supplement"
        )

    # TEST 6: Bilinmeyen besin
    def test_06_unknown_food(self):

        result = self.analyze(
            "Demir",
            "Bilinmeyen Besin"
        )

        self.assertEqual(
            result["status"],
            "unknown_food"
        )

    # TEST 7: Uygun olmayan kosul
    def test_07_mismatched_condition(self):

        result = self.analyze(
            "Demir",
            "Portakal",
            {
                "iron_form": "heme",
                "consumption": "together"
            }
        )

        self.assertFalse(any(
            r["rule_id"] == "R001"
            for r in result["results"]
        ))

    # TEST 8: Klinik kullanim guvenligi
    def test_08_clinical_safety(self):

        result = self.analyze(
            "Demir",
            "Portakal",
            self.iron_context()
        )

        self.assertTrue(result["results"])

        for item in result["results"]:

            self.assertFalse(
                item["clinical_use_allowed"]
            )

            self.assertFalse(
                item["expert_reviewed"]
            )

    # TEST 9: Literatur tabanli cikarim
    def test_09_literature_interaction(self):

        result = self.analyze(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        rule = self.find_rule(result, "R003")

        self.assertEqual(
            rule["data_origin"],
            "scientific_literature"
        )

        self.assertEqual(
            rule["status"],
            "qualitative_research_candidate"
        )

        self.assertEqual(
            rule["interaction_type"],
            "negative"
        )

    # TEST 10: Bilinmeyen bilesen miktari
    def test_10_unknown_component_amount(self):

        result = self.analyze(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        rule = self.find_rule(result, "R003")

        self.assertFalse(rule["amount_known"])

        self.assertIsNone(
            rule["component_amount"]
        )

        self.assertIsNone(
            rule["component_unit"]
        )

        self.assertIsNone(
            rule["reference_amount_g"]
        )

    # TEST 11: USDA miktar bilgisi
    def test_11_known_component_amount(self):

        result = self.analyze(
            "Demir",
            "Portakal",
            self.iron_context()
        )

        rule = self.find_rule(result, "R001")

        self.assertTrue(rule["amount_known"])

        self.assertAlmostEqual(
            rule["component_amount"],
            53.2
        )

        self.assertEqual(
            rule["component_unit"],
            "MG"
        )

        self.assertEqual(
            rule["reference_amount_g"],
            100
        )

    # TEST 12: Eksik kosullarin tespiti
    def test_12_missing_conditions(self):

        result = self.analyze(
            "Demir",
            "Demlenmiş kahve",
            {}
        )

        rule = self.find_rule(result, "R003")

        self.assertEqual(
            rule["status"],
            "insufficient_information"
        )

        self.assertEqual(
            set(rule["missing_conditions"]),
            {
                "iron_form",
                "consumption",
                "component_scope"
            }
        )

    # TEST 13: None degerinin eksik kabul edilmesi
    def test_13_null_condition(self):

        result = self.analyze(
            "Demir",
            "Portakal",
            {
                "iron_form": None,
                "consumption": "together"
            }
        )

        rule = self.find_rule(result, "R001")

        self.assertEqual(
            rule["status"],
            "insufficient_information"
        )

        self.assertIn(
            "iron_form",
            rule["missing_conditions"]
        )

    # TEST 14: Hem disi demir alternatif kosulu
    def test_14_non_heme_alternative(self):

        result = self.analyze(
            "Demir",
            "Tam yağlı süt",
            self.iron_context()
        )

        rule = self.find_rule(result, "R004")

        self.assertEqual(
            rule["status"],
            "research_candidate"
        )

    # TEST 15: Hem demir alternatif kosulu
    def test_15_heme_alternative(self):

        result = self.analyze(
            "Demir",
            "Tam yağlı süt",
            {
                "iron_form": "heme",
                "consumption": "together"
            }
        )

        rule = self.find_rule(result, "R004")

        self.assertEqual(
            rule["status"],
            "research_candidate"
        )

    # TEST 16: D2 vitamini formu
    def test_16_vitamin_d2(self):

        result = self.analyze(
            "D Vitamini",
            "Zeytinyağı",
            {
                "vitamin_form": "D2",
                "consumption": "together"
            }
        )

        rule = self.find_rule(result, "R005")

        self.assertEqual(
            rule["status"],
            "research_candidate"
        )

    # TEST 17: D3 vitamini formu
    def test_17_vitamin_d3(self):

        result = self.analyze(
            "D Vitamini",
            "Zeytinyağı",
            {
                "vitamin_form": "D3",
                "consumption": "together"
            }
        )

        rule = self.find_rule(result, "R005")

        self.assertEqual(
            rule["status"],
            "research_candidate"
        )

    # TEST 18: Coklu etkilesim tespiti
    def test_18_multiple_interactions(self):

        result = self.analyze(
            "Demir",
            "Portakal",
            self.iron_context()
        )

        rule_ids = {
            item["rule_id"]
            for item in result["results"]
        }

        self.assertIn("R001", rule_ids)
        self.assertIn("R004", rule_ids)

        positive = self.find_rule(result, "R001")
        negative = self.find_rule(result, "R004")

        self.assertEqual(
            positive["interaction_type"],
            "positive"
        )

        self.assertEqual(
            negative["interaction_type"],
            "potential_negative"
        )

    # TEST 19: Cikarim zincirinin dogrulugu
    def test_19_inference_path(self):

        result = self.analyze(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        rule = self.find_rule(result, "R003")

        self.assertEqual(
            rule["inference_path"],
            [
                "Demlenmiş siyah çay",
                "Polifenol",
                "Demir"
            ]
        )

    # TEST 20: Iki asamali kaynak takibi
    def test_20_source_provenance(self):

        result = self.analyze(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        rule = self.find_rule(result, "R003")

        self.assertTrue(
            rule["source"]["url"].startswith("https://")
        )

        self.assertIsInstance(
            rule["food_source"],
            dict
        )

        self.assertTrue(
            rule["food_source"]["url"].startswith(
                "https://"
            )
        )

        self.assertEqual(
            rule["food_relation_id"],
            "FCR001"
        )

    # TEST 21: Belirsizlik ve sinirlamalar
    def test_21_uncertainty_management(self):

        result = self.analyze(
            "Demir",
            "Demlenmiş siyah çay",
            self.tea_context()
        )

        rule = self.find_rule(result, "R003")

        self.assertTrue(rule["uncertainties"])
        self.assertTrue(rule["limitations"])
        self.assertTrue(rule["food_limitations"])

        self.assertTrue(any(
            "miktari bilinmiyor" in item
            for item in rule["uncertainties"]
        ))

        self.assertFalse(
            rule["food_expert_reviewed"]
        )

    # TEST 22: Fizyolojik iliskinin filtrelenmesi
    def test_22_physiological_rule_filter(self):

        graph = self.graph.copy()

        graph.add_edge(
            "food:171890",
            "component:Mide Asidi",
            relation="contains",
            amount_known=False
        )

        result = analyze_interaction(
            graph,
            "B12 Vitamini",
            "Demlenmiş kahve",
            {
                "vitamin_source": "food",
                "vitamin_form": "protein_bound",
                "relationship_type": "physiological"
            }
        )

        self.assertFalse(any(
            r["rule_id"] == "R010"
            for r in result["results"]
        ))

    # TEST 23: Besinsel kalsiyum kurali filtresi
    def test_23_dietary_calcium_filter(self):

        result = self.analyze(
            "Kalsiyum",
            "Çiğ ıspanak",
            {
                "calcium_source": "dietary",
                "consumption": "together"
            }
        )

        self.assertFalse(any(
            r["rule_id"] == "R008"
            for r in result["results"]
        ))

    # TEST 24: Nicel tahmin guvenligi
    def test_24_quantitative_prediction_safety(self):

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
            )
        ]

        for supplement, food, context in scenarios:

            with self.subTest(food=food):

                result = self.analyze(
                    supplement,
                    food,
                    context
                )

                self.assertTrue(result["results"])

                for item in result["results"]:

                    self.assertFalse(
                        item["quantitative_prediction_allowed"]
                    )

                    self.assertFalse(
                        item["clinical_use_allowed"]
                    )

    # TEST 25: Desteklenen kural bulunamamasi
    def test_25_no_supported_rule(self):

        result = self.analyze(
            "Magnezyum",
            "Portakal",
            {}
        )

        self.assertEqual(
            result["status"],
            "no_supported_rule_found"
        )

        self.assertEqual(
            result["results"],
            []
        )

        self.assertIn(
            "etkilesim olmadigini kanitlamaz",
            result["safety_notice"]
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)