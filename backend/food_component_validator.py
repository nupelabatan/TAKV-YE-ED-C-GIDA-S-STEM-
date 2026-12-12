import json
from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

ALLOWED_COMPONENTS = {
    "Polifenol",
    "Fitat",
    "Oksalat"
}

REQUIRED_FIELDS = {
    "relation_id",
    "fdc_id",
    "food_name",
    "component",
    "relation",
    "presence",
    "amount",
    "unit",
    "evidence_type",
    "source",
    "limitations",
    "expert_reviewed"
}


def validate_food_component_relations():

    errors = []
    warnings = []

    # Veri setlerini yukle
    with open(
        DATA_DIR / "food_component_relations.json",
        "r",
        encoding="utf-8"
    ) as file:
        relations = json.load(file)

    food_dataset = pd.read_csv(
        DATA_DIR / "clean_food_dataset.csv",
        encoding="utf-8-sig"
    )

    # Besin kimliklerini ve isimlerini eslestir
    food_mapping = (
        food_dataset[["fdc_id", "food_name_tr"]]
        .drop_duplicates()
        .set_index("fdc_id")["food_name_tr"]
        .to_dict()
    )

    relation_ids = set()
    relation_pairs = set()

    valid_count = 0
    unknown_amount_count = 0
    expert_pending_count = 0
    source_pending_count = 0

    for item in relations:

        initial_error_count = len(errors)

        relation_id = item.get(
            "relation_id", "UNKNOWN"
        )

        # 1. Zorunlu alan kontrolu
        missing_fields = REQUIRED_FIELDS - set(item)

        if missing_fields:
            errors.append(
                f"{relation_id}: Eksik alanlar: "
                f"{sorted(missing_fields)}"
            )
            continue

        # 2. Benzersiz kimlik kontrolu
        if relation_id in relation_ids:
            errors.append(
                f"{relation_id}: Tekrarlanan iliski kimligi"
            )

        relation_ids.add(relation_id)

        # 3. USDA besin kimligi kontrolu
        fdc_id = item["fdc_id"]

        if fdc_id not in food_mapping:
            errors.append(
                f"{relation_id}: USDA besin kimligi bulunamadi"
            )

        elif food_mapping[fdc_id] != item["food_name"]:
            errors.append(
                f"{relation_id}: Besin ismi ve kimligi uyusmuyor"
            )

        # 4. Bilesen kontrolu
        component = item["component"]

        if component not in ALLOWED_COMPONENTS:
            errors.append(
                f"{relation_id}: Gecersiz bilesen"
            )

        # 5. Tekrarlanan iliski kontrolu
        pair = (fdc_id, component)

        if pair in relation_pairs:
            errors.append(
                f"{relation_id}: Tekrarlanan besin-bilesen iliskisi"
            )

        relation_pairs.add(pair)

        # 6. Iliski turu kontrolu
        if item["relation"] != "contains":
            errors.append(
                f"{relation_id}: Gecersiz iliski turu"
            )

        if item["presence"] is not True:
            errors.append(
                f"{relation_id}: Gecersiz varlik bilgisi"
            )

        # 7. Miktar ve birim kontrolu
        amount = item["amount"]
        unit = item["unit"]

        if amount is None:

            unknown_amount_count += 1

            if unit is not None:
                errors.append(
                    f"{relation_id}: Miktar yokken birim tanimlanmis"
                )

        else:
            errors.append(
                f"{relation_id}: Bu veri setinde miktar null olmali"
            )

        # 8. Bilimsel kaynak bilgisi kontrolu
        source = item["source"]

        required_source_fields = {
            "title",
            "url",
            "access_date"
        }

        if not isinstance(source, dict):

            errors.append(
                f"{relation_id}: Gecersiz kaynak yapisi"
            )

            source_pending_count += 1

        else:

            missing_source_fields = (
                required_source_fields - set(source)
            )

            if missing_source_fields:

                errors.append(
                    f"{relation_id}: Eksik kaynak alanlari"
                )

                source_pending_count += 1

            elif not all(
                source.get(field)
                for field in required_source_fields
            ):

                errors.append(
                    f"{relation_id}: Bos kaynak bilgisi"
                )

                source_pending_count += 1

            elif not str(source["url"]).startswith(
                "https://"
            ):

                errors.append(
                    f"{relation_id}: Gecersiz kaynak URL"
                )

        # 9. Kanit turu ve sinirlamalar
        if not item["evidence_type"]:
            errors.append(
                f"{relation_id}: Kanit turu belirtilmemis"
            )

        if not item["limitations"]:
            errors.append(
                f"{relation_id}: Sinirlamalar belirtilmemis"
            )

        # 10. Uzman degerlendirmesi
        if type(item["expert_reviewed"]) is not bool:

            errors.append(
                f"{relation_id}: Gecersiz uzman degerlendirmesi"
            )

        if item["expert_reviewed"] is not True:
            expert_pending_count += 1

        # Gecerli kayit sayisi
        if len(errors) == initial_error_count:
            valid_count += 1

    total = len(relations)

    validation_rate = (
        valid_count / total * 100
        if total > 0
        else 0
    )

    if total == 0:
        errors.append("Veri seti bos.")

    if unknown_amount_count > 0:
        warnings.append(
            "Bilesen miktarlari bilinmiyor. "
            "Nicel emilim tahmini yapilamaz."
        )

    if expert_pending_count > 0:
        warnings.append(
            "Uzman degerlendirmesi tamamlanmamis."
        )

    # DOGRULAMA RAPORU
    print("\n" + "=" * 50)
    print("BESIN-BILESEN ILISKILERI DOGRULAMA RAPORU")
    print("=" * 50)

    print(f"Toplam iliski: {total}")

    print(
        f"Benzersiz iliski kimligi: "
        f"{len(relation_ids)}"
    )

    print(
        f"Benzersiz besin-bilesen cifti: "
        f"{len(relation_pairs)}"
    )

    print(f"Yapisal olarak gecerli iliski: {valid_count}")

    print(f"Miktari bilinmeyen iliski: {unknown_amount_count}")

    print(f"Eksik kaynak bilgisi: {source_pending_count}")

    print(
        f"Uzman degerlendirmesi bekleyen: "
        f"{expert_pending_count}"
    )

    print(f"Toplam hata: {len(errors)}")

    print(
        f"Yapisal dogrulama orani: "
        f"%{validation_rate:.2f}"
    )

    if errors:
        print("\nHATALAR:")

        for error in errors:
            print(f"- {error}")

    if warnings:
        print("\nUYARILAR:")

        for warning in warnings:
            print(f"- {warning}")

    if not errors:
        print("\nSONUC: Yapisal dogrulama basarili.")
        return True

    print("\nSONUC: Yapisal dogrulama basarisiz.")
    return False


if __name__ == "__main__":
    validate_food_component_relations()