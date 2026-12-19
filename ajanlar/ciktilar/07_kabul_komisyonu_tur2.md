# Kabul Komisyonu: Değerlendirme (Tur 2)
**Tarih:** 19.12.2026
**Denetlenen:** `20220305027_AlperGuler_YBS416_Proje.ipynb`, `20220305027_AlperGuler_YBS416_Proje_Sunum.pptx` (15 slayt), `20220305027_AlperGuler_YBS416_Proje_Sunum_Videosu.mp4` (4 dk 18 sn), `ajanlar/` klasörü
**Karar: KABUL** (aşağıdaki notlar kabulü engellemez; teslimden önce kapatılması önerilir)

## Tur 1 revizyon maddelerinin durumu
| # | Madde | Durum | Kanıt |
|---|---|---|---|
| 1 | 10–15 slaytlık sunum | KAPATILDI | 15 slayt; kapakta ad, numara, şube ve Colab linki var; yönergedeki önerilen akışın tamamı mevcut |
| 2 | İlk hücrede şube ve Colab linki | KAPATILDI | Defter ilk hücre: "SECTION-1" ve paylaşım linki |
| 3 | Veri dosyası adı `emlakjet_80_il_veriseti.csv` | KAPATILDI | Defterdeki URL ve GitHub deposu güncel |
| 4 | Veri künyesinde toplama tarihi | KAPATILDI | Bölüm 2 künye: 11 Ekim 2026 |
| 5 | Tüm modellerin karışıklık matrisi | KAPATILDI (R11) | Bölüm 6.1, dört matris yan yana |
| 6 | Rapor ve video metni | KAPATILDI | Video çekildi (15 slaytın tamamı); konuşma metni sunum notlarında. Rapor yazılı yönergede zorunlu olmadığı için puanlamaya katılmadı |
| 7 | Dosya adları | KAPATILDI | Üç dosya da `OgrenciNo_AdSoyad_YBS416_Proje…` kuralına uygun; sunum PPTX (yönerge PDF veya PPTX kabul ediyor) |

## Bağımsız çalıştırma kontrolü
Defter, veri GitHub'dan çekilerek temiz bir ortamda yukarıdan aşağıya çalıştırıldı: 20 kod hücresi hatasız, yaklaşık 2 dakika. Tüm sayısal çıktılar (CV tablosu, eşik 0,394, test metrikleri, karışıklık matrisi, silhouette değerleri, segment profilleri, bölgesel performans) teslim edilen defterle birebir aynı. Sunumdaki ve video notlarındaki rakamlar defterle tutarlı.

## Yönerge puan tablosuna göre puan
| Kriter | Puan | Tam | Gerekçe |
|---|---|---|---|
| Problem ve veri seti | 10 | 10 | İş sorusu, hedef, kullanım senaryosu ve başarı kriterleri net; veri öğrenci tarafından toplandı, ders örneğinden farkı sunumda belirtildi |
| EDA | 14 | 15 | 5 grafik, gizli eksik, tekrar ve uç değer analizi, korelasyon uyarısı. Değişken tipleri ayrıca listelenmemiş |
| Ön işleme | 9 | 10 | Sızıntı önlemleri örnek düzeyde. İlçe adı il olmadan kullanılıyor (not 1) |
| Yöntemler | 19 | 20 | 4 sınıflandırıcı + k-means, temel model, GridSearchCV, eşik seçimi. Izgara iddiası kısmen doğru (not 2) |
| Değerlendirme ve yorum | 14 | 15 | Tüm metrikler, ROC, elbow + silhouette, segment anlamı, bölgesel önyargı kontrolü, etik. Karşılaştırma tablosunda seçilen model farklı eşikle raporlanıyor (not 3) |
| Çalışan Colab | 15 | 15 | Run all hatasız, seed sabit, veri açık linkten, her adım Markdown ile açıklanmış |
| Sunum | 14 | 15 | Tasarım ve akış güçlü, rakamlar tutarlı. Büyük harf ve grafik kozmetiği (not 4) |
| **Toplam** | **95** | **100** | |

## Kabulü engellemeyen notlar
1. **[Ön işleme]** `Ilce`, `Konum`'un ikinci parçasından alınıyor. "Merkez" 48 ilde geçiyor (Ereğli, Edremit, Gölbaşı vb. de birden fazla ilde var). Bunun yerine `Il + "_" + Ilce` kullanılmalı. Ön deneme: Random Forest test ROC-AUC 0,843 (değişmedi), Lojistik Regresyon 0,818 → 0,820. Sonucu değiştirmiyor ama tanım hatası.
2. **[Yöntemler]** Bölüm 5.1'deki "optimum ızgaranın içinde" ifadesi Karar Ağacı için kısmen doğru: `min_samples_leaf=20` ızgaranın üst sınırı. Random Forest'ın seçtiği iki değer de sınırda (`max_depth=None`, `min_samples_leaf=1`). İfade düzeltilmeli ya da ızgara genişletilmeli.
3. **[Değerlendirme]** Test tablosunda Random Forest 0,39, diğer modeller 0,50 eşiğiyle raporlanıyor. ROC-AUC karşılaştırması adil; F1 ve recall karşılaştırması için tabloya bir not düşülmeli.
4. **[Sunum]** Bölüm etiketlerinde noktalı büyük İ eksik ("VERI", "KEŞIFSEL ANALIZ", "DEĞERLENDIRME", "ETIK", "PROJESI"). Karışıklık matrisinde ızgara çizgileri sayıların üzerinden geçiyor; permütasyon önemi grafiğinde y ekseni "None".
5. **[Video]** Her karede "Windows'u Etkinleştir" filigranı görünüyor. Ses seviyesi çok yüksek (yaklaşık −6,5 LUFS); bozulma olup olmadığı dinlenerek kontrol edilmeli.
6. **[Teslim]** Dosyalar Moodle'a RAR yerine ayrı ayrı yüklenmeli; Colab linki "Çevrimiçi metin" alanına yazılmalı. Defter, Colab'de Run all sonrası yeniden indirilmeli; teslim edilen dosyada hücre çalıştırma numaraları boş.

**Tahmini puan, 1–6 kapatılınca:** 97–98
