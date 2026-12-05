import json
import pandas as pd
import networkx as nx

from data_loader import DATA_DIR
from rule_validator import validate_rules


def build_graph():

    if not validate_rules():
        raise ValueError("Etkilesim kurallarinda hata var.")

    graph = nx.MultiDiGraph()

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

    # Takviye dugumleri

    for _, row in supplements.iterrows():

        graph.add_node(
            row["supplement_name_tr"],
            node_type="supplement",
            idisk_id=row["iDISK_ID"],
            scientific_name=row["Name"],
            source="iDISK 2.0"
        )

    # Besin ve besin ogesi dugumleri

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
                source=row["source"]
            )

    # Bilimsel etkilesim kurallari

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

    print("\nBILGI GRAFIGI RAPORU")
    print("=" * 45)

    print("Toplam dugum:", graph.number_of_nodes())
    print("Toplam baglanti:", graph.number_of_edges())

    for node_type in [
        "food", "supplement", "component"
    ]:

        count = sum(
            1 for _, data in graph.nodes(data=True)
            if data.get("node_type") == node_type
        )

        print(f"{node_type}: {count}")

    rule_count = sum(
        1 for _, _, data in graph.edges(data=True)
        if "rule_id" in data
    )

    print("Bilimsel etkilesim baglantisi:", rule_count)

    print("\nSONUC: Bilgi grafigi olusturuldu.")