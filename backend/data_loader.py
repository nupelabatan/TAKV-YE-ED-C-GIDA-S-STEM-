import pandas as pd
from pathlib import Path

# Veri klasörünün konumunu belirleme
DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_datasets():
    foods = pd.read_csv(DATA_DIR / "food.csv")
    nutrients = pd.read_csv(DATA_DIR / "nutrient.csv")
    food_nutrients = pd.read_csv(DATA_DIR / "food_nutrient.csv")
    categories = pd.read_csv(DATA_DIR / "food_category.csv")

    return foods, nutrients, food_nutrients, categories


if __name__ == "__main__":
    foods, nutrients, food_nutrients, categories = load_datasets()

    print("USDA veri setleri başarıyla yüklendi.")

    print("Toplam besin sayısı:", len(foods))
    print("Toplam besin öğesi sayısı:", len(nutrients))
    print("Toplam besin içerik kaydı:", len(food_nutrients))
    print("Toplam kategori sayısı:", len(categories))

    print("\nİlk 5 besin:")
    print(foods.head())

    print("\nİlk 5 besin öğesi:")
    print(nutrients.head())
    