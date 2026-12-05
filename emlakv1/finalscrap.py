import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random
import json
import os

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

CSV_DOSYA = "emlakjet_81_il_veriseti.csv"
ILERLEME_DOSYA = "ilerleme.json"
VARSAYILAN_MAX_SAYFA = 7
SAYFA_LIMITLERI = {
    "istanbul": 30,
    "ankara": 30,
    "izmir": 30,
    "antalya": 30
}

iller = [
    "adana", "adiyaman", "afyonkarahisar", "agri", "aksaray", "amasya", "ankara",
    "antalya", "ardahan", "artvin", "aydin", "balikesir", "bartin", "batman",
    "bayburt", "bilecik", "bingol", "bitlis", "bolu", "burdur", "bursa",
    "canakkale", "cankiri", "corum", "denizli", "diyarbakir", "duzce", "edirne",
    "elazig", "erzincan", "erzurum", "eskisehir", "gaziantep", "giresun",
    "gumushane", "hakkari", "hatay", "igdir", "isparta", "istanbul", "izmir",
    "kahramanmaras", "karabuk", "karaman", "kars", "kastamonu", "kayseri",
    "kilis", "kirikkale", "kirklareli", "kirsehir", "kocaeli", "konya",
    "kutahya", "malatya", "manisa", "mardin", "mersin", "mugla", "mus",
    "nevsehir", "nigde", "ordu", "osmaniye", "rize", "sakarya", "samsun",
    "sanliurfa", "siirt", "sinop", "sivas", "sirnak", "tekirdag", "tokat",
    "trabzon", "tunceli", "usak", "van", "yalova", "yozgat", "zonguldak"
]


def ilerleme_yukle():
    if os.path.exists(ILERLEME_DOSYA):
        with open(ILERLEME_DOSYA, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"tamamlanan": [], "sayfa": {}}


def ilerleme_kaydet(ilerleme):
    with open(ILERLEME_DOSYA, "w", encoding="utf-8") as f:
        json.dump(ilerleme, f, ensure_ascii=False, indent=2)


def csv_ekle(satirlar):
    if not satirlar:
        return
    df = pd.DataFrame(satirlar)
    ilk_yazim = not os.path.exists(CSV_DOSYA)
    df.to_csv(CSV_DOSYA, mode="a", header=ilk_yazim, index=False, encoding="utf-8-sig")


def gorulen_linkler(il):
    if not os.path.exists(CSV_DOSYA):
        return set()
    try:
        df = pd.read_csv(CSV_DOSYA, usecols=['Il', 'Link'], encoding="utf-8-sig")
        return set(df[df['Il'] == il]['Link'])
    except Exception:
        return set()


# Alt kısımdaki liste elemanları için mevcut fonksiyon
def ozellik_cek(detay_soup, ozellik_adi):
    try:
        etiket = detay_soup.find(string=lambda text: text and text.strip() == ozellik_adi)
        if etiket:
            deger_etiketi = etiket.parent.find_next_sibling()
            if deger_etiketi:
                return deger_etiketi.text.strip()
    except Exception:
        pass
    return "Bilinmiyor"

# Üst kısımdaki ikonlu özellikler için YENİ eklenen fonksiyon
def ust_ozellik_cek(detay_soup, ozellik_adi):
    try:
        kutular = detay_soup.find_all('div', class_='flex items-center gap-3')
        for kutu in kutular:
            metin = kutu.get_text(separator=' ', strip=True)
            if ozellik_adi in metin:
                return metin.replace(ozellik_adi, '').strip()
    except Exception:
        pass
    return "Bilinmiyor"


ilerleme = ilerleme_yukle()
toplam = 0

