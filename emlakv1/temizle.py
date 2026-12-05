import pandas as pd

DOSYA = "emlakjet_81_il_veriseti.csv"

df = pd.read_csv(DOSYA, encoding="utf-8-sig")
print("Once:", len(df))
df = df.drop_duplicates(subset="Link")
print("Sonra:", len(df))
df.to_csv(DOSYA, index=False, encoding="utf-8-sig")
print("Temizlendi.")
