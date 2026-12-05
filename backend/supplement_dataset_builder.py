from idisk_loader import load_idisk_dataset
from data_loader import DATA_DIR

SELECTED_SUPPLEMENTS = {
    "DSI000176": "Demir",
    "DSI000161": "Magnezyum",
    "DSI000071": "Kalsiyum",
    "DSI000022": "D Vitamini",
    "DSI000020": "B12 Vitamini"
}


def build_supplement_dataset():

    dataset = load_idisk_dataset()

    filtered = dataset[
        dataset["iDISK_ID"].isin(SELECTED_SUPPLEMENTS)
    ].copy()

    filtered["supplement_name_tr"] = filtered[
        "iDISK_ID"
    ].map(SELECTED_SUPPLEMENTS)

    filtered["source"] = "iDISK 2.0"

    clean_dataset = filtered[[
        "iDISK_ID",
        "supplement_name_tr",
        "Name",
        "CUI",
        "Background",
        "Mechanism of action",
        "Source Material",
        "source"
    ]].copy()

    output_path = DATA_DIR / "clean_supplement_dataset.csv"

    clean_dataset.to_csv(
        output_path,
        index=False,
        encoding="utf-8-sig"
    )

    return clean_dataset


if __name__ == "__main__":

    dataset = build_supplement_dataset()

    print("Temiz takviye veri seti olusturuldu.")
    print("Toplam takviye sayisi:", len(dataset))
    print("Benzersiz kimlik sayisi:", dataset["iDISK_ID"].nunique())

    print("\nSecilen takviyeler:")

    print(
        dataset[[
            "iDISK_ID",
            "supplement_name_tr",
            "Name"
        ]].to_string(index=False)
    )

    print("\nDosya: data/clean_supplement_dataset.csv")