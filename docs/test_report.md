# SupplementAI – Yazılım Test Raporu

## 1. Genel Bilgiler

- Proje: SupplementAI
- İlk test tarihi: 05.12.2026
- Son güncelleme: 12.12.2026
- Test yöntemi: Otomatik işlevsel test ve kontrollü senaryo analizi
- Test aracı: Python unittest
- Programlama dili: Python
- Bilgi grafiği altyapısı: NetworkX
- Proje aşaması: Araştırma prototipi ve ön uygulama

### Test Edilen Modüller

- dataset_validator.py
- supplement_dataset_validator.py
- rule_validator.py
- food_component_validator.py
- graph_builder.py
- inference_engine.py
- conflict_resolution.py

## 2. Testin Amacı

SupplementAI projesinde geliştirilen bilgi grafiği ve
sembolik yapay zekâ tabanlı çıkarım mekanizmasının
tanımlanan işlevsel gereksinimlere uygunluğunun
değerlendirilmesi amaçlanmıştır.

Test çalışmaları kapsamında:

- Veri setlerinin yapısal bütünlüğü
- Bilgi grafiğinin oluşturulması
- Bilimsel etkileşim kurallarının değerlendirilmesi
- Koşullu sembolik çıkarım
- Bilinmeyen girdilerin kontrolü
- Eksik koşulların belirlenmesi
- Bilinmeyen bileşen miktarlarının yönetilmesi
- Bilimsel kaynakların korunması
- Karşıt yönlü etkileşim adaylarının belirlenmesi
- Belirsizliklerin açıklanması
- Klinik kullanım kısıtlamalarının korunması

incelenmiştir.

## 3. Test Ortamı

| Özellik | Kullanılan ortam |
|---|---|
| İşletim sistemi | Windows |
| Python sürümü | 3.14.10 |
| Geliştirme ortamı | Visual Studio Code |
| Bilgi grafiği | NetworkX |
| Veri işleme | Pandas |
| Test kütüphanesi | unittest |
| Sanal ortam | .venv |
| Sürüm kontrolü | Git |

Testler mevcut yerel geliştirme ortamında
gerçekleştirilmiştir.

Bağımsız bir bilgisayarda veya temiz GitHub klonu
üzerinde kurulum ve test çalışması henüz yapılmamıştır.

## 4. Veri ve Bilgi Grafiği Durumu

### 4.1. Veri Seti Özellikleri

| Ölçüt | Değer |
|---|---:|
| Seçilen besin sayısı | 15 |
| Seçilen takviye sayısı | 5 |
| Seçilen besin öğesi sayısı | 7 |
| Beklenen besin-besin öğesi kaydı | 105 |
| Mevcut besin-besin öğesi kaydı | 104 |
| Eksik kayıt | 1 |
| Besin verisi kapsama oranı | %99,05 |
| Takviye veri seti kimlik kapsamı | %100 |

Besin verisi kapsama oranı:

Kapsama oranı = (104 / 105) x 100

Kapsama oranı = %99,05

Eksik kayıt, pişmiş Atlantik somonuna ait
D vitamini miktarıdır.

Eksik veri sıfır miktar olarak değerlendirilmemektedir.

### 4.2. Bilgi Grafiğinin Gelişimi

| Ölçüt | 05.12.2026 | 12.12.2026 |
|---|---:|---:|
| Besin düğümü | 15 | 15 |
| Takviye düğümü | 5 | 5 |
| Bileşen düğümü | 12 | 12 |
| Toplam düğüm | 32 | 32 |
| USDA tabanlı bağlantı | 72 | 72 |
| Literatür tabanlı bağlantı | 0 | 6 |
| Etkileşim kuralı bağlantısı | 10 | 10 |
| Toplam bağlantı | 82 | 88 |

Bağlantı sayısındaki artış:

Artış oranı = ((88 - 82) / 82) x 100

Artış oranı = %7,32

Bu artış bilgi grafiğinin yapısal genişlemesini
göstermektedir. Bilimsel doğruluk veya çıkarım
performansındaki artış anlamına gelmemektedir.

## 5. Yapısal Doğrulama Sonuçları

### 5.1. Etkileşim Kuralları

