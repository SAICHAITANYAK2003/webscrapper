# amazon_scraper.py
from bs4 import BeautifulSoup
import requests
import csv
import time
import random
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


# Function to safely extract text from HTML elements
def safe_find_text(soup, tag, **kwargs):
    element = soup.find(tag, **kwargs)
    return element.text.strip() if element else "N/A"


# Function to scrape a single product
def scrape_product(url, headers):
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raises HTTPError if status != 200
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching {url}: {e}")
        return None

    soup = BeautifulSoup(response.text, 'lxml')

    product_details = {
        "Title": safe_find_text(soup, "span", id="productTitle"),
        "Price": safe_find_text(soup, "span", class_="a-price-whole"),
        "Stars": safe_find_text(soup, "span", class_="a-icon-alt"),
        "Rating": safe_find_text(soup, "span", id="acrCustomerReviewText"),
        "URL": url
    }

    logging.info(f"Scraped product: {product_details['Title']}")
    return product_details


# Function to save data to CSV
def save_to_csv(data, filename="amazon_data.csv"):
    if not data:
        logging.warning("No data to save.")
        return

    # Use DictWriter for proper headers
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        for item in data:
            writer.writerow(item)
    logging.info(f"Data saved to {filename}")


# -------------------- Main Program --------------------

# List of product URLs to scrape
urls = [
    "https://www.amazon.in/Apple-Headphones-Cancellation-Transparency-Personalised/dp/B0DGJ7S59D/",
    # Add more URLs here
]

# Standard headers to mimic a browser
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/140.0.0.0 Safari/537.36"
}

all_products = []

for url in urls:
    product = scrape_product(url, headers)
    if product:
        all_products.append(product)

    # Random delay to avoid being blocked
    time.sleep(random.uniform(2, 5))

# Save all scraped products to CSV
save_to_csv(all_products)
