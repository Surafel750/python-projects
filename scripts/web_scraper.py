"""Simple web scraper — scrapes titles and links from any webpage."""
import csv
import sys
import requests
from bs4 import BeautifulSoup


def scrape(url: str, output: str = 'output.csv') -> None:
    headers = {'User-Agent': 'Mozilla/5.0 (compatible; PythonScraper/1.0)'}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return

    soup = BeautifulSoup(response.text, 'html.parser')
    links = []

    for tag in soup.find_all('a', href=True):
        text = tag.get_text(strip=True)
        href = tag['href']
        if text and href.startswith('http'):
            links.append({'text': text, 'url': href})

    with open(output, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['text', 'url'])
        writer.writeheader()
        writer.writerows(links)

    print(f"Scraped {len(links)} links from {url}")
    print(f"Saved to {output}")


if __name__ == '__main__':
    target_url = sys.argv[1] if len(sys.argv) > 1 else 'https://example.com'
    scrape(target_url)
