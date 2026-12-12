import json
import pandas as pd
import networkx as nx

from data_loader import DATA_DIR
from rule_validator import validate_rules
from food_component_validator import (
    validate_food_component_relations
)


def build_graph():

    # Etkilesim kurallarini dogrula
    if not validate_rules():
        raise ValueError(
            "Etkilesim kurallarinda hata var."
        )

    # Besin-bilesen iliskilerini dogrula
    if not validate_food_component_relations():
        raise ValueError(
            "Besin-bilesen iliskilerinde hata var."
        )

    graph = nx.MultiDiGraph()

    # Veri setlerini yukle
    foods = pd.read_csv(
        DATA_DIR / "clean_food_dataset.csv"
    )

    supplements = pd.read_csv(
        DATA_DIR / "clean_supplement_dataset.csv"
    )

    with open(
        DATA_DIR / "interaction_rules.json",
        encoding="utf-8"
    ) as file:
        rules = json.load(file)

    with open(
        DATA_DIR / "food_component_relations.json",
        encoding="utf-8"
    ) as file:
        food_component_relations = json.load(file)

    # 1. Takviye dugumleri

    for _, row in supplements.iterrows():

        graph.add_node(
            row["supplement_name_tr"],
            node_type="supplement",
            idisk_id=row["iDISK_ID"],
            scientific_name=row["Name"],
            source="iDISK 2.0"
        )

    # 2. USDA besin ve besin ogesi dugumleri

    for _, row in foods.iterrows():

        food_name = row["food_name_tr"]
        nutrient_name = row["nutrient_name_tr"]

        if nutrient_name == "Toplam Yağ":
            nutrient_name = "Besinsel Yağ"

        food_id = f"food:{row['fdc_id']}"
        nutrient_id = f"component:{nutrient_name}"

        graph.add_node(
            food_id,
            name=food_name,
            node_type="food",
            fdc_id=row["fdc_id"],
            source=row["source"]
        )

        graph.add_node(
            nutrient_id,
            name=nutrient_name,
            node_type="component"
        )

        if pd.notna(row["amount"]) and row["amount"] > 0:

            graph.add_edge(
                food_id,
                nutrient_id,
                relation="contains",
                amount=float(row["amount"]),
                unit=row["unit_name"],
                reference_amount_g=100,
                source=row["source"],
                data_origin="USDA",
                amount_known=True,
                evidence_type="food_composition_data"
            )

    # 3. Literatur tabanli besin-bilesen iliskileri

    for item in food_component_relations:

        food_id = f"food:{item['fdc_id']}"
        component_id = f"component:{item['component']}"

        if food_id not in graph:

            raise ValueError(
                f"Besin dugumu bulunamadi: {food_id}"
            )

        graph.add_node(
            component_id,
            name=item["component"],
            node_type="component"
        )

        graph.add_edge(
            food_id,
            component_id,
            key=item["relation_id"],
            relation="contains",
            relation_id=item["relation_id"],
            presence=item["presence"],
            amount=None,
            unit=None,
            reference_amount_g=None,
            amount_known=False,
            data_origin="scientific_literature",
            evidence_type=item["evidence_type"],
            source=item["source"],
            limitations=item["limitations"],
            expert_reviewed=item["expert_reviewed"],
            clinical_use_allowed=False
        )

    # 4. Bilimsel etkilesim kurallari

    for rule in rules:

        component = rule["interacting_component"]
        component_id = f"component:{component}"
        supplement = rule["supplement"]

        graph.add_node(
            component_id,
            name=component,
            node_type="component"
        )

        source_pending = (
            not rule["source"].get("access_date")
            or "pending_verification" in
            rule["evidence_type"]
        )

        graph.add_edge(
            component_id,
            supplement,
            key=rule["rule_id"],
            relation=rule["effect"],
            rule_id=rule["rule_id"],
            interaction_type=rule["interaction_type"],
            condition=rule["condition"],
            mechanism=rule["mechanism"],
            evidence_type=rule["evidence_type"],
            source=rule["source"],
            user_message=rule["user_message"],
            limitations=rule["limitations"],
            source_pending=source_pending,
            expert_reviewed=rule["expert_reviewed"],
            clinical_use_allowed=False
        )

    return graph


if __name__ == "__main__":

    graph = build_graph()

    print("\n" + "=" * 50)
    print("GENISLETILMIS BILGI GRAFIGI RAPORU")
    print("=" * 50)

    print(
        "Toplam dugum:",
        graph.number_of_nodes()
    )

    print(
        "Toplam baglanti:",
        graph.number_of_edges()
    )

    # Dugum turlerinin dagilimi

    for node_type in [
        "food",
        "supplement",
        "component"
    ]:

        count = sum(
            1 for _, data in graph.nodes(data=True)
            if data.get("node_type") == node_type
        )

        print(f"{node_type}: {count}")

    # Bilimsel etkilesim kurallari

    rule_count = sum(
        1 for _, _, data in graph.edges(data=True)
        if "rule_id" in data
    )

    # USDA tabanli baglantilar

    usda_count = sum(
        1 for _, _, data in graph.edges(data=True)
        if data.get("data_origin") == "USDA"
    )

    # Literatur tabanli baglantilar

    literature_count = sum(
        1 for _, _, data in graph.edges(data=True)
        if data.get("data_origin") == "scientific_literature"
    )

    # Miktari bilinmeyen baglantilar

    unknown_amount_count = sum(
        1 for _, _, data in graph.edges(data=True)
        if data.get("amount_known") is False
    )

    print("\nBAGLANTI DAGILIMI")
    print("-" * 50)

    print(
        "USDA tabanli besin-bilesen baglantisi:",
        usda_count
    )

    print(
        "Literatur tabanli besin-bilesen baglantisi:",
        literature_count
    )

    print(
        "Bilimsel etkilesim baglantisi:",
        rule_count
    )

    print(
        "Miktari bilinmeyen baglanti:",
        unknown_amount_count
    )

    # Yeni eklenen iliskileri goster

    print("\nYENI EKLENEN ILISKILER")
    print("-" * 50)

    for source, target, data in graph.edges(data=True):

        if data.get("data_origin") == "scientific_literature":

            food_name = graph.nodes[source]["name"]
            component_name = graph.nodes[target]["name"]

            print(
                f"{data['relation_id']}: "
                f"{food_name} -> {component_name}"
            )

    print("\nSONUC: Bilgi grafigi olusturuldu.")