| Ölçüt | Sonuç |
|---|---:|
| Toplam kural | 10 |
| Benzersiz kural kimliği | 10 |
| Yapısal olarak geçerli kural | 10 |
| Toplam yapısal hata | 0 |
| Kaynak doğrulaması bekleyen olarak işaretlenen | 0 |
| Uzman değerlendirmesi bekleyen | 10 |
| Yapısal doğrulama oranı | %100 |

İlk gün kaynak bilgisi tamamlanmamış olan R010
kuralının kaynak alanları ikinci gün güncellenmiştir.

Kaynak alanlarının tamamlanması, kaynakların bilimsel
geçerliliğinin bağımsız olarak doğrulandığı anlamına
gelmemektedir.

### 5.2. Besin-Bileşen İlişkileri

| Ölçüt | Sonuç |
|---|---:|
| Toplam ilişki | 6 |
| Benzersiz ilişki kimliği | 6 |
| Benzersiz besin-bileşen çifti | 6 |
| Yapısal olarak geçerli ilişki | 6 |
| Miktarı bilinmeyen ilişki | 6 |
| Eksik kaynak bilgisi | 0 |
| Uzman değerlendirmesi bekleyen | 6 |
| Toplam yapısal hata | 0 |
| Yapısal doğrulama oranı | %100 |

Literatür tabanlı ilişkiler:

| Kimlik | Besin | Bileşen |
|---|---|---|
| FCR001 | Demlenmiş siyah çay | Polifenol |
| FCR002 | Demlenmiş kahve | Polifenol |
| FCR003 | Sert kırmızı buğday | Fitat |
| FCR004 | Haşlanmış mercimek | Fitat |
| FCR005 | Badem | Fitat |
| FCR006 | Çiğ ıspanak | Oksalat |

Bu ilişkilerin miktar bilgileri bulunmamaktadır.

Bazı ilişkiler besin grubu düzeyindeki literatür
bilgilerine dayanmaktadır.

Bu nedenle ilişkiler üzerinden nicel emilim
tahmini gerçekleştirilmemektedir.

## 6. Birinci Gün Test Sonuçları

Test tarihi: 05.12.2026

Test edilen modül: inference_engine.py

| Test | Senaryo | Sonuç |
|---|---|---|
| T001 | Olumlu etkileşim | Başarılı |
| T002 | Potansiyel olumsuz etkileşim | Başarılı |
| T003 | D vitamini ve besinsel yağ | Başarılı |
| T004 | Eksik bilgi kontrolü | Başarılı |
| T005 | Bilinmeyen takviye | Başarılı |
| T006 | Bilinmeyen besin | Başarılı |
| T007 | Uygun olmayan koşul | Başarılı |
| T008 | Klinik kullanım izin kontrolü | Başarılı |

### Birinci Gün Test Özeti

- Toplam test: 8
- Başarılı test: 8
- Başarısız test: 0
- İşlevsel test başarı oranı: %100

İlk bilgi grafiği ve sembolik çıkarım prototipinin
temel işlevleri test edilmiştir.

## 7. İkinci Gün Test Çalışmaları

Test tarihi: 12.12.2026

İkinci gün bilgi grafiği genişletilmiş, sembolik
çıkarım motoru geliştirilmiş ve çoklu etkileşim
değerlendirme modülü oluşturulmuştur.

Mevcut sekiz testin yeni geliştirmelerden sonra
başarıyla çalışmaya devam ettiği regresyon testi
ile kontrol edilmiştir.

Ardından test kapsamı genişletilmiştir.

### 7.1. Sembolik Çıkarım Motoru Testleri

Test dosyası: tests/test_inference.py

