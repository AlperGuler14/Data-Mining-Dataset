import json
import os
import shutil
import pandas as pd

CSV_DOSYA = "emlakjet_81_il_veriseti.csv"
ILERLEME_DOSYA = "ilerleme.json"
CSV_YEDEK = "emlakjet_81_il_veriseti_yedek2.csv"
ILERLEME_YEDEK = "ilerleme_yedek.json"

SILINECEK_ILLER = [
    "adana", "adiyaman", "afyonkarahisar", "agri", "aksaray", "amasya",
    "ankara", "antalya", "ardahan", "artvin", "aydin"
]

df = pd.read_csv(CSV_DOSYA, encoding="utf-8-sig")
print("Baslangic satir sayisi:", len(df))

eski = df["Bina_Yasi"].isna()
print("\nBina_Yasi bos olan (eski formatli) satirlar, il bazinda:")
print(df[eski]["Il"].value_counts())

disarida = df[eski & ~df["Il"].isin(SILINECEK_ILLER)]
if len(disarida) > 0:
    print(f"\nUYARI: Silinecek iller disinda Bina_Yasi bos {len(disarida)} satir var:")
    print(disarida["Il"].value_counts())
    print("Islem iptal edildi, hicbir dosya degistirilmedi.")
    raise SystemExit

shutil.copy(CSV_DOSYA, CSV_YEDEK)
print(f"\nYedek alindi: {CSV_YEDEK}")

silinecek = df["Il"].isin(SILINECEK_ILLER)
print("Silinecek satir sayisi:", int(silinecek.sum()))
df = df[~silinecek]
df.to_csv(CSV_DOSYA, index=False, encoding="utf-8-sig")
print("Kalan satir sayisi:", len(df))

if os.path.exists(ILERLEME_DOSYA):
    shutil.copy(ILERLEME_DOSYA, ILERLEME_YEDEK)
    with open(ILERLEME_DOSYA, "r", encoding="utf-8") as f:
        ilerleme = json.load(f)

    ilerleme["tamamlanan"] = [il for il in ilerleme["tamamlanan"] if il not in SILINECEK_ILLER]
    for il in SILINECEK_ILLER:
        ilerleme["sayfa"].pop(il, None)

    with open(ILERLEME_DOSYA, "w", encoding="utf-8") as f:
        json.dump(ilerleme, f, ensure_ascii=False, indent=2)
    print("ilerleme.json guncellendi, silinen iller sifirlandi.")
else:
    print("ilerleme.json bulunamadi, atlandi.")

print("\nTamamlandi. Scraper'i calistirdiginda bu iller bastan cekilecek.")