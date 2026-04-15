import requests
from bs4 import BeautifulSoup

from src.database import create_table, insert_news


def fetch_headline():
    url = "https://timesofindia.indiatimes.com/home/headlines"

    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for tag in soup.find_all(["a", "h1", "h2", "h3"]):
        text = tag.text.strip()

        if len(text) > 30:
            headlines.append(text)

    return headlines


if __name__ == "__main__":
    create_table()

    data = fetch_headline()

    insert_news(data, "Times of India")

    print(f"Inserted {len(data)} headline into database")