| Test | Test senaryosu | Sonuç |
|---|---|---|
| T001 | Olumlu etkileşim | Başarılı |
| T002 | Potansiyel olumsuz etkileşim | Başarılı |
| T003 | D vitamini ve besinsel yağ | Başarılı |
| T004 | Eksik bilgi kontrolü | Başarılı |
| T005 | Bilinmeyen takviye | Başarılı |
| T006 | Bilinmeyen besin | Başarılı |
| T007 | Uygun olmayan koşul | Başarılı |
| T008 | Klinik kullanım güvenliği | Başarılı |
| T009 | Literatür tabanlı çıkarım | Başarılı |
| T010 | Bilinmeyen bileşen miktarı | Başarılı |
| T011 | USDA bileşen miktarı | Başarılı |
| T012 | Eksik koşulların tespiti | Başarılı |
| T013 | None değerinin eksik kabul edilmesi | Başarılı |
| T014 | Hem dışı demir alternatif koşulu | Başarılı |
| T015 | Hem demir alternatif koşulu | Başarılı |
| T016 | D2 vitamini formu | Başarılı |
| T017 | D3 vitamini formu | Başarılı |
| T018 | Çoklu etkileşim tespiti | Başarılı |
| T019 | Çıkarım zincirinin doğruluğu | Başarılı |
| T020 | İki aşamalı kaynak takibi | Başarılı |
| T021 | Belirsizlik ve sınırlamalar | Başarılı |
| T022 | Fizyolojik ilişki filtreleme | Başarılı |
| T023 | Besinsel kalsiyum kuralı filtreleme | Başarılı |
| T024 | Nicel tahmin güvenliği | Başarılı |
| T025 | Desteklenen kural bulunamaması | Başarılı |

Test çıktısı:

```text
Ran 25 tests in 0.027s

OK
```

### 7.2. Çoklu Etkileşim ve Çelişki Yönetimi Testleri

Test dosyası: tests/test_conflict_resolution.py

| Test | Test senaryosu | Sonuç |
|---|---|---|
| T026 | Karşıt etkileşimlerin tespiti | Başarılı |
| T027 | Olumlu etkileşim adayı | Başarılı |
| T028 | Olumsuz etkileşim adayı | Başarılı |
| T029 | Olası olumsuz etkileşim adayı | Başarılı |
| T030 | Yetersiz bilgi | Başarılı |
| T031 | Desteklenen kural bulunamaması | Başarılı |
| T032 | Bilinmeyen takviye | Başarılı |
| T033 | Bilinmeyen besin | Başarılı |
| T034 | Etkileşim sayılarının doğruluğu | Başarılı |
| T035 | Kural kimliklerinin korunması | Başarılı |
| T036 | Eksik koşulların birleştirilmesi | Başarılı |
| T037 | Belirsizliklerin korunması | Başarılı |
| T038 | Karşıt etkilerle birlikte eksik bilgi | Başarılı |
| T039 | Bilimsel kaynakların korunması | Başarılı |
| T040 | Genel güvenlik kısıtlamaları | Başarılı |

T026-T040 kimlikleri rapor içindeki genel test
numaralandırmasını ifade etmektedir.

İlgili Python test dosyasında bu testler
01-15 arasında numaralandırılmıştır.

## 8. Birleşik Otomatik Test Sonuçları

Bütün testler aşağıdaki komut kullanılarak
birlikte çalıştırılmıştır:

```powershell
python -m unittest discover -s tests -p "test_*.py" -v
```

Gerçek terminal çıktısı:

```text
Ran 40 tests in 0.065s

OK
```

| Test modülü | Toplam | Başarılı | Başarısız |
|---|---:|---:|---:|
| Sembolik çıkarım motoru | 25 | 25 | 0 |
| Çoklu etkileşim yönetimi | 15 | 15 | 0 |
| Genel toplam | 40 | 40 | 0 |

### 8.1. İşlevsel Test Başarı Oranı

Başarı oranı = (Başarılı test / Toplam test) x 100

Başarı oranı = (40 / 40) x 100

Başarı oranı = %100

### 8.2. Test Kapsamındaki Gelişim

| Ölçüt | Birinci gün | İkinci gün |
|---|---:|---:|
| Otomatik test sayısı | 8 | 40 |
| Başarılı test | 8 | 40 |
| Başarısız test | 0 | 0 |
| İşlevsel başarı oranı | %100 | %100 |

Test sayısındaki artış:

Artış oranı = ((40 - 8) / 8) x 100

Artış oranı = %400

Projenin otomatik test sayısı ilk güne göre
beş katına çıkarılmıştır.

Test sayısındaki artış, kod kapsama oranının
aynı oranda arttığı anlamına gelmemektedir.

Kod kapsama analizi henüz gerçekleştirilmemiştir.

### 8.3. Test Süresi

Son birleşik test çalıştırmasının unittest
tarafından raporlanan süresi 0,065 saniyedir.

Bu süre mevcut geliştirme ortamındaki tek
bir test çalıştırmasına aittir.

