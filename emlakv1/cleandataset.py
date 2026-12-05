import numpy as np
import pandas as pd


df = pd.read_csv("emlakjet_81_il_veriseti.csv")



df['Fiyat'] = df['Fiyat'].astype(str).str.replace(' ₺', '', regex=False).str.replace('.', '', regex=False).astype(float)

df['Metrekare'] = df['Metrekare'].astype(str).str.replace(' m²','',regex = False).astype(float)

print(df[['Fiyat', 'Metrekare']].head())
