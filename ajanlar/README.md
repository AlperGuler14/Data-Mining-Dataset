# YBS416 Dönem Projesi: Çoklu Ajan (Multi-Agent) Sistemi

**Proje:** Emlakjet konut ilanlarında "piyasa üstü fiyat" sınıflandırması ve pazar segmentasyonu
**Öğrenci:** Alper Güler, 20220305027
**Metodoloji:** CRISP-DM
**Kullanılan yapay zekâ modeli:** Claude Opus 5.5 (claude.ai). Tüm ajanlar aynı model ile çalıştırılır.

## Ortak bağlam (her ajana bu bölüm de verilir)
- **Veri:** `emlakjet_80_il_veriseti.csv`, 15.694 ilan, 15 sütun, 80 il (Şırnak yok).
  Kaynak: öğrencinin requests + BeautifulSoup ile Emlakjet'ten topladığı ilanlar; GitHub üzerinden açık link ile okunur.
- **Hedef:** `Piyasa_Ustu` = 1 → ilanın m² fiyatı, referans medyandan yüksek.
  Referans medyan, eğitim setinde 30 ve üzeri ilanı olan illerde il medyanı, diğer illerde coğrafi bölge medyanıdır.
  Yalnızca eğitim verisinden hesaplanır.
- **Yöntemler:** Sınıflandırma (Lojistik Regresyon, Karar Ağacı, Random Forest, k-NN) ve kümeleme (k-means).
- **Sabitler:** `random_state = 42`, test oranı %20, 5 katlı çapraz doğrulama.
- **Araçlar:** Google Colab, Python, pandas, NumPy, scikit-learn, matplotlib, seaborn.
- **Başarı kriterleri:** Test ROC-AUC ≥ 0,80; F1 ≥ 0,70; recall ≥ 0,75; 3–5 yorumlanabilir küme.

## Akış

| Sıra | CRISP-DM aşaması | Yürüten ajan | Denetleyen ajan |
|---|---|---|---|
| 1 | İş Anlayışı | 01 Sektör Uzmanı | 05 İş Birimi Yöneticisi |
| 2 | Veri Anlayışı ve EDA | 02 Veri Mühendisi | 01 Sektör Uzmanı (gerçekçilik) |
| 3 | Veri Hazırlığı | 02 Veri Mühendisi | 04 Sızıntı Denetçisi |
| 4 | Modelleme | 03 Modelleme Uzmanı | 04 Sızıntı Denetçisi |
| 5 | Değerlendirme | 03 Modelleme Uzmanı + 05 İş Birimi Yöneticisi | 01 Sektör Uzmanı |
| 6 | Dağıtım ve izleme planı | 05 İş Birimi Yöneticisi | 06 C-Level |
| 7 | Yönetici Özeti ve sunum | 06 C-Level | 07 Kabul Komisyonu |
| 8 | Nihai kabul | 07 Kabul Komisyonu | Kabul olmazsa ilgili aşamaya geri dönülür |

00 Orkestratör tüm adımları başlatır, çıktıları bir sonraki ajana aktarır ve her geri dönüşü `revizyon_gunlugu.md` dosyasına yazar.

## Yeniden üretme
1. Bu klasördeki her ajan dosyasını, README'deki "Ortak bağlam" bölümüyle birlikte sistem talimatı olarak aynı modele verin.
2. Ajanları "Akış" tablosundaki sırayla çalıştırın. Her ajanın girdisi bir önceki ajanın çıktısıdır.
3. Sayısal sonuçlar (metrikler, kümeler) prompt'tan değil, sabit seed'li Colab defterinden gelir. Bu yüzden birebir tekrarlanabilir.
   Ajanların yazdığı metinler kelimesi kelimesine aynı olmayabilir. Ama aynı yapıyı, aynı rakamları ve aynı sonuçları içermelidir.