Bağımsız çıkarım gecikmesi, ölçeklenebilirlik
veya sistem performansı ölçümü değildir.

## 9. Sembolik Çıkarım Ön Uygulaması

Geliştirilen sembolik çıkarım motoru üç
kontrollü senaryo üzerinden çalıştırılmıştır.

### 9.1. Senaryo 1: Demir ve Portakal

Girdiler:

- Takviye: Demir
- Besin: Portakal
- Demir formu: non_heme
- Tüketim koşulu: together

Birinci çıkarım zinciri:

Portakal -> C Vitamini -> Demir

- Kural: R001
- Etkileşim yönü: positive
- Bileşen miktarı: 53,2 mg / 100 g
- Veri kökeni: USDA
- Sonuç: research_candidate

İkinci çıkarım zinciri:

Portakal -> Kalsiyum -> Demir

- Kural: R004
- Etkileşim yönü: potential_negative
- Bileşen miktarı: 40 mg / 100 g
- Veri kökeni: USDA
- Sonuç: research_candidate

Bilimsel kural kaynağı:

https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/

Gözlem:

Sistem aynı besin için iki farklı yönde
potansiyel etkileşim adayı oluşturmuştur.

Ancak portakalın kalsiyum içermesi tek başına
klinik açıdan anlamlı bir olumsuz etkileşim
bulunduğunu göstermemektedir.

### 9.2. Senaryo 2: Demir ve Siyah Çay

Girdiler:

- Takviye: Demir
- Besin: Demlenmiş siyah çay
- Demir formu: non_heme
- Tüketim koşulu: together
- Bileşen kapsamı: certain_polyphenols

Çıkarım zinciri:

Demlenmiş siyah çay -> Polifenol -> Demir

- Kural: R003
- Besin-bileşen ilişkisi: FCR001
- Etkileşim yönü: negative
- Veri kökeni: scientific_literature
- Bileşen miktarı: Bilinmiyor
- Sonuç: qualitative_research_candidate

Kural kaynağı:

https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/

Besin-bileşen ilişkisi için veri tabanında kayıtlı kaynak:

https://pubmed.ncbi.nlm.nih.gov/10999016/

Gözlem:

Sistem miktarı bilinmeyen bir bileşen üzerinden
nitel araştırma çıktısı oluşturmuştur.

Bileşen miktarı ve referans gramajı için
yapay bir sayısal değer üretilmemiştir.

Kaynakların bibliyografik ve bilimsel uygunluğu
ayrıca doğrulanmalıdır.

### 9.3. Senaryo 3: Demir ve Kahve

Girdiler:

- Takviye: Demir
- Besin: Demlenmiş kahve
- Demir formu: Belirtilmemiş
- Tüketim koşulu: Belirtilmemiş
- Bileşen kapsamı: Belirtilmemiş

Tespit edilen çıkarım zincirleri:

Demlenmiş kahve -> Kalsiyum -> Demir

Demlenmiş kahve -> Polifenol -> Demir

| Kural | Sonuç |
|---|---|
| R004 | insufficient_information |
| R003 | insufficient_information |

Eksik koşullar:

- iron_form
- consumption
- component_scope

Gözlem:

Sistem gerekli koşullar sağlanmadığında
kesin bir etkileşim sonucu üretmemiştir.

### 9.4. Çıkarım Sonuçlarının Dağılımı

| Çıkarım durumu | Sayı |
|---|---:|
| research_candidate | 2 |
| qualitative_research_candidate | 1 |
| insufficient_information | 2 |
| Toplam | 5 |

Üç kontrollü senaryodan toplam beş
çıkarım sonucu elde edilmiştir.

Bu dağılım gerçek kullanıcı popülasyonundaki
etkileşim sıklığını temsil etmemektedir.

## 10. Çoklu Etkileşim Ön Uygulaması

Çoklu etkileşim ve çelişki yönetimi modülü
beş kontrollü senaryo ile değerlendirilmiştir.

| Senaryo | Beklenen çıktı | Gözlenen çıktı | Sonuç |
|---|---|---|---|
| Demir - Portakal | conflicting_interactions | conflicting_interactions | Başarılı |
| Demir - Siyah çay | negative_candidate | negative_candidate | Başarılı |
| Demir - Kahve | insufficient_information | insufficient_information | Başarılı |
| D Vitamini - Zeytinyağı | positive_candidate | positive_candidate | Başarılı |
| Magnezyum - Portakal | no_supported_rule | no_supported_rule | Başarılı |

