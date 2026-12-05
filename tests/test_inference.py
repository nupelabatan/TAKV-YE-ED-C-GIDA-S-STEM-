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

    # TEST 1: Olumlu etkilesim
    def test_01_positive_interaction(self):

        result = analyze_interaction(
            self.graph,
            "Demir",
            "Portakal",
            {
                "iron_form": "non_heme",
                "consumption": "together"
            }
        )

        self.assertTrue(any(
            r["rule_id"] == "R001"
            and r["status"] == "research_candidate"
            and r["interaction_type"] == "positive"
            for r in result["results"]
        ))

    # TEST 2: Potansiyel olumsuz etkilesim
    def test_02_negative_interaction(self):

        result = analyze_interaction(
            self.graph,
            "Demir",
            "Tam yağlı süt",
            {
                "iron_form": "heme_or_non_heme",
                "consumption": "together"
            }
        )

        self.assertTrue(any(
            r["rule_id"] == "R004"
            and r["status"] == "research_candidate"
            and r["interaction_type"] == "potential_negative"
            for r in result["results"]
        ))

    # TEST 3: D vitamini ve besinsel yag
    def test_03_vitamin_d_interaction(self):

        result = analyze_interaction(
            self.graph,
            "D Vitamini",
            "Zeytinyağı",
            {
                "vitamin_form": "D2_or_D3",
                "consumption": "together"
            }
        )

        self.assertTrue(any(
            r["rule_id"] == "R005"
            and r["status"] == "research_candidate"
            for r in result["results"]
        ))

    # TEST 4: Eksik bilgi
    def test_04_missing_information(self):

        result = analyze_interaction(
            self.graph,
            "Demir",
            "Portakal",
            {}
        )

        self.assertTrue(any(
            r["rule_id"] == "R001"
            and r["status"] == "insufficient_information"
            for r in result["results"]
        ))

    # TEST 5: Bilinmeyen takviye
    def test_05_unknown_supplement(self):

        result = analyze_interaction(
            self.graph,
            "Bilinmeyen Takviye",
            "Portakal"
        )

        self.assertEqual(
            result["status"],
            "unknown_supplement"
        )

    # TEST 6: Bilinmeyen besin
    def test_06_unknown_food(self):

        result = analyze_interaction(
            self.graph,
            "Demir",
            "Bilinmeyen Besin"
        )

        self.assertEqual(
            result["status"],
            "unknown_food"
        )

    # TEST 7: Uygun olmayan kosul
    def test_07_mismatched_condition(self):

        result = analyze_interaction(
            self.graph,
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

        result = analyze_interaction(
            self.graph,
            "Demir",
            "Portakal",
            {
                "iron_form": "non_heme",
                "consumption": "together"
            }
        )

        self.assertTrue(result["results"])

        for item in result["results"]:
            self.assertFalse(
                item["clinical_use_allowed"]
            )
            self.assertFalse(
                item["expert_reviewed"]
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)