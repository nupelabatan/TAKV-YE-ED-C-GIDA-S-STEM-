import pandas as pd
from data_loader import DATA_DIR


def load_idisk_dataset():

    file_path = DATA_DIR / "DSI.csv"

    dataset = pd.read_csv(
        file_path,
        low_memory=False
    )

    return dataset


if __name__ == "__main__":

    dataset = load_idisk_dataset()

    print("iDISK 2.0 veri seti başarıyla yüklendi.")

    print("Toplam kayıt sayısı:", len(dataset))
    print("Toplam sütun sayısı:", len(dataset.columns))
    print("Tekrarlanan kayıt sayısı:", dataset.duplicated().sum())

    print("\nVeri setindeki sütunlar:")

    for column in dataset.columns:
        print("-", column)

    print("\nSütunlardaki eksik değer sayıları:")
    print(dataset.isna().sum().to_string())

    print("\nİlk 3 kayıt:")
    print(dataset.head(3).to_string(index=False))