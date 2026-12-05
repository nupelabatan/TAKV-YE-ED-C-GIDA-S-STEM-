# SupplementAI

## Sembolik Yapay Zekâ ve Bilgi Grafiği Tabanlı Açıklanabilir Takviye Edici Gıda Takip ve Etkileşim Sistemi

![Python](https://img.shields.io/badge/Python-3.14-blue)
![NetworkX](https://img.shields.io/badge/NetworkX-Knowledge%20Graph-green)
![Tests](https://img.shields.io/badge/Tests-8%2F8-brightgreen)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Project](https://img.shields.io/badge/Project-TUBITAK%202209--A-red)

## Proje Hakkında

SupplementAI, takviye edici gıdalar ile besinler arasındaki
potansiyel etkileşimleri bilimsel kaynaklara dayalı olarak
değerlendirmeyi amaçlayan, sembolik yapay zekâ ve bilgi
grafiği tabanlı bir araştırma projesidir.

Proje kapsamında kullanıcıların tükettiği besinlerin ve
takviyelerin takip edilmesi, olası etkileşimlerin belirlenmesi
ve elde edilen sonuçların bilimsel gerekçeleriyle birlikte
açıklanması hedeflenmektedir.

## Problem Tanımı

Takviye edici gıdaların emilimi, birlikte tüketilen besinlere,
besin bileşenlerine, tüketim miktarına ve çeşitli fizyolojik
koşullara bağlı olarak değişebilmektedir.

Bu bilgilerin farklı bilimsel kaynaklarda dağınık şekilde
bulunması, kullanıcıların etkileşimleri anlamasını
zorlaştırabilmektedir.

SupplementAI, bu bilgileri yapılandırılmış bir bilgi grafiğinde
birleştirerek açıklanabilir bir değerlendirme mekanizması
geliştirmeyi amaçlamaktadır.

## Projenin Özgün Değeri

- Sembolik yapay zekâ tabanlı çıkarım mekanizması
- Bilgi grafiği üzerinden dolaylı ilişki analizi
- Bilimsel kaynakların çıkarım sonuçlarıyla ilişkilendirilmesi
- Kararların gerekçelerinin açıklanabilmesi
- Eksik bilgilerin ve belirsizliklerin belirlenmesi
- Bilimsel doğrulama durumunun takip edilmesi
- Mobil uygulama ile kişisel tüketim takibi hedefi

## Sistem Mimarisi

```mermaid
flowchart TD
    A[USDA FoodData Central] --> D[Veri On Isleme]
    B[iDISK 2.0] --> D
    C[Bilimsel Kaynaklar] --> E[Etkilesim Kurallari]
    D --> F[Bilgi Grafigi]
    E --> F
    F --> G[Sembolik Yapay Zeka Motoru]
    G --> H[Kosul ve Belirsizlik Kontrolu]
    H --> I[Aciklanabilir Arastirma Ciktisi]
    I --> J[FastAPI - Planlanan]
    J --> K[Flutter Android - Planlanan]
```

## Kullanılan Teknolojiler

| Teknoloji | Kullanım amacı | Durum |
|---|---|---|
| Python | Veri işleme ve çıkarım motoru | Aktif |
| Pandas | Veri temizleme ve analiz | Aktif |
| NetworkX | Bilgi grafiği oluşturma | Aktif |
| JSON | Bilimsel kural tabanı | Aktif |
| CSV | Yapılandırılmış veri depolama | Aktif |
| unittest | Otomatik yazılım testleri | Aktif |
| FastAPI | Sunucu ve API altyapısı | Planlanan |
| SQLite | Kullanıcı verilerinin saklanması | Planlanan |
| Flutter | Mobil uygulama geliştirme | Planlanan |
| Dart | Mobil uygulama programlama | Planlanan |
| Neo4j | Graf veri tabanı entegrasyonu | Planlanan |

## Bilimsel Veri Kaynakları

### USDA FoodData Central

Besinlerin besin öğesi içeriklerinin elde edilmesi amacıyla
SR Legacy veri seti kullanılmaktadır.

https://fdc.nal.usda.gov/

### iDISK 2.0

Takviye bileşenlerinin bilimsel isimleri ve kimliklerinin
belirlenmesi amacıyla yardımcı veri kaynağı olarak
kullanılmaktadır.

https://github.com/houyurain/iDISK2.0

### NIH Office of Dietary Supplements

Bilimsel etkileşim kurallarının oluşturulmasında
başvurulan referans kaynaklarından biridir.

https://ods.od.nih.gov/

## Mevcut Takviye Kapsamı

- Demir
- Magnezyum
- Kalsiyum
- D Vitamini
- B12 Vitamini

## Bilgi Grafiği Yapısı

Bilgi grafiğinde üç temel düğüm türü bulunmaktadır:

- Besin
- Takviye
- Bileşen

Besinlerin içerdiği bileşenler ve bileşenlerin takviyelerle
olan potansiyel etkileşimleri graf bağlantıları üzerinden
temsil edilmektedir.

### Örnek Sembolik Çıkarım

```mermaid
flowchart LR
    A[Portakal] -->|Icerir| B[C Vitamini]
    B -->|Emilimi destekleyebilir| C[Demir]
```

Uygun koşullar altında sistem, C vitamininin hem dışı
demirin emilimini destekleyebileceği yönünde bir
araştırma çıktısı üretmektedir.

Çıkarım sonucunda ilgili kural, bilimsel kaynak,
uygulanma koşulları ve sınırlamalar sunulmaktadır.

## Proje Dosya Yapısı

```text
SupplementAI/
|
|-- backend/
|   |-- knowledge_graph.py
|   |-- data_loader.py
|   |-- data_filter.py
|   |-- food_selector.py
|   |-- dataset_builder.py
|   |-- dataset_validator.py
|   |-- idisk_loader.py
|   |-- idisk_filter.py
|   |-- supplement_dataset_builder.py
|   |-- supplement_dataset_validator.py
|   |-- rule_validator.py
|   |-- graph_builder.py
|   |-- inference_engine.py
|
|-- data/
|   |-- clean_food_dataset.csv
|   |-- interaction_rules.json
|
|-- tests/
|   |-- test_inference.py
|
|-- docs/
|   |-- test_report.md
|
|-- mobile/
|-- .gitignore
|-- README.md
```

## Mevcut Proje Sonuçları

Güncelleme tarihi: 05.12.2026

| Performans ölçütü | Sonuç |
|---|---:|
| Besin sayısı | 15 |
| Takviye sayısı | 5 |
| Bileşen düğümü | 12 |
| Temizlenmiş besin verisi | 104 kayıt |
| Besin verisi kapsama oranı | %99,05 |
| Etkileşim kuralı taslağı | 10 |
| Bilgi grafiği düğüm sayısı | 32 |
| Bilgi grafiği bağlantı sayısı | 82 |
| Yapısal kural doğrulaması | %100 |
| Otomatik işlevsel test | 8 |
| Başarılı test | 8 |
| İşlevsel test başarı oranı | %100 |

## Kurulum

Python çalışma ortamının oluşturulması:

```powershell
python -m venv .venv
```

Windows üzerinde sanal ortamın etkinleştirilmesi:

```powershell
.venv\Scripts\Activate.ps1
```

Gerekli kütüphanelerin yüklenmesi:

```powershell
python -m pip install pandas networkx
```

### Veri Setlerinin Hazırlanması

Ham veri setleri ve paylaşım koşulları henüz doğrulanmamış
iDISK kaynaklı dosyalar GitHub deposuna dahil edilmemiştir.

USDA FoodData Central SR Legacy veri setinden aşağıdaki
dosyalar temin edilerek data klasörüne yerleştirilmelidir:

- food.csv
- food_category.csv
- food_nutrient.csv
- nutrient.csv

iDISK 2.0 kaynağından, kullanım koşullarına uygun şekilde
DSI.csv dosyası temin edilerek data klasörüne eklenmelidir.

Ardından veri hazırlama işlemleri gerçekleştirilmelidir:

```powershell
python backend/dataset_builder.py
python backend/supplement_dataset_builder.py
```

## Sistemin Çalıştırılması

Bilgi grafiğinin oluşturulması:

```powershell
python backend/graph_builder.py
```

Sembolik yapay zekâ motorunun çalıştırılması:

```powershell
python backend/inference_engine.py
```

Otomatik testlerin çalıştırılması:

```powershell
python tests/test_inference.py
```

## Test Sonuçları

| Test senaryosu | Durum |
|---|---|
| Olumlu etkileşim | Başarılı |
| Potansiyel olumsuz etkileşim | Başarılı |
| D vitamini ve besinsel yağ | Başarılı |
| Eksik bilgi kontrolü | Başarılı |
| Bilinmeyen takviye | Başarılı |
| Bilinmeyen besin | Başarılı |
| Uygun olmayan koşul | Başarılı |
| Klinik kullanım izin kontrolü | Başarılı |

Ayrıntılı test raporu:

[SupplementAI Test Raporu](docs/test_report.md)

## Geliştirme Yol Haritası

- [x] Proje altyapısının oluşturulması
- [x] İlk veri setlerinin hazırlanması
- [x] İlk 10 etkileşim kuralının oluşturulması
- [x] Yapısal kural doğrulama modülü
- [x] İlk bilgi grafiği prototipi
- [x] İlk sembolik yapay zekâ motoru
- [x] İlk 8 otomatik test
- [ ] Etkileşim kurallarının 25-30 kurala çıkarılması
- [ ] Bilimsel kaynakların ayrıntılı doğrulanması
- [ ] Uzman değerlendirmesi
- [ ] Zaman ve miktar temelli çıkarım
- [ ] En az 100 test senaryosu
- [ ] Precision, Recall ve F1 değerlendirmesi
- [ ] FastAPI entegrasyonu
- [ ] Kullanıcı veri tabanı
- [ ] Flutter Android uygulaması
- [ ] Akademik sonuç raporu

## Mevcut Sınırlamalar

- Bir kural kaynak doğrulaması beklemektedir.
- Tüm kurallar uzman değerlendirmesi beklemektedir.
- Bazı besin-bileşen ilişkileri henüz tanımlanmamıştır.
- Veri setinde bir besin öğesi kaydı eksiktir.
- Zaman ve miktar temelli değerlendirme tamamlanmamıştır.
- İşlevsel test başarısı bilimsel veya klinik doğruluk
  anlamına gelmemektedir.

## Etik ve Güvenlik

SupplementAI akademik araştırma amacıyla geliştirilen
bir prototiptir.

Sistem tıbbi teşhis, tedavi, ilaç veya takviye dozu
önerisi sunmak amacıyla tasarlanmamıştır.

Uzman değerlendirmesi ve bilimsel doğrulama
tamamlanmadan klinik amaçlarla kullanılamaz.

## Proje Durumu

Proje aktif geliştirme aşamasındadır.
Geliştirme süreci, test sonuçları ve teknik ilerlemeler
düzenli olarak dokümante edilecektir.