from data_loader import load_datasets


def filter_datasets():
    foods, nutrients, food_nutrients, categories = load_datasets()

    # Projemizle ilgili besinler
    target_foods = [
        "tea",
        "coffee",
        "milk",
        "yogurt",
        "cheese",
        "egg",
        "orange",
        "lemon",
        "beef",
        "fish",
        "spinach",
        "whole wheat",
        "beans",
        "olive oil",
        "nuts"
    ]

    # USDA besin öğesi kimlik numaraları
    target_nutrient_ids = [
        1004,  # Toplam yağ
        1087,  # Kalsiyum
        1089,  # Demir
        1090,  # Magnezyum
        1114,  # D vitamini
        1162,  # C vitamini
        1178   # B12 vitamini
    ]

    # Besinleri filtreleme
    filtered_foods = foods[
        foods["description"].str.contains(
            "|".join(target_foods),
            case=False,
            na=False
        )
    ]

    # Besin öğelerini kimlik numarasına göre filtreleme
    filtered_nutrients = nutrients[
        nutrients["id"].isin(target_nutrient_ids)
    ]

    # Besin ve besin öğesi kayıtlarını eşleştirme
    filtered_records = food_nutrients[
        food_nutrients["fdc_id"].isin(
            filtered_foods["fdc_id"]
        )
        & food_nutrients["nutrient_id"].isin(
            filtered_nutrients["id"]
        )
    ]

    return filtered_foods, filtered_nutrients, filtered_records


if __name__ == "__main__":
    foods, nutrients, records = filter_datasets()

    print("Veri filtreleme işlemi tamamlandı.")

    print("Filtrelenen besin sayısı:", len(foods))
    print("Filtrelenen besin öğesi sayısı:", len(nutrients))
    print("Filtrelenen içerik kaydı:", len(records))

    print("\nBesin örnekleri:")
    print(
        foods[["fdc_id", "description"]]
        .head(15)
        .to_string(index=False)
    )

    print("\nBesin öğeleri:")
    print(
        nutrients[["id", "name", "unit_name"]]
        .to_string(index=False)
    )