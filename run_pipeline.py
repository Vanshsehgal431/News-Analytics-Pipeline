from src.database import insert_news
from src.scraper import fetch_headline


def run():
    headlines = fetch_headline()
    insert_news(headlines, "Times of India")
    print("Pipeline executed successfully")


if __name__ == "__main__":
    run()