### 10.1. Karşıt Yönlü Etkileşim Yönetimi

Demir ve portakal senaryosunda:

- Olumlu etkileşim adayı: 1
- Olası olumsuz etkileşim adayı: 1
- Toplam etkileşim adayı: 2
- Karşıt etkileşim tespiti: True
- Net etki: undetermined

Sistem karşıt yönlü etkileşim adaylarını
tespit etmiş ancak hangi etkinin baskın
olduğuna ilişkin kesin sonuç üretmemiştir.

### 10.2. Belirsizlik Yönetimi

Demir ve kahve senaryosunda iki etkileşim
adayının koşullarının eksik olduğu belirlenmiştir.

Sistem eksik koşulları birleştirerek
insufficient_information çıktısı üretmiştir.

### 10.3. Desteklenen Kural Bulunamaması

Magnezyum ve portakal senaryosunda mevcut
bilgi grafiğinde desteklenen bir etkileşim
kuralı bulunamamıştır.

Sistem, kural bulunmamasının etkileşim
olmadığını kanıtlamadığına ilişkin
açıklama üretmiştir.

### 10.4. Güvenlik Kısıtlamaları

Beş senaryonun tamamında:

- net_effect: undetermined
- quantitative_prediction_allowed: False
- clinical_use_allowed: False

değerleri elde edilmiştir.

Bu sonuçlar güvenlik kısıtlamalarının
incelenen senaryolarda korunduğunu
göstermektedir.

Klinik güvenliğin bağımsız olarak
kanıtlandığı anlamına gelmemektedir.

## 11. Kontrollü Sentetik Test Girdileri

Bazı sınır durumlarının test edilmesi amacıyla
kontrollü sentetik girdiler kullanılmıştır.

### 11.1. Fizyolojik İlişki Filtreleme

T022 testinde bilgi grafiğinin geçici bir
kopyasına yapay bir besin-bileşen bağlantısı
eklenmiştir.

Amaç, fizyolojik bir ilişkinin yanlışlıkla
tüketim etkileşimi olarak değerlendirilmesini
önleyen mekanizmayı test etmektir.

Orijinal bilgi grafiği değiştirilmemiştir.

### 11.2. Karşıt Etkilerle Birlikte Eksik Bilgi

T038 testinde çıkarım sonuçlarına kontrollü
bir sentetik kural eklenmiştir.

Amaç, karşıt yönlü etkileşim adayları ile
eksik bilginin aynı anda bulunduğu durumda
algoritmanın belirsizlikleri koruyup
korumadığını değerlendirmektir.

Sentetik kural gerçek bilimsel kural
tabanına eklenmemiştir.

## 12. Ön Bulguların Değerlendirilmesi

Gerçekleştirilen testler sonucunda:

1. Bilgi grafiğinin yapısal olarak
   genişletilebildiği gözlenmiştir.

2. USDA ve literatür tabanlı ilişkilerin
   aynı graf yapısında temsil edilebildiği
   gösterilmiştir.

3. Sembolik çıkarım motorunun birden fazla
   çıkarım yolunu değerlendirebildiği
   gözlenmiştir.

4. Bilinmeyen bileşen miktarlarının
   sayısal değer üretilmeden yönetilebildiği
   gösterilmiştir.

5. Eksik koşulların tespit edilerek
   sonuçlara yansıtılabildiği gözlenmiştir.

6. Karşıt yönlü etkileşim adaylarının
   belirlenebildiği gösterilmiştir.

7. Bilimsel kaynak bilgilerinin çıkarım
   ve genel değerlendirme sonuçlarında
   korunabildiği gözlenmiştir.

8. İncelenen senaryolarda nicel tahmin
   ve klinik kullanım kısıtlamalarının
   korunduğu belirlenmiştir.

9. Toplam 40 otomatik işlevsel testin
   tamamında beklenen yazılım davranışı
   elde edilmiştir.

Bu bulgular prototipin teknik ve işlevsel
özelliklerine ilişkin ön sonuçlardır.

