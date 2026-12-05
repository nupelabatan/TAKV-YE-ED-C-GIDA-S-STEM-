from graph_builder import build_graph


def analyze_interaction(
    graph,
    supplement,
    food_name,
    context=None
):

    context = context or {}
    results = []

    if supplement not in graph:
        return {
            "status": "unknown_supplement",
            "results": []
        }

    food_nodes = [
        node
        for node, data in graph.nodes(data=True)
        if data.get("node_type") == "food"
        and data.get("name") == food_name
    ]

    if not food_nodes:
        return {
            "status": "unknown_food",
            "results": []
        }

    for food_id in food_nodes:

        for _, component, food_edge in graph.out_edges(
            food_id, data=True
        ):

            if food_edge.get("relation") != "contains":
                continue

            if not graph.has_edge(component, supplement):
                continue

            interactions = graph.get_edge_data(
                component, supplement
            )

            for _, rule in interactions.items():

                if "rule_id" not in rule:
                    continue

                if rule.get("source_pending"):
                    continue

                conditions = rule.get("condition", {})

                missing_conditions = []
                mismatched_conditions = []

                for key, expected in conditions.items():

                    if key not in context:
                        missing_conditions.append(key)

                    elif context[key] != expected:
                        mismatched_conditions.append(key)

                if mismatched_conditions:
                    continue

                if missing_conditions:
                    status = "insufficient_information"
                else:
                    status = "research_candidate"

                component_name = graph.nodes[
                    component
                ].get("name", component)

                results.append({
                    "rule_id": rule["rule_id"],
                    "supplement": supplement,
                    "food": food_name,
                    "component": component_name,
                    "interaction_type": rule[
                        "interaction_type"
                    ],
                    "status": status,
                    "inference_path": [
                        food_name,
                        component_name,
                        supplement
                    ],
                    "component_amount": food_edge.get(
                        "amount"
                    ),
                    "component_unit": food_edge.get(
                        "unit"
                    ),
                    "reference_amount_g": 100,
                    "missing_conditions": missing_conditions,
                    "explanation": rule["mechanism"],
                    "limitations": rule["limitations"],
                    "source": rule["source"],
                    "expert_reviewed": rule[
                        "expert_reviewed"
                    ],
                    "clinical_use_allowed": False
                })

    return {
        "status": (
            "research_results_found"
            if results
            else "no_supported_rule_found"
        ),
        "results": results
    }


if __name__ == "__main__":

    graph = build_graph()

    analysis = analyze_interaction(
        graph,
        supplement="Demir",
        food_name="Portakal",
        context={
            "iron_form": "non_heme",
            "consumption": "together"
        }
    )

    print("\nSEMBOLIK YAPAY ZEKA ANALIZI")
    print("=" * 45)

    print("Analiz durumu:", analysis["status"])
    print("Bulunan kural:", len(analysis["results"]))

    for result in analysis["results"]:

        print("\nKural:", result["rule_id"])
        print("Durum:", result["status"])

        print(
            "Cikarim zinciri:",
            " -> ".join(result["inference_path"])
        )

        print("Etkilesim:", result["interaction_type"])
        print("Aciklama:", result["explanation"])
        print("Sinirlamalar:", result["limitations"])
        print("Kaynak:", result["source"]["url"])
        print("Eksik kosullar:", result["missing_conditions"])
        print("Uzman onayi:", result["expert_reviewed"])
        print("Klinik kullanim:", result["clinical_use_allowed"])