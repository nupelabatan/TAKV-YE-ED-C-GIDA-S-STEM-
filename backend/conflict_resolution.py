from graph_builder import build_graph
from inference_engine import analyze_interaction


def resolve_interactions(analysis):

    results = analysis.get("results", [])

    positive = []
    negative = []
    potential_negative = []
    insufficient = []
    uncertainties = []

    # Gecersiz girdileri kontrol et
    if analysis["status"] in {
        "unknown_supplement",
        "unknown_food"
    }:

        return {
            "status": "invalid_input",
            "message": "Besin veya takviye tanimlanamadi.",
            "net_effect": "undetermined",
            "clinical_use_allowed": False
        }

    # Etkilesimleri siniflandir
    for item in results:

        for uncertainty in item.get("uncertainties", []):

            if uncertainty not in uncertainties:
                uncertainties.append(uncertainty)

        if item["status"] == "insufficient_information":

            insufficient.append(item)
            continue

        interaction_type = item["interaction_type"]

        if interaction_type == "positive":

            positive.append(item)

        elif interaction_type == "negative":

            negative.append(item)

        elif interaction_type == "potential_negative":

            potential_negative.append(item)

    # Karsit yonlu etkilesimleri belirle
    conflict_detected = bool(
        positive and (negative or potential_negative)
    )

    # Genel karar mekanizmasi
    if not results:

        status = "no_supported_rule"

        message = (
            "Mevcut bilgi grafiginde desteklenen "
            "bir etkilesim kurali bulunamadi. "
            "Bu durum etkilesim olmadigini kanitlamaz."
        )

    elif conflict_detected:

        status = "conflicting_interactions"

        message = (
            "Olumlu ve olumsuz yonlu potansiyel "
            "etkilesimler birlikte tespit edildi. "
            "Hangi etkinin baskin oldugu mevcut "
            "bilgilerle belirlenemez."
        )

    elif insufficient:

        status = "insufficient_information"

        message = (
            "Etkilesimlerin butunsel olarak "
            "degerlendirilebilmesi icin ek bilgi gereklidir."
        )

    elif negative:

        status = "negative_candidate"

        message = (
            "Olumsuz yonlu etkilesim adaylari bulundu. "
            "Etkinin buyuklugu belirlenememektedir."
        )

    elif potential_negative:

        status = "potential_negative_candidate"

        message = (
            "Olasi olumsuz etkilesim adaylari bulundu. "
            "Kesin bir olumsuz etki sonucu cikarilamaz."
        )

    elif positive:

        status = "positive_candidate"

        message = (
            "Olumlu yonlu etkilesim adaylari bulundu. "
            "Bu durum kesin bir emilim artisini kanitlamaz."
        )

    else:

        status = "undetermined"

        message = (
            "Mevcut bilgilerle genel bir "
            "degerlendirme yapilamadi."
        )

    # Eksik kosullari birlestir
    missing_conditions = sorted({
        condition
        for item in insufficient
        for condition in item.get("missing_conditions", [])
    })

    # Karsit etkiler icin ek belirsizlik
    if conflict_detected:

        uncertainties.append(
            "Karsit yonlu etkilesimlerin net sonucu "
            "mevcut verilerle hesaplanamaz."
        )

    # Eksik bilgi varsa bunu koru
    if insufficient:

        uncertainties.append(
            "Bazi etkilesim adaylarinin kosullari "
            "henuz tamamlanmamistir."
        )

    # Genel degerlendirme sonucunu olustur
    return {

        "status": status,

        "message": message,

        "total_interactions": len(results),

        "positive_count": len(positive),

        "negative_count": len(negative),

        "potential_negative_count": len(
            potential_negative
        ),

        "insufficient_count": len(insufficient),

        "conflict_detected": conflict_detected,

        "missing_conditions": missing_conditions,

        "positive_rules": [
            item["rule_id"]
            for item in positive
        ],

        "negative_rules": [
            item["rule_id"]
            for item in negative
        ],

        "potential_negative_rules": [
            item["rule_id"]
            for item in potential_negative
        ],

        "insufficient_rules": [
            item["rule_id"]
            for item in insufficient
        ],

        "uncertainties": uncertainties,

        "interaction_details": results,

        "net_effect": "undetermined",

        "quantitative_prediction_allowed": False,

        "clinical_use_allowed": False,

        "safety_notice": (
            "Bu sistem bir arastirma prototipidir. "
            "Sonuclar tibbi tavsiye veya klinik karar "
            "amaciyla kullanilamaz."
        )
    }


