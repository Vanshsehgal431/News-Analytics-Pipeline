import sqlite3


def create_connection():
    conn = sqlite3.connect("data/news.db")
    return conn


def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
      CREATE TABLE IF NOT EXISTS news (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        headline TEXT,
        source TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
      )
  """
    )
    conn.commit()
    conn.close()


def insert_news(headlines, source):
    conn = create_connection()
    cursor = conn.cursor()
    for headline in headlines:
        cursor.execute(
            "INSERT INTO news (headline, source) VALUES(?,?)", (headline, source)
        )
    conn.commit()
    conn.close()
