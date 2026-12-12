# SupplementAI

## Sembolik Yapay Zekâ ve Bilgi Grafiği Tabanlı Açıklanabilir Takviye Edici Gıda Takip ve Etkileşim Sistemi

![Python](https://img.shields.io/badge/Python-3.14-blue)
![NetworkX](https://img.shields.io/badge/NetworkX-Knowledge%20Graph-green)
![Tests](https://img.shields.io/badge/Tests-40%2F40-brightgreen)
![Graph](https://img.shields.io/badge/Graph-32%20Nodes%20%7C%2088%20Edges-blue)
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

Geliştirilen araştırma prototipi; koşullu çıkarım,
belirsizlik yönetimi, kaynak takibi ve çoklu etkileşim
değerlendirmesi gerçekleştirmektedir.

## Problem Tanımı

Takviye edici gıdaların emilimi, birlikte tüketilen besinlere,
besin bileşenlerine, tüketim miktarına ve çeşitli fizyolojik
koşullara bağlı olarak değişebilmektedir.

Bu bilgilerin farklı bilimsel kaynaklarda dağınık şekilde
bulunması, kullanıcıların etkileşimleri anlamasını
zorlaştırabilmektedir.

Ayrıca aynı besinin farklı bileşenleri, bir takviyenin
emilimi üzerinde farklı yönlerde potansiyel etkilere
sahip olabilmektedir.

SupplementAI, bu bilgileri yapılandırılmış bir bilgi grafiğinde
birleştirerek açıklanabilir ve belirsizliklerin farkında olan
bir değerlendirme mekanizması geliştirmeyi amaçlamaktadır.

## Projenin Amacı

- Takviye ve besin ilişkilerini yapılandırılmış biçimde temsil etmek.
- Bilgi grafiği üzerinden sembolik çıkarımlar gerçekleştirmek.
- Potansiyel etkileşimleri bilimsel kaynaklarla ilişkilendirmek.
- Eksik bilgi ve belirsizlikleri tespit etmek.
- Karşıt yönlü etkileşim adaylarını birlikte değerlendirmek.
- Açıklanabilir araştırma çıktıları oluşturmak.
- Mobil uygulama üzerinden kişisel tüketim takibi sağlamak.

## Projenin Özgün Değer Yaklaşımı

- Sembolik yapay zekâ tabanlı çıkarım mekanizması.
- Bilgi grafiği üzerinden dolaylı ilişki analizi.
- Besin bileşimi ve bilimsel literatür bilgilerinin birleştirilmesi.
- İki aşamalı bilimsel kaynak takibi.
- Çıkarım zincirlerinin açıklanabilmesi.
- Eksik koşulların otomatik olarak belirlenmesi.
- Bilinmeyen bileşen miktarlarının yönetilmesi.
- Karşıt yönlü potansiyel etkileşimlerin tespit edilmesi.
- Yetersiz kanıt durumunda kesin sonuç üretilmemesi.
- Uzman değerlendirme durumunun takip edilmesi.
- Mobil uygulama ile kişisel tüketim takibi hedefi.

Bu özelliklerin mevcut çalışmalar karşısındaki özgünlüğü,
literatür incelemesi ve karşılaştırmalı değerlendirmelerle
ayrıca araştırılacaktır.

## Sistem Mimarisi

```mermaid
flowchart TD
    A[USDA FoodData Central] --> D[Veri On Isleme]
    B[iDISK 2.0] --> D
    C[Bilimsel Literatur] --> E[Etkilesim Kurallari]
    C --> L[Besin Bilesen Iliskileri]
    D --> V[Veri Dogrulama]
    E --> R[Kural Dogrulama]
    L --> M[Iliski Dogrulama]
    V --> F[Bilgi Grafigi]
    R --> F
    M --> F
    F --> G[Sembolik Yapay Zeka Motoru]
    G --> H[Kosul ve Belirsizlik Kontrolu]
    H --> N[Coklu Etkilesim ve Celiski Yonetimi]
    N --> I[Aciklanabilir Arastirma Ciktisi]
    I --> J[FastAPI - Planlanan]
    J --> K[Flutter Android - Planlanan]
```

## Kullanılan Teknolojiler

| Teknoloji | Kullanım amacı | Durum |
|---|---|---|
| Python | Veri işleme ve çıkarım motoru | Aktif |
| Pandas | Veri temizleme ve analiz | Aktif |
| NetworkX | Bilgi grafiği oluşturma | Aktif |
| JSON | Bilimsel kural ve ilişki tabanı | Aktif |
| CSV | Yapılandırılmış veri depolama | Aktif |
| unittest | Otomatik yazılım testleri | Aktif |
| Git | Sürüm kontrolü | Aktif |
| GitHub | Proje ve dokümantasyon yönetimi | Aktif |
| Streamlit | Araştırma prototipi arayüzü | Planlanan |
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

Ham veri setinin mevcut proje kapsamındaki kayıt sayıları:

| Veri tablosu | Kayıt sayısı |
|---|---:|
| Besin | 7.793 |
| Besin öğesi | 474 |
| Besin ve besin öğesi ilişkisi | 644.125 |
| Besin kategorisi | 28 |

### iDISK 2.0

Takviye bileşenlerinin bilimsel isimleri ve kimliklerinin
belirlenmesi amacıyla yardımcı veri kaynağı olarak
kullanılmaktadır.

https://github.com/houyurain/iDISK2.0

İncelenen DSI veri tablosu 7.876 kayıt içermektedir.
Projenin ilk aşaması için beş takviye bileşeni seçilmiştir.

iDISK, bu prototipte doğrudan besin-takviye emilim
kurallarının kaynağı olarak kullanılmamaktadır.

### NIH Office of Dietary Supplements

Bilimsel etkileşim kurallarının oluşturulmasında
başvurulan referans kaynaklarından biridir.

https://ods.od.nih.gov/

### Bilimsel Literatür

USDA veri setinde doğrudan miktar bilgisi bulunmayan
bazı bileşenlerin besinlerle ilişkileri, literatür
referansları kullanılarak temsil edilmektedir.

Mevcut literatür tabanlı ilişkiler:

| Besin | Bileşen |
|---|---|
| Demlenmiş siyah çay | Polifenol |
| Demlenmiş kahve | Polifenol |
| Sert kırmızı buğday | Fitat |
| Haşlanmış mercimek | Fitat |
| Badem | Fitat |
| Çiğ ıspanak | Oksalat |

Bu ilişkiler miktar bilgisi içermemektedir.

Bazı ilişkiler doğrudan besine özgü ölçümler yerine
besin grubu düzeyindeki literatür bilgilerine dayanmaktadır.

Kaynak bilgileri, kanıt türleri, sınırlamalar ve uzman
değerlendirme durumları aşağıdaki dosyada saklanmaktadır:

[data/food_component_relations.json](data/food_component_relations.json)

Kaynak kayıtlarının tamamlanmış olması, bilimsel
geçerliliğin bağımsız olarak doğrulandığı anlamına gelmez.

## Mevcut Takviye Kapsamı

- Demir
- Magnezyum
- Kalsiyum
- D Vitamini
- B12 Vitamini

## Mevcut Besin Kapsamı

- Demlenmiş siyah çay
- Demlenmiş kahve
- Tam yağlı süt
- Sade yoğurt
- Feta peyniri
- Çiğ yumurta
- Portakal
- Limon
- Pişmiş dana kıyma
- Pişmiş Atlantik somonu
- Çiğ ıspanak
- Sert kırmızı buğday
- Haşlanmış mercimek
- Zeytinyağı
- Badem

Seçilen besinler belirli USDA kayıtlarını temsil etmektedir.
Elde edilen veriler bütün besin kategorilerine doğrudan
genellenmemektedir.

## Veri Ön İşleme ve Doğrulama

USDA ve iDISK veri setleri proje kapsamına uygun olarak
filtrelenmekte ve yapılandırılmış veri dosyalarına
dönüştürülmektedir.

Doğrulama işlemleri kapsamında:

- Eksik kayıt kontrolü
- Tekrarlanan kayıt kontrolü
- Kimlik doğrulaması
- Veri tipi ve miktar kontrolü
- Birim kontrolü
- Bilimsel kaynak alanlarının kontrolü
- Kural koşullarının yapısal kontrolü
- Besin ve bileşen ilişkilerinin kontrolü

gerçekleştirilmektedir.

Besin veri setinde beklenen 105 kaydın 104'ü bulunmaktadır.
Kapsama oranı %99,05 olarak hesaplanmıştır.

Eksik kayıt, sıfır miktar olarak kabul edilmemektedir.

## Bilgi Grafiği Yapısı

Bilgi grafiği NetworkX MultiDiGraph kullanılarak
yönlü ve çoklu bağlantılara izin veren bir yapı
şeklinde oluşturulmaktadır.

Üç temel düğüm türü bulunmaktadır:

- Besin
- Takviye
- Bileşen

### Düğüm Dağılımı

| Düğüm türü | Sayı |
|---|---:|
| Besin | 15 |
| Takviye | 5 |
| Bileşen | 12 |
| Toplam | 32 |

### Bağlantı Dağılımı

| Bağlantı türü | Sayı |
|---|---:|
| USDA tabanlı besin-bileşen ilişkisi | 72 |
| Literatür tabanlı besin-bileşen ilişkisi | 6 |
| Bilimsel etkileşim kuralı | 10 |
| Toplam | 88 |

Bilgi grafiğinin bağlantı sayısı ilk prototipe göre
82'den 88'e yükselmiştir.

Bu artış yaklaşık %7,32'ye karşılık gelmektedir.

## Sembolik Yapay Zekâ Motoru

Çıkarım motoru, besinler ile takviyeler arasındaki
potansiyel ilişkileri bilgi grafiğinde bulunan
bileşen düğümleri üzerinden değerlendirmektedir.

### Örnek Sembolik Çıkarım

```mermaid
flowchart LR
    A[Portakal] -->|Icerir| B[C Vitamini]
    B -->|Emilimi destekleyebilir| C[Demir]
```

Uygun koşullar altında sistem, C vitamininin hem dışı
demirin emilimini destekleyebileceği yönünde bir
araştırma çıktısı üretmektedir.

Çıkarım sonuçlarında:

- Kural kimliği
- Etkileşim yönü
- Çıkarım zinciri
- Besin bileşeni
- Bileşen miktarı ve birimi
- Veri kökeni
- Bilimsel kaynaklar
- Kanıt türleri
- Eksik koşullar
- Bilimsel sınırlamalar
- Belirsizlikler
- Uzman değerlendirme durumu

sunulmaktadır.

### Çıkarım Durumları

| Durum | Açıklama |
|---|---|
| research_candidate | Koşulları karşılanan araştırma adayı |
| qualitative_research_candidate | Miktarı bilinmeyen nitel araştırma adayı |
| insufficient_information | Eksik koşullar nedeniyle yetersiz bilgi |
| no_supported_rule_found | Desteklenen kural bulunamadı |
| unknown_supplement | Tanımlanmamış takviye |
| unknown_food | Tanımlanmamış besin |

Araştırma adayı olarak sınıflandırılan bir sonuç,
klinik olarak doğrulanmış etkileşim anlamına gelmez.

## Belirsizlik Yönetimi

Sistem, mevcut bilgilerin sınırlı olduğu durumlarda
kesin sonuç üretmekten kaçınmaktadır.

Belirsizlik yönetimi kapsamında:

- Eksik tüketim koşulları belirlenmektedir.
- Bilinmeyen miktarlar ayrı olarak temsil edilmektedir.
- Veri kökeni takip edilmektedir.
- Literatür kanıtlarının sınırlamaları korunmaktadır.
- Uzman değerlendirmesi bekleyen ilişkiler belirtilmektedir.
- Fizyolojik ilişkiler doğrudan tüketim etkileşimi
  olarak kullanılmamaktadır.
- Besinsel kalsiyumla ilgili kurallar takviyelere
  doğrudan genellenmemektedir.
- Takviye kaynaklı çinko kuralları normal besinlere
  doğrudan uygulanmamaktadır.

Sistem nicel emilim tahmini gerçekleştirmemektedir.

## Çoklu Etkileşim ve Çelişki Yönetimi

Aynı besin birden fazla bileşen içerebildiğinden,
bir takviye için farklı yönlerde potansiyel
etkileşim adayları ortaya çıkabilmektedir.

Geliştirilen conflict_resolution.py modülü,
çıkarım motorundan gelen sonuçları birlikte
değerlendirmektedir.

### Karşıt Yönlü Etkileşim Örneği

```mermaid
flowchart TD
    A[Portakal] --> B[C Vitamini]
    A --> C[Kalsiyum]
    B -->|R001 Olumlu aday| D[Demir]
    C -->|R004 Olasi olumsuz aday| D
    D --> E[Karsit Yonlu Etkilesim Adaylari]
    E --> F[Net Etki Belirlenemedi]
```

Bu örnekte sistem, C vitamini ve kalsiyum üzerinden
iki farklı çıkarım yolu tespit etmektedir.

Ancak besinde kalsiyum bulunması tek başına klinik
açıdan anlamlı bir olumsuz etkileşim olduğunu
göstermemektedir.

Algoritma, mevcut kanıtlarla hangi etkinin baskın
olduğunu hesaplamamaktadır.

### Genel Değerlendirme Durumları

| Durum | Açıklama |
|---|---|
| conflicting_interactions | Karşıt yönlü etkileşim adayları |
| positive_candidate | Olumlu etkileşim adayı |
| negative_candidate | Olumsuz etkileşim adayı |
| potential_negative_candidate | Olası olumsuz etkileşim adayı |
| insufficient_information | Yetersiz bilgi |
| no_supported_rule | Desteklenen kural bulunamadı |
| invalid_input | Geçersiz besin veya takviye girdisi |
| undetermined | Genel değerlendirme yapılamadı |

Modülün temel güvenlik yaklaşımı, yeterli bilimsel
dayanak olmadan net etki veya emilim yüzdesi
üretmemektir.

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
|   |-- food_component_validator.py
|   |-- graph_builder.py
|   |-- inference_engine.py
|   |-- conflict_resolution.py
|
|-- data/
|   |-- clean_food_dataset.csv
|   |-- clean_supplement_dataset.csv (Yerel)
|   |-- interaction_rules.json
|   |-- food_component_relations.json
|
|-- tests/
|   |-- test_inference.py
|   |-- test_conflict_resolution.py
|
|-- docs/
|   |-- test_report.md
|   |-- day_01_progress.md
|
|-- mobile/ (Planlanan)
|-- .gitignore
|-- README.md
```

## Mevcut Proje Sonuçları

Son güncelleme: 12.12.2026

| Ölçüt | Sonuç |
|---|---:|
| Besin sayısı | 15 |
| Takviye sayısı | 5 |
| Bileşen düğümü | 12 |
| Temizlenmiş besin verisi | 104 kayıt |
| Besin verisi kapsama oranı | %99,05 |
| Etkileşim kuralı taslağı | 10 |
| Literatür tabanlı besin-bileşen ilişkisi | 6 |
| Bilgi grafiği düğüm sayısı | 32 |
| Bilgi grafiği bağlantı sayısı | 88 |
| Yapısal kural doğrulaması | %100 |
| Yapısal besin-bileşen ilişkisi doğrulaması | %100 |
| Eksik kaynak bilgili kural | 0 |
| Uzman değerlendirmesi bekleyen kural | 10 |
| Uzman değerlendirmesi bekleyen literatür ilişkisi | 6 |
| Otomatik işlevsel test | 40 |
| Başarılı test | 40 |
| Başarısız test | 0 |
| İşlevsel test başarı oranı | %100 |
| Son test çalıştırma süresi | 0,065 saniye |

### Geliştirme Sürecinin Karşılaştırılması

| Ölçüt | 05.12.2026 | 12.12.2026 |
|---|---:|---:|
| Bilgi grafiği düğümü | 32 | 32 |
| Bilgi grafiği bağlantısı | 82 | 88 |
| Literatür tabanlı ilişki | 0 | 6 |
| Otomatik test | 8 | 40 |
| Çoklu etkileşim yönetimi | Yok | Var |
| İki aşamalı kaynak takibi | Yok | Var |
| Gelişmiş belirsizlik yönetimi | Yok | Var |

## Ön Uygulama Bulguları

Çoklu etkileşim değerlendirme modülü beş kontrollü
örnek senaryo üzerinden çalıştırılmıştır.

| Senaryo | Sistem çıktısı | Beklenen davranış |
|---|---|---|
| Demir - Portakal | conflicting_interactions | Başarılı |
| Demir - Siyah çay | negative_candidate | Başarılı |
| Demir - Kahve | insufficient_information | Başarılı |
| D Vitamini - Zeytinyağı | positive_candidate | Başarılı |
| Magnezyum - Portakal | no_supported_rule | Başarılı |

Bu senaryolarda net etki belirlenemedi olarak
raporlanmış, nicel tahmin ve klinik kullanım
izinleri kapalı tutulmuştur.

Senaryolarda kullanılan takviye formları ve tüketim
koşulları kontrollü test girdileridir.

Elde edilen sonuçlar ön uygulama niteliğindedir.
Bilimsel veya klinik doğruluk ölçümü değildir.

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

Kurulum adımları mevcut geliştirme ortamına dayanmaktadır.
Temiz bir GitHub klonu üzerinde bağımsız kurulum testi
henüz tamamlanmamıştır.

## Sistemin Çalıştırılması

### Veri Setlerinin Doğrulanması

```powershell
python backend/dataset_validator.py
python backend/supplement_dataset_validator.py
```

### Etkileşim Kurallarının Doğrulanması

```powershell
python backend/rule_validator.py
```

### Besin-Bileşen İlişkilerinin Doğrulanması

```powershell
python backend/food_component_validator.py
```

### Bilgi Grafiğinin Oluşturulması

```powershell
python backend/graph_builder.py
```

### Sembolik Yapay Zekâ Motorunun Çalıştırılması

```powershell
python backend/inference_engine.py
```

### Çoklu Etkileşim Algoritmasının Çalıştırılması

```powershell
python backend/conflict_resolution.py
```

### Otomatik Testlerin Çalıştırılması

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

## Otomatik Test Sonuçları

| Test modülü | Test sayısı | Başarılı | Başarısız |
|---|---:|---:|---:|
| Sembolik çıkarım motoru | 25 | 25 | 0 |
| Çoklu etkileşim yönetimi | 15 | 15 | 0 |
| Toplam | 40 | 40 | 0 |

Son test çıktısı:

```text
Ran 40 tests in 0.065s

OK
```

### Test Kapsamı

- Olumlu etkileşim adayları
- Olumsuz etkileşim adayları
- Olası olumsuz etkileşim adayları
- Alternatif takviye formları
- Eksik koşullar
- Bilinmeyen takviyeler
- Bilinmeyen besinler
- Literatür tabanlı çıkarımlar
- Bilinmeyen bileşen miktarları
- Bilimsel kaynak takibi
- Çıkarım zincirleri
- Belirsizlik yönetimi
- Fizyolojik ilişki filtreleme
- Çoklu etkileşim sınıflandırması
- Karşıt yönlü etkileşim tespiti
- Karşıt etkilerle birlikte eksik bilgi
- Desteklenen kural bulunamaması
- Nicel tahmin kısıtlamaları
- Klinik kullanım kısıtlamaları

Bazı testlerde kontrollü sentetik girdiler kullanılmıştır.
Bu girdiler gerçek bilgi grafiğini değiştirmemektedir.

Testler yazılımın tanımlanan işlevsel gereksinimlere
uygunluğunu değerlendirmektedir.

Ayrıntılı test raporu:

[SupplementAI Test Raporu](docs/test_report.md)

## Akademik Değerlendirme Planı

Projenin sonraki aşamalarında:

- Bilimsel kaynakların ayrıntılı incelenmesi
- Uzman değerlendirmesi
- Bağımsız referans test senaryolarının oluşturulması
- Doğrudan kural eşleştirme ile graf tabanlı
  çıkarım yöntemlerinin karşılaştırılması
- Precision, Recall ve F1 ölçümlerinin hesaplanması
- Çıkarım açıklamalarının değerlendirilmesi
- Belirsizlik yönetiminin değerlendirilmesi

planlanmaktadır.

Bu değerlendirmeler henüz tamamlanmamıştır.

## Geliştirme Yol Haritası

- [x] Proje altyapısının oluşturulması
- [x] İlk veri setlerinin hazırlanması
- [x] İlk 10 etkileşim kuralının oluşturulması
- [x] Yapısal kural doğrulama modülü
- [x] İlk bilgi grafiği prototipi
- [x] İlk sembolik yapay zekâ motoru
- [x] İlk 8 otomatik test
- [x] Literatür tabanlı besin-bileşen ilişkileri
- [x] Besin-bileşen ilişki doğrulama modülü
- [x] Bilgi grafiğinin genişletilmesi
- [x] İki aşamalı kaynak takibi
- [x] Gelişmiş belirsizlik yönetimi
- [x] Çoklu etkileşim ve çelişki yönetimi
- [x] 40 otomatik işlevsel test
- [ ] Etkileşim kurallarının 25-30 kurala çıkarılması
- [ ] Bilimsel kaynakların ayrıntılı doğrulanması
- [ ] Uzman değerlendirmesi
- [ ] Zaman ve miktar temelli çıkarım
- [ ] En az 100 test senaryosu
- [ ] Karşılaştırmalı algoritma değerlendirmesi
- [ ] Precision, Recall ve F1 değerlendirmesi
- [ ] Streamlit prototip arayüzü
- [ ] FastAPI entegrasyonu
- [ ] Kullanıcı veri tabanı
- [ ] Neo4j entegrasyonu
- [ ] Flutter Android uygulaması
- [ ] Akademik sonuç raporu

## Mevcut Sınırlamalar

- Tüm etkileşim kuralları uzman değerlendirmesi beklemektedir.
- Altı literatür tabanlı ilişki uzman değerlendirmesi beklemektedir.
- Literatür tabanlı bileşenlerin miktarları bilinmemektedir.
- Bazı ilişkiler besin grubu düzeyindeki kanıtlara dayanmaktadır.
- Veri setinde bir besin öğesi kaydı eksiktir.
- Etkileşimlerin klinik açıdan anlamlı miktar eşikleri
  henüz tanımlanmamıştır.
- Zaman ve miktar temelli değerlendirme tamamlanmamıştır.
- Karşıt etkilerin net biyolojik sonucu hesaplanmamaktadır.
- Kaynakların bağımsız bilimsel doğrulaması tamamlanmamıştır.
- Bağımsız referans veri seti ile doğruluk ölçümü yapılmamıştır.
- Mobil uygulama ve API geliştirme aşamaları tamamlanmamıştır.
- İşlevsel test başarısı bilimsel veya klinik doğruluk
  anlamına gelmemektedir.

## Etik ve Güvenlik

SupplementAI akademik araştırma amacıyla geliştirilen
bir prototiptir.

Sistem tıbbi teşhis, tedavi, ilaç veya takviye dozu
önerisi sunmak amacıyla tasarlanmamıştır.

Desteklenen bir etkileşim kuralının bulunamaması,
etkileşim olmadığı veya tüketimin güvenli olduğu
anlamına gelmemektedir.

Sistem bilimsel dayanağı olmayan emilim yüzdeleri,
risk puanları veya kesin klinik sonuçlar üretmemektedir.

Uzman değerlendirmesi ve bilimsel doğrulama
tamamlanmadan klinik amaçlarla kullanılamaz.

## Proje Durumu

Proje aktif geliştirme aşamasındadır.

Mevcut aşamada veri ön işleme, bilgi grafiği oluşturma,
sembolik çıkarım, belirsizlik yönetimi ve çoklu
etkileşim değerlendirme modüllerinin ilk prototipleri
geliştirilmiştir.

Geliştirme süreci, test sonuçları ve teknik ilerlemeler
düzenli olarak dokümante edilmektedir.

---

SupplementAI | TÜBİTAK 2209-A Araştırma Projesi