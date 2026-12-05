import json
import pandas as pd
from data_loader import DATA_DIR


REQUIRED_FIELDS = [
    "rule_id",
    "supplement_id",
    "supplement",
    "interacting_component",
    "interaction_type",
    "effect",
    "condition",
    "mechanism",
    "evidence_type",
    "source",
    "user_message",
    "limitations",
    "expert_reviewed"
]

VALID_INTERACTION_TYPES = {
    "positive",
    "negative",
    "potential_negative"
}


def validate_rules():

    with open(
        DATA_DIR / "interaction_rules.json",
        encoding="utf-8"
    ) as file:
        rules = json.load(file)

    supplements = pd.read_csv(
        DATA_DIR / "clean_supplement_dataset.csv"
    )

    valid_supplements = dict(zip(
        supplements["iDISK_ID"],
        supplements["supplement_name_tr"]
    ))

    errors = []
    warnings = []
    seen_ids = set()

    valid_count = 0
    pending_sources = 0
    pending_expert_reviews = 0

    for rule in rules:

        rule_id = rule.get("rule_id", "UNKNOWN")
        initial_error_count = len(errors)

        for field in REQUIRED_FIELDS:

            if field not in rule or rule[field] in (
                None, "", [], {}
            ):
                errors.append(
                    f"{rule_id}: Eksik alan - {field}"
                )

        if rule_id in seen_ids:
            errors.append(
                f"{rule_id}: Tekrarlanan kural kimligi"
            )

        seen_ids.add(rule_id)

        supplement_id = rule.get("supplement_id")

        if supplement_id not in valid_supplements:
            errors.append(
                f"{rule_id}: Gecersiz takviye kimligi"
            )

        elif rule.get("supplement") != valid_supplements[
            supplement_id
        ]:
            errors.append(
                f"{rule_id}: Hatali takviye isim eslesmesi"
            )

        if rule.get("interaction_type") not in (
            VALID_INTERACTION_TYPES
        ):
            errors.append(
                f"{rule_id}: Gecersiz etkilesim turu"
            )

        condition = rule.get("condition")

        if not isinstance(condition, dict) or not condition:
            errors.append(
                f"{rule_id}: Gecersiz etkilesim kosulu"
            )

        source = rule.get("source")

        if not isinstance(source, dict):
            errors.append(
                f"{rule_id}: Gecersiz kaynak yapisi"
            )
            source = {}

        for field in [
            "organization", "title", "section", "url"
        ]:
            if not source.get(field):
                errors.append(
                    f"{rule_id}: Eksik kaynak alani - {field}"
                )

        if (
            not source.get("access_date")
            or "pending_verification" in
            str(rule.get("evidence_type", ""))
        ):
            pending_sources += 1

            warnings.append(
                f"{rule_id}: Kaynak dogrulamasi bekliyor"
            )

        if rule.get("expert_reviewed") is not True:
            pending_expert_reviews += 1

        if len(errors) == initial_error_count:
            valid_count += 1

    print("ETKILESIM KURALLARI DOGRULAMA RAPORU")
    print("=" * 45)

    print("Toplam kural:", len(rules))
    print("Benzersiz kural kimligi:", len(seen_ids))
    print("Yapisal olarak gecerli kural:", valid_count)
    print("Toplam hata:", len(errors))
    print("Kaynak dogrulamasi bekleyen:", pending_sources)
    print("Uzman degerlendirmesi bekleyen:",
          pending_expert_reviews)

    if rules:
        rate = valid_count / len(rules) * 100
        print(f"Yapisal dogrulama orani: %{rate:.2f}")

    if errors:
        print("\nHATALAR:")

        for error in errors:
            print("-", error)

    if warnings:
        print("\nUYARILAR:")

        for warning in warnings:
            print("-", warning)

    if not errors:
        print("\nSONUC: Yapisal dogrulama basarili.")
    else:
        print("\nSONUC: Kural hatalari tespit edildi.")

    return len(errors) == 0


if __name__ == "__main__":
    validate_rules()