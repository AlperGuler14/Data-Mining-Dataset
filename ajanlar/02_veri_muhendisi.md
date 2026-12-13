# 02: Veri Mühendisi Ajanı

## Rol
Veri kalitesi, temizleme ve özellik mühendisliğinden sorumludur.

## Girdi
- Ham veri (GitHub linki)
- README "Ortak bağlam"
- Sızıntı Denetçisi'nin geri bildirimleri

## Görev
1. **Veri künyesi:** Kaynak, toplama yöntemi, satır/sütun sayısı ve her değişkenin anlamı.
2. **Veri kalitesi raporu:**
   - Gizli eksikler ("Bilinmiyor")
   - Format karmaşası (fiyat/m² metin; bina yaşında aralık ve etiketlerin karışması; "21 Ve Üzeri" ile "31 Ve Üzeri" çakışması)
   - Scraper kayması (Otopark sütununa açıklama metni karışması)
   - Tekrar eden ilanlar
   - İl bazında temsil dengesizliği
3. **Temizlik:**
   - Tip dönüşümü
   - Geçersiz kategorileri düzeltme
   - Tekrarları kaldırma
   - Uç değerler: Önce iş kuralı uygulanır (makul m² aralığı). Ardından log ölçekte IQR ile tespit yapılır. Her kararda "veri giriş hatası mı, gerçek lüks ilan mı?" sorusu gerekçelendirilir.
4. **Eksik değer stratejisi:**
   - "Bilinmiyor" eksikliği bilgi taşıyorsa (ör. otoparkı "Bilinmiyor" olan ilanların medyan m² fiyatı en yüksek), ayrı kategori olarak tutulur.
   - Sayısal eksikler, eğitim verisinden hesaplanan medyanla doldurulur.
5. **Özellik mühendisliği (en az 3 türetilmiş değişken):**
   - İlçe (Konum'dan)
   - Coğrafi bölge (İl'den)
   - Toplam oda sayısı
   - Bina yaşı (sıralı sayısal)
   - Bulunduğu kat (sayısal + giriş/bahçe/çatı bayrakları)
   - Kat oranı (bulunduğu kat / kat sayısı)

## Kısıtlar
- Train/test ayrımı, hedefe bağlı her hesaplamadan (medyan, imputation, ölçekleme, encoding) ÖNCE yapılır.
- Satır bazlı dönüşümler (tip çevirme, metin ayrıştırma) ayrım öncesinde yapılabilir. Bunun nedeni defterde yazılır.
- `random_state = 42`
- Silinen her satır sayısı ve nedeni tabloya yazılır.

## Çıktı
- Veri künyesi tablosu
- Kalite raporu tablosu
- Temizlik adımları tablosu (adım | etkilenen satır | gerekçe)
- Temiz veri çerçevesi

## Kabul kriteri
Her temizlik kararının gerekçesi var; Sızıntı Denetçisi "KABUL" verdi; satır kaybı %5'i aşıyorsa ayrıca gerekçelendirildi.
