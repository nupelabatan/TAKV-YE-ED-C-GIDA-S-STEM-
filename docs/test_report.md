# SupplementAI – Yazılım Test Raporu

## 1. Genel Bilgiler

- Test tarihi: 05.12.2026
- Proje: SupplementAI
- Test edilen modül: inference_engine.py
- Test yöntemi: Otomatik işlevsel test
- Test aracı: Python unittest
- Programlama dili: Python
- Bilgi grafiği altyapısı: NetworkX

## 2. Testin Amacı

Sembolik yapay zekâ motorunun bilgi grafiği üzerinden
çıkarım yapma, etkileşim kurallarını değerlendirme,
eksik bilgileri belirleme ve bilinmeyen girdileri
kontrol etme yeteneklerinin test edilmesi amaçlanmıştır.

## 3. Test Ortamı

- Python 3.14.10
- Visual Studio Code
- NetworkX
- Pandas
- Windows
- Python sanal ortamı (.venv)

## 4. Veri ve Bilgi Grafiği Durumu

| Ölçüt | Değer |
|---|---:|
| Besin sayısı | 15 |
| Takviye sayısı | 5 |
| Bileşen sayısı | 12 |
| Toplam düğüm sayısı | 32 |
| Toplam bağlantı sayısı | 82 |
| Etkileşim kuralı sayısı | 10 |
| Besin verisi kapsama oranı | %99,05 |
| Yapısal kural doğrulaması | %100 |

## 5. Test Senaryoları ve Sonuçları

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

## 6. Test Başarı Oranı

- Toplam test sayısı: 8
- Başarılı test sayısı: 8
- Başarısız test sayısı: 0
- İşlevsel test başarı oranı: %100

Başarı oranı = (Başarılı test / Toplam test) x 100

## 7. Örnek Sembolik Çıkarım

Girdi:
- Takviye: Demir
- Besin: Portakal
- Demir formu: Hem dışı demir
- Tüketim koşulu: Birlikte tüketim

Çıkarım zinciri:

Portakal -> C Vitamini -> Demir

Uygulanan kural: R001

Araştırma çıktısı:
C vitamini hem dışı demirin emilimini destekleyebilir.

Bilimsel referans:
https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/

## 8. Mevcut Sınırlamalar

- Bir etkileşim kuralı kaynak doğrulaması beklemektedir.
- On etkileşim kuralı uzman değerlendirmesi beklemektedir.
- Besin veri setinde bir besin öğesi kaydı eksiktir.
- Bazı besin-bileşen ilişkileri henüz oluşturulmamıştır.
- Doz ve tüketim zamanı hesaplamaları tamamlanmamıştır.
- Kural koşulları birebir eşleştirme ile değerlendirilmektedir.
- Klinik doğrulama gerçekleştirilmemiştir.
- Test başarısı bilimsel doğruluk anlamına gelmemektedir.
- Sistem tıbbi tavsiye amacıyla kullanılamaz.

## 9. Gelecek Test Çalışmaları

- Test senaryolarının en az 100'e çıkarılması.
- Etkileşim kurallarının 25-30 kurala genişletilmesi.
- Bilimsel kaynakların ayrıntılı doğrulanması.
- Uzman değerlendirmelerinin gerçekleştirilmesi.
- Çelişkili kuralların test edilmesi.
- Zaman ve miktar temelli çıkarımların test edilmesi.
- Doğrudan kural eşleştirme ve bilgi grafiği
  tabanlı çıkarım yöntemlerinin karşılaştırılması.
- Precision, Recall ve F1 metriklerinin hesaplanması.

## 10. Sonuç

SupplementAI projesinin ilk sembolik yapay zekâ
prototipi oluşturulmuş ve sekiz otomatik işlevsel
test senaryosunun tamamında beklenen sonuçlar
elde edilmiştir.

Bilgi grafiği tabanlı çıkarım mekanizmasının temel
işlevleri doğrulanmıştır. Bilimsel doğruluk,
klinik geçerlilik ve genellenebilirlik için ek
doğrulama çalışmalarına ihtiyaç bulunmaktadır.