for il in iller:
    if il in ilerleme["tamamlanan"]:
        print(f"{il} daha once tamamlanmis, atlaniyor.")
        continue

    baslangic_sayfa = ilerleme["sayfa"].get(il, 0) + 1
    gorulen = gorulen_linkler(il)
    max_sayfa = SAYFA_LIMITLERI.get(il, VARSAYILAN_MAX_SAYFA)
    print(f"\n========== {il.upper()} | Sayfa {baslangic_sayfa}'den devam ==========")

    for sayfa in range(baslangic_sayfa, max_sayfa + 1):
        print(f"--- {il} | Sayfa {sayfa} ---")

        if sayfa == 1:
            url = f"https://www.emlakjet.com/satilik-konut/{il}/"
        else:
            url = f"https://www.emlakjet.com/satilik-konut/{il}/{sayfa}/"

        try:
            response = requests.get(url, headers=headers, timeout=30)
        except requests.RequestException:
            print("Baglanti hatasi, diger ile geciliyor (sonraki calistirmada tekrar denenecek).")
            break

        if response.status_code != 200:
            print("Sayfa cekilemedi veya engellendi, diger ile geciliyor (sonraki calistirmada tekrar denenecek).")
            break

        soup = BeautifulSoup(response.text, 'html.parser')
        ilanlar = soup.find_all('article', class_='listing-row-card-shell')

        if not ilanlar:
            print(f"{il} icin ilanlar bitti.")
            ilerleme["tamamlanan"].append(il)
            ilerleme_kaydet(ilerleme)
            break

        yeni_ilanlar = []
        for ilan in ilanlar:
            link_tag = ilan.find('a', href=True)
            if not link_tag:
                continue
            ilan_linki = "https://www.emlakjet.com" + link_tag['href']
            if ilan_linki in gorulen:
                continue
            gorulen.add(ilan_linki)
            yeni_ilanlar.append(ilan)

        if not yeni_ilanlar:
            print(f"{il} icin yeni ilan yok (sayfa tekrar ediyor), il tamamlandi.")
            ilerleme["tamamlanan"].append(il)
            ilerleme_kaydet(ilerleme)
            break

        sayfa_verisi = []

        for ilan in yeni_ilanlar:
            try:
                price_tag = ilan.find('span', class_='shrink-0 whitespace-nowrap')
                price = price_tag.text.strip() if price_tag else "Bilinmiyor"

                meta_etiketleri = ilan.find_all('p', class_='listing-row-card-meta')
                location, room, square_meters = "Bilinmiyor", "Bilinmiyor", "Bilinmiyor"

                if len(meta_etiketleri) >= 2:
                    location = meta_etiketleri[0].text.strip()
                    detay_listesi = meta_etiketleri[1].text.strip().split('·')
                    if len(detay_listesi) >= 2:
                        room = detay_listesi[0].strip()
                        square_meters = detay_listesi[1].strip()

                link_tag = ilan.find('a', href=True)
                if not link_tag:
                    continue

                ilan_linki = "https://www.emlakjet.com" + link_tag['href']

                time.sleep(random.uniform(1.2, 2.5))

                res_detay = requests.get(ilan_linki, headers=headers, timeout=30)
                if res_detay.status_code != 200:
                    continue

                soup_detay = BeautifulSoup(res_detay.text, 'html.parser')

                # YENİ VERİLER SÖZLÜĞE EKLENDİ
                sayfa_verisi.append({
                    'Il': il,
                    'Fiyat': price,
                    'Konum': location,
                    'Oda_Sayisi': room,
                    'Metrekare': square_meters,
                    'Bina_Yasi': ust_ozellik_cek(soup_detay, "Bina Yaşı"),
                    'Bulundugu_Kat': ust_ozellik_cek(soup_detay, "Bulunduğu Kat"),
                    'Kat_Sayisi': ust_ozellik_cek(soup_detay, "Kat Sayısı"),
                    'Banyo_Sayisi': ust_ozellik_cek(soup_detay, "Banyo Sayısı"),
                    'Otopark': ozellik_cek(soup_detay, "Otopark"),
                    'Asansor': ozellik_cek(soup_detay, "Asansör"),
                    'Balkon': ozellik_cek(soup_detay, "Balkon"),
                    'Site_Icerisinde': ozellik_cek(soup_detay, "Site İçerisinde"),
                    'Isitma': ozellik_cek(soup_detay, "Isıtma Tipi"),
                    'Link': ilan_linki
                })

            except Exception:
                continue

        csv_ekle(sayfa_verisi)
        toplam += len(sayfa_verisi)
        ilerleme["sayfa"][il] = sayfa
        ilerleme_kaydet(ilerleme)

        if sayfa == max_sayfa:
            ilerleme["tamamlanan"].append(il)
            ilerleme_kaydet(ilerleme)

print(f"\nIslem Tamamlandi! Bu calistirmada {toplam} ilan eklendi.")