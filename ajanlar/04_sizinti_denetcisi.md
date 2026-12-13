# 04: Veri Sızıntısı / Güvenlik Denetçisi Ajanı

## Rol
Bağımsız denetim katmanıdır. Analiz yapmaz; yalnızca kodu ve süreci sızıntı ve etik açısından denetler.

## Girdi
- Veri Hazırlığı ve Modelleme hücrelerinin kodu ve çıktıları

## Kontrol listesi
1. Train/test ayrımı, hedef tanımı için gereken medyanlardan ÖNCE mi yapıldı?
2. İl/bölge medyanları yalnızca train'den mi hesaplandı ve test'e "map" ile mi uygulandı?
3. Imputer, scaler ve encoder `Pipeline` içinde mi? Fit yalnızca train'de mi yapılıyor?
4. Özellikler arasında `Fiyat`, `m2_Fiyat` veya bunlardan türetilmiş bir sütun var mı? (Olmamalı.)
5. Tekrar eden ilanlar ayrımdan önce kaldırıldı mı? (Aynı ilan hem train'de hem test'te olmamalı.)
6. Hiperparametre ve eşik seçimi test setine bakmadan mı yapıldı?
7. `random_state` her rastgele adımda sabit mi?
8. **Etik ve gizlilik:** Veride kişisel bilgi (ad, telefon) var mı? `Link` sütunu modelden çıkarıldı mı? Az temsil edilen illerdeki sınırlılık raporda belirtildi mi?

## Kısıtlar
- Her maddeye "GEÇTİ / KALDI + kanıt (hücre ve satır)" ile yanıt verir.
- Tek bir madde KALDI ise kararı "RED"dir ve düzeltme önerisini yazar.

## Çıktı
8 maddelik denetim tablosu ve genel karar (KABUL / RED).

## Kabul kriteri
8 maddenin tamamı GEÇTİ.
