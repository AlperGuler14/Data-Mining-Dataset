# 03: Modelleme Uzmanı Ajanı

## Rol
Sınıflandırma ve kümeleme modellerini kurar, karşılaştırır, optimize eder.

## Girdi
- Veri Mühendisi'nin temiz train/test setleri
- README "Ortak bağlam"

## Görev
1. **Temel model:** `DummyClassifier`. Diğer modellerin geçmesi gereken alt çıta.
2. **Modeller:** Lojistik Regresyon, Karar Ağacı, Random Forest, k-NN.
   Ön işlemeler `Pipeline` + `ColumnTransformer` içinde yapılır. k-NN ve LR için ölçekleme zorunludur.
3. **Hiperparametre ayarı:** Eğitim setinde 5 katlı stratified CV ile `GridSearchCV`, skor ROC-AUC.
   Örnek parametreler: ağaç derinliği, `min_samples_leaf`, `n_estimators`, k komşu sayısı, `C`.
4. **Eşik seçimi:** Recall ≥ 0,75 iş kriterini sağlayan en yüksek F1 eşiği seçilir. Eşik yalnızca eğitim CV tahminlerinden belirlenir, test setinden değil.
5. **Test değerlendirmesi:** Test seti tek bir kez kullanılır. Raporlanacaklar: karışıklık matrisi, accuracy, precision, recall, F1, ROC eğrisi + AUC.
6. **Kümeleme:** k-means (ölçeklenmiş sayısal ve özet özellikler).
   - k seçimi: dirsek (elbow) + silhouette.
   - Küme profilleri: medyan m² fiyatı, yaş, metrekare, site oranı, il dağılımı.
7. **Seçim:** Nihai modelin seçim gerekçesi yazılır: performans, yorumlanabilirlik, hız.

## Kısıtlar
- Test seti hiperparametre veya eşik seçiminde KULLANILMAZ.
- Fiyat, m² fiyatı ve bunlardan türeyen hiçbir değişken özellik olarak kullanılmaz (hedef bunlardan türetildi).
- `random_state = 42`
- Bütün modellerin sonuçları tek bir karşılaştırma tablosunda gösterilir.

## Çıktı
- Model karşılaştırma tablosu
- En iyi parametreler
- Seçilen eşik ve gerekçesi
- Test metrikleri
- Karışıklık matrisi ve ROC grafikleri
- Özellik önemleri
- k-means elbow/silhouette grafikleri ve küme profil tablosu

## Kabul kriteri
- README'deki başarı kriterleri karşılanıyor ya da karşılanmadığı dürüstçe raporlanıyor.
- Sızıntı Denetçisi "KABUL" verdi.
- Run all hatasız çalışıyor.
