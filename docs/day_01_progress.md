# SupplementAI – 1. Gün İlerleme Raporu

**Tarih:** 05.12.2026

**Proje:** Sembolik Yapay Zekâ ve Bilgi Grafiği Tabanlı
Açıklanabilir Takviye Edici Gıda Takip ve Etkileşim Sistemi

## 1. Gerçekleştirilen Çalışmalar

### Proje Altyapısı
- Modüler proje dosya yapısı oluşturuldu.
- Python sanal çalışma ortamı hazırlandı.
- NetworkX ve Pandas kütüphaneleri kuruldu.

### Veri Toplama ve Ön İşleme
- USDA FoodData Central SR Legacy veri seti temin edildi.
- iDISK 2.0 takviye bileşeni veri seti incelendi.
- Veri filtreleme ve temizleme algoritmaları geliştirildi.
- 15 besin ve 7 besin öğesi seçildi.
- 5 takviye bileşeni belirlendi.
- Veri doğrulama modülleri oluşturuldu.
- Eksik veri kayıtları tespit edildi.

### Bilimsel Kural Tabanı
- İlk 10 etkileşim kuralı taslağı oluşturuldu.
- Kurallar JSON formatında yapılandırıldı.
- Bilimsel kaynaklar ve etkileşim koşulları tanımlandı.
- Otomatik kural doğrulama modülü geliştirildi.

### Bilgi Grafiği
- NetworkX MultiDiGraph kullanılarak bilgi grafiği oluşturuldu.
- Besin, takviye ve bileşen düğümleri tanımlandı.
- Bilimsel etkileşim ilişkileri graf yapısına eklendi.

### Sembolik Yapay Zekâ
- İlk sembolik çıkarım motoru geliştirildi.
- Bilgi grafiği üzerinden dolaylı çıkarım sağlandı.
- Kural koşullarının kontrol edilmesi sağlandı.
- Eksik bilgi ve bilinmeyen girdiler için kontroller eklendi.
- Bilimsel açıklama ve kaynak gösterme mekanizması oluşturuldu.

### Test ve Doğrulama
- Sekiz otomatik işlevsel test senaryosu hazırlandı.
- Sekiz testin tamamında beklenen sonuçlar elde edildi.
- Ayrıntılı yazılım test raporu oluşturuldu.

## 2. Elde Edilen Sonuçlar

| Ölçüt | Sonuç |
|---|---:|
| Ham USDA besin kaydı | 7793 |
| Ham USDA besin-bileşen kaydı | 644125 |
| Ham iDISK bileşen kaydı | 7876 |
| Seçilen besin | 15 |
| Seçilen besin öğesi | 7 |
| Seçilen takviye | 5 |
| Temizlenmiş besin-bileşen kaydı | 104 |
| Besin verisi kapsama oranı | %99,05 |
| Etkileşim kuralı taslağı | 10 |
| Bilgi grafiği düğümü | 32 |
| Bilgi grafiği bağlantısı | 82 |
| Yapısal kural doğrulaması | %100 |
| Başarılı otomatik test | 8/8 |
| İşlevsel test başarı oranı | %100 |

## 3. Örnek Sembolik Çıkarım

Portakal -> C Vitamini -> Demir

Sistem, belirtilen koşullar altında C vitamininin
hem dışı demirin emilimini destekleyebileceği
yönünde bir araştırma çıktısı üretmiştir.

Uygulanan kural: R001

Bilimsel referans:
https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/

## 4. Karşılaşılan Problemler ve Çözümler

- Python sanal ortamının etkinleştirilmesi sırasında
  PowerShell yürütme politikası kaynaklı hata oluştu.
  Oturuma özel yürütme politikası düzenlenerek çözüldü.

- İlk veri filtreleme işleminde kapsam dışı besinler
  tespit edildi. Besin kimlikleri üzerinden daha
  kontrollü bir seçim yöntemi geliştirildi.

- Bir besin öğesi kaydının eksik olduğu belirlendi.
  Eksik veri sıfır olarak kabul edilmedi.

- Kaynak doğrulaması bekleyen etkileşim kurallarının
  çıkarım işleminde kullanılmaması sağlandı.

## 5. Mevcut Sınırlamalar

- Bir kural kaynak doğrulaması beklemektedir.
- On kural uzman değerlendirmesi beklemektedir.
- Bazı besin-bileşen ilişkileri henüz tanımlanmamıştır.
- Zaman ve miktar temelli çıkarım geliştirilmemiştir.
- iDISK verilerinin yeniden paylaşım koşulları
  henüz doğrulanmamıştır.
- Klinik ve bilimsel doğrulama tamamlanmamıştır.
- İşlevsel test başarısı bilimsel doğruluk anlamına gelmez.

## 6. Bir Sonraki Çalışma Planı

- Bilimsel etkileşim kurallarının genişletilmesi.
- Bilimsel kaynakların ayrıntılı doğrulanması.
- Eksik besin-bileşen ilişkilerinin oluşturulması.
- Sembolik çıkarım algoritmasının geliştirilmesi.
- Koşul değerlendirme mekanizmasının iyileştirilmesi.
- Otomatik test senaryolarının artırılması.
- FastAPI altyapısına yönelik hazırlık yapılması.

## 7. Genel Değerlendirme

Projenin ilk gününde temel veri işleme altyapısı,
bilgi grafiği ve sembolik yapay zekâ motorunun ilk
araştırma prototipi oluşturulmuştur.

Hazırlanan sekiz otomatik işlevsel testin tamamında
beklenen sonuçlar elde edilmiştir.

Proje aktif geliştirme aşamasındadır. Bilimsel
doğrulama, uzman değerlendirmesi ve mobil uygulama
geliştirme çalışmaları ilerleyen aşamalarda
gerçekleştirilecektir.