from graph_builder import build_graph


# Alternatif kosul degerleri
CONDITION_ALTERNATIVES = {
    "heme_or_non_heme": {
        "heme",
        "non_heme",
        "heme_or_non_heme"
    },
    "D2_or_D3": {
        "D2",
        "D3",
        "D2_or_D3"
    }
}


def evaluate_conditions(conditions, context):

    missing_conditions = []
    mismatched_conditions = []

    for key, expected in conditions.items():

        if key not in context or context[key] is None:

            missing_conditions.append(key)
            continue

        actual = context[key]

        if (
            isinstance(expected, str)
            and expected in CONDITION_ALTERNATIVES
        ):

            if actual not in CONDITION_ALTERNATIVES[expected]:
                mismatched_conditions.append(key)

        elif actual != expected:

            mismatched_conditions.append(key)

    return missing_conditions, mismatched_conditions


def analyze_interaction(
    graph,
    supplement,
    food_name,
    context=None
):

    context = context or {}
    results = []

    # Takviye kontrolu
    if (
        supplement not in graph
        or graph.nodes[supplement].get("node_type")
        != "supplement"
    ):

        return {
            "status": "unknown_supplement",
            "results": []
        }

    # Besin kontrolu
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

    # Bilgi grafiginde cikarim yollarini ara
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

                # Kaynagi dogrulanmamis kurallari kullanma
                if rule.get("source_pending"):
                    continue

                conditions = rule.get("condition", {})

                # Fizyolojik iliskileri tuketim
                # etkilesimi olarak kullanma
                if (
                    conditions.get("relationship_type")
                    == "physiological"
                ):
                    continue

                # Besinsel kalsiyumla ilgili kurallari
                # takviyelere dogrudan genelleme
                if conditions.get("calcium_source") == "dietary":
                    continue

                # Takviye kaynakli cinko kurallarini
                # normal besinlere uygulama
                if conditions.get("zinc_source") == "supplement":
                    continue

                # Kosullari degerlendir
                missing_conditions, mismatched_conditions = (
                    evaluate_conditions(
                        conditions,
                        context
                    )
                )

                if mismatched_conditions:
                    continue

                component_name = graph.nodes[
                    component
                ].get("name", component)

                amount_known = food_edge.get(
                    "amount_known",
                    food_edge.get("amount") is not None
                )

                data_origin = food_edge.get(
                    "data_origin",
                    "unknown"
                )

                uncertainties = []

                # Eksik kosullari belirle
                if missing_conditions:

                    uncertainties.append(
                        "Etkilesim kosullari tam olarak bilinmiyor."
                    )

                # Miktar belirsizligini belirle
                if not amount_known:

                    uncertainties.append(
                        "Besin bileseninin miktari bilinmiyor."
                    )

                # Literatur kaynakli iliskileri belirt
                if data_origin == "scientific_literature":

                    uncertainties.append(
                        "Besin-bilesen iliskisi literatur "
                        "bilgisine dayanmaktadir."
                    )

                # Besin grubu duzeyindeki kanit
                if (
                    food_edge.get("evidence_type")
                    == "food_category_reference"
                ):

                    uncertainties.append(
                        "Kanit besin grubu duzeyindedir. "
                        "Secilen besine ozgu olcum bulunmamaktadir."
                    )

                # Uzman degerlendirmesi
                rule_expert_reviewed = rule.get(
                    "expert_reviewed", False
                )

                food_expert_reviewed = food_edge.get(
                    "expert_reviewed"
                )

                if not rule_expert_reviewed:

                    uncertainties.append(
                        "Etkilesim kurali uzman tarafindan "
                        "degerlendirilmemistir."
                    )

                if (
                    data_origin == "scientific_literature"
                    and food_expert_reviewed is not True
                ):

                    uncertainties.append(
                        "Besin-bilesen iliskisi uzman "
                        "tarafindan degerlendirilmemistir."
                    )

                # Cikarim sonucunun durumunu belirle
                if missing_conditions:

                    status = "insufficient_information"

                elif not amount_known:

                    status = "qualitative_research_candidate"

                else:

                    status = "research_candidate"

                # Sonucu olustur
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

                    "reference_amount_g": food_edge.get(
                        "reference_amount_g"
                    ),

                    "amount_known": amount_known,

                    "data_origin": data_origin,

                    "food_relation_id": food_edge.get(
                        "relation_id"
                    ),

                    "food_evidence_type": food_edge.get(
                        "evidence_type"
                    ),

                    "rule_evidence_type": rule.get(
                        "evidence_type"
                    ),

                    "missing_conditions": missing_conditions,

                    "explanation": rule["mechanism"],

                    "user_message": rule.get(
                        "user_message"
                    ),

                    "limitations": rule["limitations"],

                    "food_limitations": food_edge.get(
                        "limitations"
                    ),

                    "uncertainties": uncertainties,

                    "source": rule["source"],

                    "food_source": food_edge.get(
                        "source"
                    ),

                    "expert_reviewed": rule_expert_reviewed,

                    "food_expert_reviewed": (
                        food_expert_reviewed
                    ),

                    "quantitative_prediction_allowed": False,

                    "clinical_use_allowed": False
                })

    return {

        "status": (
            "research_results_found"
            if results
            else "no_supported_rule_found"
        ),

        "results": results,

        "safety_notice": (
            "Bu sistem bir arastirma prototipidir. "
            "Tibbi veya klinik karar amaciyla kullanilamaz. "
            "Kural bulunmamasi etkilesim olmadigini kanitlamaz."
        )
    }


