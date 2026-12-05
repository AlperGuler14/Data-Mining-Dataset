import csv
import shutil
import pandas as pd

DOSYA = "emlakjet_81_il_veriseti.csv"
YEDEK = "emlakjet_81_il_veriseti_yedek.csv"

ESKI_KOLONLAR = [
    'Il', 'Fiyat', 'Konum', 'Oda_Sayisi', 'Metrekare',
    'Otopark', 'Asansor', 'Balkon', 'Site_Icerisinde', 'Link'
]

YENI_KOLONLAR = [
    'Il', 'Fiyat', 'Konum', 'Oda_Sayisi', 'Metrekare',
    'Bina_Yasi', 'Bulundugu_Kat', 'Kat_Sayisi', 'Banyo_Sayisi',
    'Otopark', 'Asansor', 'Balkon', 'Site_Icerisinde', 'Isitma',
    'Link'
]

shutil.copy(DOSYA, YEDEK)
print(f"Yedek alindi: {YEDEK}")

satirlar = []
eski_sayisi = 0
yeni_sayisi = 0
atlanan = []

with open(DOSYA, "r", encoding="utf-8-sig", newline="") as f:
    okuyucu = csv.reader(f)
    baslik = next(okuyucu)
    print("Dosyadaki baslik kolon sayisi:", len(baslik))

    for satir_no, satir in enumerate(okuyucu, start=2):
        if not satir:
            continue
        satir[0] = satir[0].lstrip("\ufeff")

        if len(satir) == len(ESKI_KOLONLAR):
            satirlar.append(dict(zip(ESKI_KOLONLAR, satir)))
            eski_sayisi += 1
        elif len(satir) == len(YENI_KOLONLAR):
            satirlar.append(dict(zip(YENI_KOLONLAR, satir)))
            yeni_sayisi += 1
        else:
            atlanan.append((satir_no, len(satir)))

print("Eski formatli satir:", eski_sayisi)
print("Yeni formatli satir:", yeni_sayisi)
print("Atlanan satir:", len(atlanan))
for satir_no, kolon_sayisi in atlanan[:20]:
    print(f"  satir {satir_no}: {kolon_sayisi} kolon")

df = pd.DataFrame(satirlar).reindex(columns=YENI_KOLONLAR)

once = len(df)
df = df.drop_duplicates(subset="Link", keep="last")
print(f"Tekrar eden ilan silindi: {once - len(df)}")

df.to_csv(DOSYA, index=False, encoding="utf-8-sig")
print(f"Tamamlandi. Toplam {len(df)} satir, {len(YENI_KOLONLAR)} kolon.")