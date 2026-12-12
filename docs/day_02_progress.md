# SupplementAI – İkinci Gün İlerleme Raporu

## 1. Genel Bilgiler

- Tarih: 12.12.2026
- Geliştirme günü: 2
- Proje: SupplementAI
- Proje türü: TÜBİTAK 2209-A Araştırma Projesi
- Aşama: Bilgi grafiğinin genişletilmesi ve sembolik çıkarım

## 2. Günün Amacı

İlk geliştirme gününde oluşturulan bilgi grafiğinin
genişletilmesi, bilimsel literatür tabanlı ilişkilerin
sisteme dahil edilmesi, sembolik çıkarım mekanizmasının
geliştirilmesi ve otomatik test kapsamının artırılması
amaçlanmıştır.

## 3. Gerçekleştirilen Çalışmalar

### 3.1. Bilimsel Kural Tabanının Güncellenmesi

- R010 etkileşim kuralının kaynak bilgileri güncellendi.
- Kural koşulları ve bilimsel sınırlamalar düzenlendi.
- On etkileşim kuralının yapısal doğrulaması gerçekleştirildi.
- Eksik kaynak alanı bulunan kural sayısı sıfıra indirildi.
- Uzman değerlendirmesi gereksinimi korundu.

### 3.2. Literatür Tabanlı Besin-Bileşen İlişkileri

USDA veri setinde doğrudan miktar bilgisi bulunmayan
bazı bileşenler için literatür tabanlı ilişki dosyası
oluşturuldu.

Eklenen ilişkiler:

| Besin | Bileşen |
|---|---|
| Demlenmiş siyah çay | Polifenol |
| Demlenmiş kahve | Polifenol |
| Sert kırmızı buğday | Fitat |
| Haşlanmış mercimek | Fitat |
| Badem | Fitat |
| Çiğ ıspanak | Oksalat |

Her ilişki için kaynak bilgisi, kanıt türü,
bilimsel sınırlamalar ve uzman değerlendirme
durumu tanımlandı.

Miktarı bilinmeyen bileşenlere yapay sayısal
değer atanmadı.

### 3.3. Besin-Bileşen Doğrulama Modülü

food_component_validator.py modülü oluşturuldu.

Modül kapsamında:

- Benzersiz ilişki kimliği kontrolü
- Besin kimliği doğrulaması
- Bileşen kontrolü
- Tekrarlanan ilişki kontrolü
- Kaynak alanlarının kontrolü
- Miktar ve birim kontrolü
- Uzman değerlendirme durumu kontrolü

gerçekleştirildi.

Altı ilişkinin tamamı yapısal doğrulamadan geçti.

### 3.4. Bilgi Grafiğinin Genişletilmesi

Mevcut bilgi grafiğine altı literatür tabanlı
besin-bileşen ilişkisi eklendi.

| Ölçüt | Önceki | Güncel |
|---|---:|---:|
| Besin düğümü | 15 | 15 |
| Takviye düğümü | 5 | 5 |
| Bileşen düğümü | 12 | 12 |
| Toplam düğüm | 32 | 32 |
| USDA bağlantısı | 72 | 72 |
| Literatür bağlantısı | 0 | 6 |
| Etkileşim kuralı | 10 | 10 |
| Toplam bağlantı | 82 | 88 |

Bilgi grafiğinin bağlantı sayısı %7,32 artırıldı.

### 3.5. Sembolik Yapay Zekâ Motorunun Geliştirilmesi

inference_engine.py modülü güncellendi.

Eklenen ve geliştirilen özellikler:

- Alternatif takviye formlarının değerlendirilmesi
- Eksik koşulların belirlenmesi
- Bilinmeyen bileşen miktarlarının yönetilmesi
- Literatür tabanlı çıkarım
- İki aşamalı bilimsel kaynak takibi
- Kanıt türlerinin korunması
- Bilimsel sınırlamaların açıklanması
- Uzman değerlendirme durumunun aktarılması
- Fizyolojik ilişkilerin filtrelenmesi
- Nicel tahmin ve klinik kullanım kısıtlamaları