## 13. Mevcut Sınırlamalar

- On etkileşim kuralı uzman değerlendirmesi
  beklemektedir.

- Altı literatür tabanlı besin-bileşen
  ilişkisi uzman değerlendirmesi beklemektedir.

- Literatür tabanlı bileşenlerin miktarları
  bilinmemektedir.

- Bazı ilişkiler besin grubu düzeyindeki
  kanıtlara dayanmaktadır.

- Besin veri setinde bir besin öğesi
  kaydı eksiktir.

- Kaynakların bağımsız bilimsel ve
  bibliyografik doğrulaması tamamlanmamıştır.

- Klinik açıdan anlamlı miktar eşikleri
  henüz tanımlanmamıştır.

- Doz ve tüketim zamanı hesaplamaları
  tamamlanmamıştır.

- Karşıt yönlü etkilerin net biyolojik
  sonucu hesaplanmamaktadır.

- Alternatif koşul değerlendirmesi
  sınırlı sayıda tanımlı formu kapsamaktadır.

- Bazı kurallar fizyolojik veya farklı
  tüketim kapsamlarına ait olduğundan
  mevcut besin-takviye çıkarım modunda
  kullanılmamaktadır.

- Bağımsız referans veri seti ile
  bilimsel doğruluk ölçülmemiştir.

- Kod kapsama analizi gerçekleştirilmemiştir.

- Performans ve ölçeklenebilirlik
  değerlendirmesi tamamlanmamıştır.

- Klinik doğrulama gerçekleştirilmemiştir.

- İşlevsel test başarısı bilimsel veya
  klinik doğruluk anlamına gelmemektedir.

- Sistem tıbbi tavsiye amacıyla kullanılamaz.

## 14. Gelecek Test Çalışmaları

- Otomatik test sayısının en az 100'e çıkarılması.
- Etkileşim kurallarının 25-30 kurala genişletilmesi.
- Bilimsel kaynakların ayrıntılı doğrulanması.
- Uzman değerlendirmelerinin gerçekleştirilmesi.
- Bağımsız referans test veri setinin oluşturulması.
- Kod kapsama analizinin gerçekleştirilmesi.
- Zaman ve miktar temelli çıkarımların test edilmesi.
- Daha kapsamlı sınır durumlarının değerlendirilmesi.
- Doğrudan kural eşleştirme ve bilgi grafiği
  tabanlı çıkarım yöntemlerinin karşılaştırılması.
- Precision, Recall ve F1 metriklerinin hesaplanması.
- Çıkarım süresi ve ölçeklenebilirlik ölçümleri.
- API entegrasyon testlerinin gerçekleştirilmesi.
- Mobil uygulama testlerinin gerçekleştirilmesi.

Precision, Recall ve F1 ölçümleri için
bağımsız referans etiketlerine ihtiyaç bulunmaktadır.

Mevcut otomatik test başarı oranı bu metriklerin
yerine kullanılmayacaktır.

## 15. Sonuç

SupplementAI projesinin ilk geliştirme aşamasında
32 düğüm ve 82 bağlantıdan oluşan bir bilgi grafiği
oluşturulmuş ve sekiz otomatik işlevsel test
başarıyla gerçekleştirilmiştir.

İkinci geliştirme gününde altı literatür tabanlı
besin-bileşen ilişkisi eklenerek bilgi grafiğinin
bağlantı sayısı 88'e yükseltilmiştir.

Sembolik çıkarım motoruna gelişmiş belirsizlik
yönetimi, alternatif koşul değerlendirmesi ve
iki aşamalı kaynak takibi özellikleri eklenmiştir.

Ayrıca çoklu etkileşim ve çelişki yönetimi
modülü geliştirilmiştir.

Toplam 40 otomatik işlevsel testin tamamı
başarıyla sonuçlanmıştır.

Gerçekleştirilen ön uygulama çalışmaları,
sistemin tanımlanan teknik gereksinimlere
uygun davranabildiğini göstermektedir.

Bilimsel doğruluk, klinik geçerlilik ve
genellenebilirlik için bağımsız doğrulama,
uzman değerlendirmesi ve karşılaştırmalı
deneysel çalışmalara ihtiyaç bulunmaktadır.

---

SupplementAI - Yazılım Test Raporu

Son güncelleme: 12.12.2026