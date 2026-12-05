import networkx as nx


def create_knowledge_graph():

    graph = nx.DiGraph()

    # Takviye edici gıdalar
    supplements = [
        "Demir",
        "Magnezyum",
        "Kalsiyum",
        "D Vitamini",
        "B12 Vitamini"
    ]

    for supplement in supplements:
        graph.add_node(supplement, type="takviye")

    # Besinler ve içecekler
    foods = [
        "Çay",
        "Kahve",
        "Süt",
        "Yoğurt",
        "Peynir",
        "Yumurta",
        "Portakal",
        "Limon",
        "Kırmızı Et",
        "Balık",
        "Ispanak",
        "Tam Tahıllar",
        "Baklagiller",
        "Zeytinyağı",
        "Kuruyemişler"
    ]

    for food in foods:
        graph.add_node(food, type="besin")

    # Besin bileşenleri
    components = [
        "Polifenol",
        "C Vitamini",
        "Besinsel Yağ",
        "Fitat"
    ]

    for component in components:
        graph.add_node(component, type="bileşen")

    return graph


if __name__ == "__main__":

    graph = create_knowledge_graph()

    print("Bilgi grafiği başarıyla oluşturuldu.")
    print("Toplam düğüm sayısı:", graph.number_of_nodes())
    print("Toplam ilişki sayısı:", graph.number_of_edges())

    print("\nGrafikte bulunan düğümler:")

    for node, attributes in graph.nodes(data=True):
        print(node, "-", attributes["type"])