### 3.6. Çoklu Etkileşim ve Çelişki Yönetimi

conflict_resolution.py modülü oluşturuldu.

Modül, aynı besin ve takviye çifti için elde edilen
birden fazla çıkarım sonucunu birlikte değerlendirmektedir.

Algoritma aşağıdaki durumları sınıflandırmaktadır:

- Olumlu etkileşim adayı
- Olumsuz etkileşim adayı
- Olası olumsuz etkileşim adayı
- Karşıt yönlü etkileşim adayları
- Yetersiz bilgi
- Desteklenen kural bulunamaması
- Geçersiz girdi

Yeterli bilimsel kanıt bulunmadığında net biyolojik
etki hesaplanmamaktadır.

## 4. Otomatik Test Çalışmaları

İlk gün gerçekleştirilen sekiz otomatik test,
yeni geliştirmeler sonrasında tekrar çalıştırıldı.

Ardından sembolik çıkarım testleri 25'e çıkarıldı.

Çoklu etkileşim yönetimi modülü için ayrıca
15 otomatik test oluşturuldu.

| Test modülü | Toplam | Başarılı | Başarısız |
|---|---:|---:|---:|
| Sembolik çıkarım | 25 | 25 | 0 |
| Çoklu etkileşim yönetimi | 15 | 15 | 0 |
| Toplam | 40 | 40 | 0 |

Birleşik test çıktısı:

Ran 40 tests in 0.065s

OK

İşlevsel test başarı oranı: %100

Otomatik test sayısı ilk güne göre beş katına
çıkarılmıştır.

Bu sonuç bilimsel doğruluk veya klinik
geçerlilik ölçümü değildir.

## 5. Ön Uygulama Bulguları

Beş kontrollü senaryo üzerinden çoklu etkileşim
değerlendirmesi gerçekleştirilmiştir.

| Senaryo | Gözlenen sistem çıktısı |
|---|---|
| Demir - Portakal | conflicting_interactions |
| Demir - Siyah çay | negative_candidate |
| Demir - Kahve | insufficient_information |
| D Vitamini - Zeytinyağı | positive_candidate |
| Magnezyum - Portakal | no_supported_rule |

Beş senaryonun tamamında tanımlanan yazılım
davranışı elde edilmiştir.

### Önemli Ön Bulgu

Demir ve portakal senaryosunda sistem iki farklı
çıkarım yolu belirlemiştir:

Portakal -> C Vitamini -> Demir

Portakal -> Kalsiyum -> Demir

Birinci yol olumlu, ikinci yol ise olası olumsuz
etkileşim adayı olarak sınıflandırılmıştır.

Ancak kalsiyumun besinde bulunması tek başına
klinik açıdan anlamlı bir olumsuz etkiyi
kanıtlamamaktadır.

Sistem bu nedenle net etkiyi belirlenemedi
olarak raporlamıştır.

## 6. Güncel Proje Ölçütleri

| Ölçüt | Sonuç |
|---|---:|
| Besin sayısı | 15 |
| Takviye sayısı | 5 |
| Temizlenmiş besin kaydı | 104 |
| Besin verisi kapsama oranı | %99,05 |
| Etkileşim kuralı | 10 |
| Literatür tabanlı ilişki | 6 |
| Bilgi grafiği düğümü | 32 |
| Bilgi grafiği bağlantısı | 88 |
| Yapısal kural doğrulaması | %100 |
| Yapısal ilişki doğrulaması | %100 |
| Başarılı otomatik test | 40 |
| Başarısız otomatik test | 0 |
| İşlevsel test başarı oranı | %100 |

## 7. Oluşturulan Dosyalar

- backend/food_component_validator.py
- backend/conflict_resolution.py
- data/food_component_relations.json
- tests/test_conflict_resolution.py
- docs/day_02_progress.md

