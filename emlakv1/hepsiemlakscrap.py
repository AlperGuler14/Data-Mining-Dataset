import undetected_chromedriver as uc
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

real_estate_data = []
total_pages = 2
base_url = "https://www.hepsiemlak.com/satilik"


def check_feature(detail_soup, feature_name):
    try:
        ozellikler_listesi = detail_soup.find_all('li')
        for li in ozellikler_listesi:
            if feature_name.lower() in li.text.lower():
                return 1
        return 0
    except Exception:
        return 0


if __name__ == '__main__':
    driver = uc.Chrome(version_main=154)

    for page_number in range(1, total_pages + 1):
        print(f"Scraping page: {page_number}")
        current_url = base_url if page_number == 1 else f"{base_url}?page={page_number}"

        driver.get(current_url)
        time.sleep(random.uniform(5.0, 7.0))

        soup = BeautifulSoup(driver.page_source, 'html.parser')
        listings = soup.find_all('article', class_='listingCard__box')

        if not listings:
            break

        page_listings = []
        for item in listings:
            price_element = item.find('p', class_='listingCard__price')
            price = price_element.text.strip() if price_element else "unknown"

            link_tag = item.find('a', class_='listingCard__content-link', href=True)
            if link_tag:
                detail_link = "https://www.hepsiemlak.com" + link_tag['href']
                page_listings.append({'price': price, 'link': detail_link})

        for index, listing in enumerate(page_listings):
            try:
                print(f"Entering detail page {index + 1}: {listing['link']}")
                driver.get(listing['link'])
                time.sleep(random.uniform(2.5, 4.0))

                soup_detail = BeautifulSoup(driver.page_source, 'html.parser')

                balcony = check_feature(soup_detail, "Balkon")
                elevator = check_feature(soup_detail, "Asansör")
                parking = check_feature(soup_detail, "Otopark")


                real_estate_data.append({
                    'Price': listing['price'],
                    'Balcony': balcony,
                    'Elevator': elevator,
                    'Parking': parking,

                })

            except Exception:
                continue

    driver.quit()

    df = pd.DataFrame(real_estate_data)
    print(df.head())
    df.to_csv('hepsiemlak_dataset.csv', index=False, encoding='utf-8-sig')