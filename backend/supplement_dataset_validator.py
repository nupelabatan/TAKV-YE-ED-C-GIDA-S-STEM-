import pandas as pd
from data_loader import DATA_DIR
from supplement_dataset_builder import SELECTED_SUPPLEMENTS


def validate_supplement_dataset():

    dataset = pd.read_csv(
        DATA_DIR / "clean_supplement_dataset.csv"
    )

    expected_ids = set(SELECTED_SUPPLEMENTS.keys())
    actual_ids = set(dataset["iDISK_ID"].dropna())

    missing_ids = expected_ids - actual_ids
    unexpected_ids = actual_ids - expected_ids

    duplicate_ids = dataset["iDISK_ID"].duplicated().sum()

    expected_names = dataset["iDISK_ID"].map(
        SELECTED_SUPPLEMENTS
    )

    incorrect_names = (
        dataset["supplement_name_tr"] != expected_names
    ).sum()

    missing_names = dataset["Name"].isna().sum()
    missing_id_count = dataset["iDISK_ID"].isna().sum()

    coverage = (
        len(expected_ids & actual_ids) / len(expected_ids)
    ) * 100

    print("TAKVIYE VERI SETI DOGRULAMA RAPORU")
    print("=" * 45)

    print("Beklenen takviye sayisi:", len(expected_ids))
    print("Mevcut kayit sayisi:", len(dataset))
    print("Eksik takviye sayisi:", len(missing_ids))
    print("Beklenmeyen takviye sayisi:", len(unexpected_ids))
    print("Tekrarlanan kimlik sayisi:", duplicate_ids)
    print("Eksik kimlik sayisi:", missing_id_count)
    print("Hatali isim eslesmesi:", incorrect_names)
    print("Eksik bilimsel isim:", missing_names)
    print(f"Veri kapsama orani: %{coverage:.2f}")

    print("\nBilimsel bilgi alanlarinin doluluk oranlari:")

    columns = [
        "CUI",
        "Background",
        "Mechanism of action",
        "Source Material"
    ]

    for column in columns:

        rate = dataset[column].notna().mean() * 100

        print(f"{column}: %{rate:.2f}")

    if (
        not missing_ids
        and not unexpected_ids
        and duplicate_ids == 0
        and missing_id_count == 0
        and incorrect_names == 0
        and missing_names == 0
    ):
        print("\nSONUC: Yapısal dogrulama basarili.")
    else:
        print("\nSONUC: Veri setinde hata tespit edildi.")


if __name__ == "__main__":
    validate_supplement_dataset()