def print_analysis(analysis):

    print("\n" + "=" * 50)
    print("SEMBOLIK YAPAY ZEKA ANALIZI")
    print("=" * 50)

    print("Analiz durumu:", analysis["status"])
    print("Bulunan kural:", len(analysis["results"]))

    for result in analysis["results"]:

        print("\n" + "-" * 50)

        print("Kural:", result["rule_id"])
        print("Durum:", result["status"])

        print(
            "Cikarim zinciri:",
            " -> ".join(result["inference_path"])
        )

        print(
            "Etkilesim:",
            result["interaction_type"]
        )

        print(
            "Aciklama:",
            result["explanation"]
        )

        print(
            "Veri kokeni:",
            result["data_origin"]
        )

        if result["amount_known"]:

            print(
                "Bilesen miktari:",
                result["component_amount"],
                result["component_unit"]
            )

            print(
                "Referans gramaj:",
                result["reference_amount_g"]
            )

        else:

            print("Bilesen miktari: BILINMIYOR")

        print(
            "Etkilesim kaynagi:",
            result["source"]["url"]
        )

        food_source = result["food_source"]

        if isinstance(food_source, dict):

            print(
                "Besin-bilesen kaynagi:",
                food_source.get("url")
            )

        else:

            print(
                "Besin-bilesen kaynagi:",
                food_source
            )

        print(
            "Eksik kosullar:",
            result["missing_conditions"]
        )

        print(
            "Kural sinirlamalari:",
            result["limitations"]
        )

        if result["food_limitations"]:

            print(
                "Besin verisi sinirlamalari:",
                result["food_limitations"]
            )

        print("\nBELIRSIZLIKLER:")

        for uncertainty in result["uncertainties"]:

            print("-", uncertainty)

        print(
            "\nUzman onayi:",
            result["expert_reviewed"]
        )

        print(
            "Nicel tahmin:",
            result["quantitative_prediction_allowed"]
        )

        print(
            "Klinik kullanim:",
            result["clinical_use_allowed"]
        )

    print(
        "\nGuvenlik notu:",
        analysis.get("safety_notice", "")
    )


if __name__ == "__main__":

    graph = build_graph()

    # Senaryo 1: USDA tabanli cikarim

    print("\nSENARYO 1: DEMIR - PORTAKAL")

    analysis_1 = analyze_interaction(
        graph,
        supplement="Demir",
        food_name="Portakal",
        context={
            "iron_form": "non_heme",
            "consumption": "together"
        }
    )

    print_analysis(analysis_1)

    # Senaryo 2: Literatur tabanli cikarim

    print("\nSENARYO 2: DEMIR - SIYAH CAY")

    analysis_2 = analyze_interaction(
        graph,
        supplement="Demir",
        food_name="Demlenmiş siyah çay",
        context={
            "iron_form": "non_heme",
            "consumption": "together",
            "component_scope": "certain_polyphenols"
        }
    )

    print_analysis(analysis_2)

    # Senaryo 3: Eksik bilgiyle cikarim

    print("\nSENARYO 3: EKSIK BILGI")

    analysis_3 = analyze_interaction(
        graph,
        supplement="Demir",
        food_name="Demlenmiş kahve",
        context={}
    )

    print_analysis(analysis_3)