from data_loader import load_datasets, DATA_DIR

# Seçilen besinler ve gerçek USDA kimlikleri
SELECTED_FOODS = {
    173227: "Demlenmiş siyah çay",
    171890: "Demlenmiş kahve",
    172217: "Tam yağlı süt",
    171284: "Sade yoğurt",
    173420: "Feta peyniri",
    171287: "Çiğ yumurta",
    169097: "Portakal",
    167746: "Limon",
    168650: "Pişmiş dana kıyma",
    171998: "Pişmiş Atlantik somonu",
    168462: "Çiğ ıspanak",
    168889: "Sert kırmızı buğday",
    172421: "Haşlanmış mercimek",
    171413: "Zeytinyağı",
    170567: "Badem"
}

# Seçilen besin öğeleri
SELECTED_NUTRIENTS = {
    1004: "Toplam Yağ",
    1087: "Kalsiyum",
    1089: "Demir",
    1090: "Magnezyum",
    1114: "D Vitamini",
    1162: "C Vitamini",
    1178: "B12 Vitamini"
}


def build_dataset():

    foods, nutrients, food_nutrients, _ = load_datasets()

    # Seçilen besinleri filtrele
    selected_foods = foods[
        foods["fdc_id"].isin(SELECTED_FOODS)
    ].copy()

    # Türkçe besin isimlerini ekle
    selected_foods["food_name_tr"] = (
        selected_foods["fdc_id"].map(SELECTED_FOODS)
    )

    # Seçilen besin öğelerini filtrele
    selected_nutrients = nutrients[
        nutrients["id"].isin(SELECTED_NUTRIENTS)
    ].copy()

    selected_nutrients["nutrient_name_tr"] = (
        selected_nutrients["id"].map(SELECTED_NUTRIENTS)
    )

    # Besin içerik kayıtlarını filtrele
    records = food_nutrients[
        food_nutrients["fdc_id"].isin(SELECTED_FOODS)
        & food_nutrients["nutrient_id"].isin(SELECTED_NUTRIENTS)
    ].copy()

    # Besin bilgilerini birleştir
    dataset = records.merge(
        selected_foods[
            ["fdc_id", "description", "food_name_tr"]
        ],
        on="fdc_id"
    )

    # Besin öğesi bilgilerini birleştir
    dataset = dataset.merge(
        selected_nutrients[
            ["id", "nutrient_name_tr", "unit_name"]
        ],
        left_on="nutrient_id",
        right_on="id",
        suffixes=("", "_nutrient")
    )

    # Kullanılacak sütunları belirle
    dataset = dataset[
        [
            "fdc_id",
            "food_name_tr",
            "description",
            "nutrient_id",
            "nutrient_name_tr",
            "amount",
            "unit_name"
        ]
    ].copy()

    # Veri kaynağını belirt
    dataset["source"] = "USDA FoodData Central - SR Legacy"
    dataset["reference_amount_g"] = 100

    # Veri setini kaydet
    output_path = DATA_DIR / "clean_food_dataset.csv"

    dataset.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    print("Temizlenmiş veri seti oluşturuldu.")
    print("Toplam besin:", dataset["fdc_id"].nunique())
    print("Toplam besin öğesi:", dataset["nutrient_id"].nunique())
    print("Toplam kayıt:", len(dataset))
    print("Eksik miktar:", dataset["amount"].isna().sum())

    print("\nİlk 10 kayıt:")
    print(dataset.head(10).to_string(index=False))

    print("\nDosya konumu:")
    print(output_path)


if __name__ == "__main__":
    build_dataset()