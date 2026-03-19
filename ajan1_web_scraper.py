#!/usr/bin/env python3
"""
AJAN 1 - Web Scraping & Data Collection Agent
==============================================
Bu ajan web sitelerinden veri toplar, API'lerden bilgi çeker ve
web scraping işlemlerini gerçekleştirir.

Özellikler:
- HTML sayfalarını parse eder
- JSON/XML API'lerden veri çeker
- BeautifulSoup ve requests kullanır
- Rate limiting ve retry mekanizmaları içerir
"""

import requests
from bs4 import BeautifulSoup
import json
import time
from urllib.parse import urljoin, urlparse
import csv
from datetime import datetime
import logging

# Logging konfigürasyonu
logging.basicConfig(
    level=logging.INFO,
    format='[AJAN-1] %(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'ajan1_log_{datetime.now().strftime("%Y%m%d")}.txt'),
        logging.StreamHandler()
    ]
)

class WebScraperAgent:
    """Web Scraping ve Veri Toplama Ajanı"""

    def __init__(self, timeout=10, max_retries=3):
        self.session = requests.Session()
        self.timeout = timeout
        self.max_retries = max_retries
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        logging.info("Ajan-1 başlatıldı: Web Scraper Agent")

    def fetch_url(self, url):
        """URL'den içerik çek"""
        for attempt in range(self.max_retries):
            try:
                logging.info(f"Fetching URL: {url} (Attempt {attempt + 1}/{self.max_retries})")
                response = self.session.get(
                    url,
                    headers=self.headers,
                    timeout=self.timeout
                )
                response.raise_for_status()
                return response
            except requests.RequestException as e:
                logging.warning(f"Request failed: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
                else:
                    logging.error(f"Failed to fetch {url} after {self.max_retries} attempts")
                    raise

    def parse_html(self, html_content):
        """HTML içeriğini parse et"""
        return BeautifulSoup(html_content, 'html.parser')

    def extract_links(self, url):
        """Sayfadaki tüm linkleri çıkar"""
        try:
            response = self.fetch_url(url)
            soup = self.parse_html(response.content)
            links = []

            for link in soup.find_all('a', href=True):
                absolute_url = urljoin(url, link['href'])
                links.append({
                    'text': link.get_text(strip=True),
                    'url': absolute_url
                })

            logging.info(f"Extracted {len(links)} links from {url}")
            return links
        except Exception as e:
            logging.error(f"Error extracting links: {e}")
            return []

    def extract_text(self, url, selector=None):
        """Sayfadan metin çıkar"""
        try:
            response = self.fetch_url(url)
            soup = self.parse_html(response.content)

            if selector:
                elements = soup.select(selector)
                text = '\n'.join([elem.get_text(strip=True) for elem in elements])
            else:
                text = soup.get_text(strip=True)

            logging.info(f"Extracted text from {url}")
            return text
        except Exception as e:
            logging.error(f"Error extracting text: {e}")
            return ""

    def fetch_json_api(self, url, params=None):
        """JSON API'den veri çek"""
        try:
            logging.info(f"Fetching JSON from API: {url}")
            response = self.fetch_url(url)
            data = response.json()
            logging.info(f"Successfully fetched JSON data")
            return data
        except json.JSONDecodeError as e:
            logging.error(f"JSON decode error: {e}")
            return None

    def save_to_csv(self, data, filename):
        """Veriyi CSV dosyasına kaydet"""
        try:
            if not data:
                logging.warning("No data to save")
                return

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = f"ajan1_data_{filename}_{timestamp}.csv"

            keys = data[0].keys()
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=keys)
                writer.writeheader()
                writer.writerows(data)

            logging.info(f"Data saved to {filepath}")
            return filepath
        except Exception as e:
            logging.error(f"Error saving to CSV: {e}")
            return None

    def scrape_table(self, url, table_index=0):
        """HTML tablosunu scrape et"""
        try:
            response = self.fetch_url(url)
            soup = self.parse_html(response.content)
            tables = soup.find_all('table')

            if not tables or table_index >= len(tables):
                logging.warning(f"No table found at index {table_index}")
                return []

            table = tables[table_index]
            headers = [th.get_text(strip=True) for th in table.find_all('th')]

            rows = []
            for tr in table.find_all('tr')[1:]:  # Skip header row
                cells = [td.get_text(strip=True) for td in tr.find_all(['td', 'th'])]
                if cells:
                    rows.append(dict(zip(headers, cells)))

            logging.info(f"Scraped {len(rows)} rows from table")
            return rows
        except Exception as e:
            logging.error(f"Error scraping table: {e}")
            return []

def main():
    """Ana çalışma fonksiyonu"""
    print("=" * 60)
    print("AJAN-1: Web Scraping & Data Collection Agent")
    print("=" * 60)

    agent = WebScraperAgent()

    # Örnek kullanım
    print("\n[1] URL'den linkler çıkar")
    print("[2] URL'den metin çıkar")
    print("[3] JSON API'den veri çek")
    print("[4] HTML tablosu scrape et")
    print("[0] Çıkış")

    while True:
        choice = input("\nSeçiminiz: ").strip()

        if choice == "0":
            print("Ajan-1 kapatılıyor...")
            break
        elif choice == "1":
            url = input("URL girin: ").strip()
            links = agent.extract_links(url)
            for i, link in enumerate(links[:10], 1):  # İlk 10 link
                print(f"{i}. {link['text'][:50]} -> {link['url']}")
            if links:
                agent.save_to_csv(links, "links")
        elif choice == "2":
            url = input("URL girin: ").strip()
            text = agent.extract_text(url)
            print(f"\nMetin (ilk 500 karakter):\n{text[:500]}...")
        elif choice == "3":
            url = input("API URL girin: ").strip()
            data = agent.fetch_json_api(url)
            print(f"\nJSON Data:\n{json.dumps(data, indent=2)[:500]}...")
        elif choice == "4":
            url = input("URL girin: ").strip()
            table_data = agent.scrape_table(url)
            for row in table_data[:5]:  # İlk 5 satır
                print(row)
            if table_data:
                agent.save_to_csv(table_data, "table")
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    main()
