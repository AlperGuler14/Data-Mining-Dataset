# Sızıntı Denetçisi: Denetim Raporu (Tur 1)
**Denetlenen:** `20220305027_AlperGuler_YBS416_Proje.ipynb`, 20 kod hücresi, Run all hatasız (~2 dk)

| # | Kontrol | Sonuç | Kanıt |
|---|---|---|---|
| 1 | Ayrım, hedef medyanlarından önce mi? | GEÇTİ | Bölüm 4.2: önce `train_test_split`, sonra `il_medyan` hesaplanıyor |
| 2 | Medyanlar yalnızca train'den mi, test'e map ile mi uygulanıyor? | GEÇTİ | `referans_medyan()` train'den hesaplanan `il_medyan` ve `bolge_medyan` serilerini kullanıyor |
| 3 | Imputer / scaler / encoder Pipeline içinde, fit sadece train'de mi? | GEÇTİ | Bölüm 4.3 `ColumnTransformer` → `Pipeline`; GridSearchCV her katta yeniden fit ediyor |
| 4 | Fiyattan türeyen sütun özelliklerde var mı? | GEÇTİ | `assert` satırı: Fiyat, Fiyat_TL, m2_Fiyat, Referans_Medyan, Link, Konum özelliklerde yok |
| 5 | Tekrarlar ayrımdan önce kaldırıldı mı? | GEÇTİ | Bölüm 4.1: `drop_duplicates` (89 satır), ayrımdan önce |
| 6 | Hiperparametre ve eşik seçimi test'e bakmadan mı yapıldı? | GEÇTİ | GridSearchCV ve `cross_val_predict` yalnızca X_train ile çalışıyor; test ilk kez Bölüm 6.1'de kullanılıyor |
| 7 | random_state her rastgele adımda sabit mi? | GEÇTİ | split, StratifiedKFold, tüm modeller, KMeans, silhouette örneklemi, permütasyon önemi ve örnek seçimi `RANDOM_STATE=42` kullanıyor |
| 8 | Etik / gizlilik | GEÇTİ | Kişisel veri yok, Link modelde yok, bölgesel performans kontrolü ve sınırlılıklar yazılmış |

**Notlar (sızıntı değil, şeffaflık):**
- 3×IQR aykırı filtresi fiyata dayanıyor ve test'e de uygulanıyor. Sınırlar train'den hesaplandığı ve canlı sistemde "hatalı ilan doğrulaması" olarak aynen uygulanabileceği için kabul edilebilir. Defterde gerekçesi yazılı.
- EDA tüm veriyle yapıldı. Bu bölüm betimseldir, hiçbir model kararı EDA'daki rakamlardan hesaplanmadı.
- Kümelemede fiyat kullanılıyor. Kümeleme sınıflandırma modeline girdi olmadığı için sızıntı oluşturmuyor.

**Karar: KABUL**