## 8. Güncellenen Dosyalar

- backend/graph_builder.py
- backend/inference_engine.py
- data/interaction_rules.json
- tests/test_inference.py
- docs/test_report.md
- README.md

## 9. Karşılaşılan Sınırlamalar ve Alınan Önlemler

### Bileşen miktarlarının bilinmemesi

Literatür tabanlı altı ilişkinin miktar bilgisi
bulunmamaktadır.

Çözüm yaklaşımı:

Miktarlar bilinmiyor olarak temsil edilmiş,
nicel emilim tahmini engellenmiştir.

### Karşıt yönlü etkileşim adayları

Aynı besin üzerinden farklı yönlerde etkileşim
adayları elde edilebilmektedir.

Çözüm yaklaşımı:

Çoklu etkileşim yönetimi modülü geliştirilmiş,
net biyolojik etki hesaplanmamıştır.

### Eksik tüketim koşulları

Bazı kuralların değerlendirilmesi için gerekli
takviye formu veya tüketim koşulu bilinmemektedir.

Çözüm yaklaşımı:

Eksik koşullar belirlenerek yetersiz bilgi
durumu oluşturulmuştur.

### Bilimsel doğrulama gereksinimi

On etkileşim kuralı ve altı literatür ilişkisi
uzman değerlendirmesi beklemektedir.

Kaynakların bağımsız bibliyografik ve bilimsel
doğrulaması henüz tamamlanmamıştır.

### Veri paylaşımı

iDISK kaynaklı veri dosyalarının paylaşım
koşulları henüz kesinleştirilmemiştir.

Bu dosyalar GitHub deposunun dışında tutulmaktadır.

## 10. Sonraki Geliştirme Aşaması

- Bilimsel kaynakların ayrıntılı doğrulanması
- Etkileşim kurallarının kapsamının genişletilmesi
- Bağımsız referans test senaryolarının hazırlanması
- Otomatik test sayısının artırılması
- Karşılaştırmalı çıkarım deneylerinin tasarlanması
- Streamlit araştırma prototipinin geliştirilmesi
- Akademik materyal ve yöntem bölümünün hazırlanması
- Ön uygulama ve ilk bulgular bölümünün hazırlanması
- Proje sunumunun hazırlanması

## 11. Akademik Değerlendirme

İkinci geliştirme gününde projenin veri temsili,
sembolik çıkarım, açıklanabilirlik ve belirsizlik
yönetimi özellikleri geliştirilmiştir.

Bilgi grafiği genişletilmiş ve karşıt yönlü
etkileşim adaylarını değerlendiren bir modül
oluşturulmuştur.

Toplam 40 otomatik işlevsel test başarıyla
tamamlanmıştır.

Elde edilen sonuçlar araştırma prototipinin
teknik işlevlerine ilişkin ön bulgulardır.

Bilimsel doğruluk, klinik geçerlilik ve
genellenebilirlik için ek değerlendirmeler
gerekmektedir.

## 12. Gün Sonu Durumu

- [x] Bilimsel kural kaynak alanlarının güncellenmesi
- [x] Literatür tabanlı ilişkilerin oluşturulması
- [x] İlişki doğrulama modülünün geliştirilmesi
- [x] Bilgi grafiğinin genişletilmesi
- [x] Sembolik çıkarım motorunun geliştirilmesi
- [x] Çoklu etkileşim yönetiminin geliştirilmesi
- [x] 40 otomatik testin başarıyla tamamlanması
- [x] README dosyasının güncellenmesi
- [x] Yazılım test raporunun güncellenmesi
- [x] İkinci gün ilerleme raporunun hazırlanması
- [ ] GitHub güncellemesi
- [ ] Akademik danışmana ilerleme raporunun iletilmesi

---

SupplementAI - İkinci Gün İlerleme Raporu

12.12.2026