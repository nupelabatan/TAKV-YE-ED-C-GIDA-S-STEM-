from idisk_loader import load_idisk_dataset

SUPPLEMENTS = {
    "Demir": r"\biron\b|\bferrous\b|\bferric\b",
    "Magnezyum": r"\bmagnesium\b",
    "Kalsiyum": r"\bcalcium\b",
    "D Vitamini": r"\bvitamin\s*d[23]?\b|cholecalciferol|ergocalciferol",
    "B12 Vitamini": r"\bvitamin\s*b[\s-]?12\b|cobalamin"
}


def filter_supplements():

    dataset = load_idisk_dataset()

    results = {}

    for supplement, pattern in SUPPLEMENTS.items():

        filtered = dataset[
            dataset["Name"].str.contains(
                pattern,
                case=False,
                na=False,
                regex=True
            )
        ].copy()

        results[supplement] = filtered

    return results


if __name__ == "__main__":

    results = filter_supplements()

    print("iDISK Takviye Filtreleme Sonuclari")
    print("=" * 50)

    for supplement, records in results.items():

        print(f"\n{supplement}")
        print("Bulunan kayit sayisi:", len(records))

        print(
            records[["iDISK_ID", "Name"]]
            .head(10)
            .to_string(index=False)
        )

    print("\nFiltreleme tamamlandi.")