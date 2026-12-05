from data_loader import load_datasets

foods, _, _, _ = load_datasets()

FOOD_SEARCH = {
    "Siyah Çay": r"tea.*black|black.*tea",
    "Badem": r"^Nuts, almonds"
}

for name, pattern in FOOD_SEARCH.items():

    matches = foods[
        foods["description"].str.contains(
            pattern,
            case=False,
            na=False,
            regex=True
        )
    ]

    print(f"\n{name}")
    print("Bulunan kayıt sayısı:", len(matches))

    print(
        matches[["fdc_id", "description"]]
        .to_string(index=False)
    )