def print_resolution(result):

    print("\n" + "=" * 55)
    print("COKLU ETKILESIM DEGERLENDIRME RAPORU")
    print("=" * 55)

    print("Genel durum:", result["status"])
    print("Aciklama:", result["message"])

    if result["status"] == "invalid_input":
        return

    print(
        "Toplam etkilesim:",
        result["total_interactions"]
    )

    print(
        "Olumlu etkilesim:",
        result["positive_count"]
    )

    print(
        "Olumsuz etkilesim:",
        result["negative_count"]
    )

    print(
        "Olasi olumsuz etkilesim:",
        result["potential_negative_count"]
    )

    print(
        "Yetersiz bilgi:",
        result["insufficient_count"]
    )

    print(
        "Karsit etkilesim tespiti:",
        result["conflict_detected"]
    )

    print(
        "Net etki:",
        result["net_effect"]
    )

    print(
        "Olumlu kurallar:",
        result["positive_rules"]
    )

    print(
        "Olumsuz kurallar:",
        result["negative_rules"]
    )

    print(
        "Olasi olumsuz kurallar:",
        result["potential_negative_rules"]
    )

    print(
        "Eksik bilgili kurallar:",
        result["insufficient_rules"]
    )

    print(
        "Eksik kosullar:",
        result["missing_conditions"]
    )

    print("\nBELIRSIZLIKLER")

    for uncertainty in result["uncertainties"]:

        print("-", uncertainty)

    print(
        "\nNicel tahmin izni:",
        result["quantitative_prediction_allowed"]
    )

    print(
        "Klinik kullanim izni:",
        result["clinical_use_allowed"]
    )

    print("\nGuvenlik notu:", result["safety_notice"])


if __name__ == "__main__":

    graph = build_graph()

    scenarios = [

        {
            "name": "SENARYO 1: KARŞIT ETKİLEŞİMLER",
            "supplement": "Demir",
            "food": "Portakal",
            "context": {
                "iron_form": "non_heme",
                "consumption": "together"
            }
        },

        {
            "name": "SENARYO 2: OLUMSUZ ETKİLEŞİM",
            "supplement": "Demir",
            "food": "Demlenmiş siyah çay",
            "context": {
                "iron_form": "non_heme",
                "consumption": "together",
                "component_scope": "certain_polyphenols"
            }
        },

        {
            "name": "SENARYO 3: YETERSİZ BİLGİ",
            "supplement": "Demir",
            "food": "Demlenmiş kahve",
            "context": {}
        },

        {
            "name": "SENARYO 4: OLUMLU ETKİLEŞİM",
            "supplement": "D Vitamini",
            "food": "Zeytinyağı",
            "context": {
                "vitamin_form": "D3",
                "consumption": "together"
            }
        },

        {
            "name": "SENARYO 5: KURAL BULUNAMAMASI",
            "supplement": "Magnezyum",
            "food": "Portakal",
            "context": {}
        }
    ]

    for scenario in scenarios:

        print("\n" + "#" * 55)
        print(scenario["name"])
        print("#" * 55)

        analysis = analyze_interaction(
            graph,
            scenario["supplement"],
            scenario["food"],
            scenario["context"]
        )

        resolution = resolve_interactions(analysis)

        print_resolution(resolution)