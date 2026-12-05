import pandas as pd

from data_loader import DATA_DIR
from dataset_builder import SELECTED_FOODS, SELECTED_NUTRIENTS


def validate_dataset():

    dataset = pd.read_csv(
        DATA_DIR / "clean_food_dataset.csv"
    )

    print("VERİ SETİ DOĞRULAMA RAPORU")
    print("-" * 40)

    # Beklenen besin ve besin öğesi eşleşmeleri
    expected_pairs = {
        (food_id, nutrient_id)
        for food_id in SELECTED_FOODS
        for nutrient_id in SELECTED_NUTRIENTS
    }

    # Mevcut eşleşmeler
    actual_pairs = set(
        zip(dataset["fdc_id"], dataset["nutrient_id"])
    )

    # Eksik ve beklenmeyen eşleşmeler
    missing_pairs = expected_pairs - actual_pairs
    unexpected_pairs = actual_pairs - expected_pairs

    # Tekrarlanan kayıtlar
    duplicates = dataset.duplicated(
        subset=["fdc_id", "nutrient_id"]
    ).sum()

    # Geçersiz miktarlar
    amounts = pd.to_numeric(
        dataset["amount"], errors="coerce"
    )

    invalid_amounts = (
        amounts.isna()
        | (amounts < 0)
        | amounts.isin([float("inf"), float("-inf")])
    ).sum()

    # Beklenen ölçü birimleri
    expected_units = {
        1004: "G",
        1087: "MG",
        1089: "MG",
        1090: "MG",
        1114: "UG",
        1162: "MG",
        1178: "UG"
    }

    invalid_units = (
        dataset["unit_name"]
        != dataset["nutrient_id"].map(expected_units)
    ).sum()

    # Veri seti kapsama oranı
    coverage = (
        len(expected_pairs & actual_pairs)
        / len(expected_pairs)
    ) * 100

    print("Beklenen eşleşme:", len(expected_pairs))
    print("Mevcut benzersiz eşleşme:", len(actual_pairs))
    print("Eksik eşleşme:", len(missing_pairs))
    print("Beklenmeyen eşleşme:", len(unexpected_pairs))
    print("Tekrarlanan kayıt:", duplicates)
    print("Geçersiz miktar:", invalid_amounts)
    print("Hatalı ölçü birimi:", invalid_units)
    print(f"Veri kapsama oranı: %{coverage:.2f}")

    print("\nEksik besin öğesi kayıtları:")

    if missing_pairs:
        for food_id, nutrient_id in sorted(missing_pairs):
            print(
                SELECTED_FOODS[food_id],
                "-",
                SELECTED_NUTRIENTS[nutrient_id]
            )
    else:
        print("Eksik kayıt bulunamadı.")

    print("\nDOĞRULAMA SONUCU:")

    if (
        duplicates == 0
        and invalid_amounts == 0
        and invalid_units == 0
        and not unexpected_pairs
    ):
        if missing_pairs:
            print("Yapısal kontroller başarılı.")
            print("Ancak eksik eşleşmeler mevcut.")
        else:
            print("Tüm yapısal kontroller başarılı.")
    else:
        print("Veri setinde düzeltilmesi gereken hatalar var.")


if __name__ == "__main__":
    validate_dataset()