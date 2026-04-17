# scraper.py

import os
import django
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

# ✅ Django setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from books.models import Book

# ✅ Setup driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
base_url = "https://books.toscrape.com/catalogue/page-{}.html"


# 🔹 Convert rating text → number
def convert_rating(rating_class):
    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }
    for key in rating_map:
        if key in rating_class:
            return rating_map[key]
    return 0


# 🔥 MAIN SCRAPER
def scrape_books():
    for page in range(1, 4):   # ✅ scrape 3 pages (BONUS)
        print(f"📄 Scraping page {page}...")

        driver.get(base_url.format(page))
        time.sleep(2)

        books = driver.find_elements(By.CLASS_NAME, "product_pod")

        for book in books:
            title = book.find_element(By.TAG_NAME, "h3").text

            # get relative URL → convert to full URL
            relative_url = book.find_element(By.TAG_NAME, "a").get_attribute("href")
            url = relative_url

            # rating
            try:
                rating_class = book.find_element(By.CLASS_NAME, "star-rating").get_attribute("class")
                rating = convert_rating(rating_class)
            except:
                rating = 0

            # 🔥 open book detail page
            driver.get(url)
            time.sleep(1)

            # description
            try:
                description = driver.find_element(By.ID, "product_description") \
                    .find_element(By.XPATH, "following-sibling::p").text
            except:
                description = "No description available"

            # save (avoid duplicates)
            if not Book.objects.filter(title=title).exists():
                Book.objects.create(
                    title=title,
                    author="Unknown",
                    description=description,
                    rating=rating,
                    url=url
                )

            # go back
            driver.back()
            time.sleep(1)

    print("✅ Scraping Completed")


if __name__ == "__main__":
    scrape_books()
    driver.quit()