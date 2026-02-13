import requests
from bs4 import BeautifulSoup
from scrapers.common import execution_wrapper

def _scrape_logic(query: str | None) -> list:
    base_url = "https://quotes.toscrape.com/"

    response = requests.get(base_url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = []

    for quote_card in soup.find_all("div", class_="quote"):
        text = quote_card.find("span", class_="text").get_text(strip=True)
        author = quote_card.find("small", class_="author").get_text(strip=True)

        if query and query.lower() not in text.lower():
            continue

        quotes.append({
            "Text": text,
            "author": author
        })

    return quotes

def run(query: str | None=None) -> dict:
    return execution_wrapper(_scrape_logic, "quotes_bs4", query=query)
