import re
import sqlite3
from collections import Counter, defaultdict

import pandas as pd

STOPWORDS = {
    # Articles & determiners
    "the",
    "a",
    "an",
    "this",
    "that",
    "these",
    "those",
    "my",
    "your",
    "his",
    "her",
    "its",
    "our",
    "their",
    "some",
    "any",
    "each",
    "every",
    "both",
    "few",
    "more",
    "most",
    "other",
    "such",
    "no",
    "nor",
    "not",
    # Prepositions
    "in",
    "on",
    "at",
    "by",
    "for",
    "with",
    "about",
    "against",
    "between",
    "through",
    "during",
    "before",
    "after",
    "above",
    "below",
    "from",
    "into",
    "out",
    "off",
    "over",
    "under",
    "again",
    "further",
    "then",
    "once",
    "to",
    "of",
    "up",
    "down",
    "per",
    # Conjunctions & connectors
    "and",
    "but",
    "or",
    "nor",
    "so",
    "yet",
    "both",
    "either",
    "neither",
    "as",
    "if",
    "while",
    "although",
    "because",
    "since",
    "unless",
    "until",
    "whether",
    "though",
    "even",
    # Pronouns
    "he",
    "she",
    "it",
    "they",
    "we",
    "you",
    "i",
    "me",
    "him",
    "her",
    "them",
    "us",
    "who",
    "whom",
    "which",
    "what",
    "where",
    "when",
    "how",
    # Common verbs (auxiliary + overused)
    "is",
    "are",
    "was",
    "were",
    "be",
    "been",
    "being",
    "have",
    "has",
    "had",
    "do",
    "does",
    "did",
    "will",
    "would",
    "could",
    "should",
    "may",
    "might",
    "must",
    "shall",
    "can",
    "need",
    "dare",
    "used",
    "get",
    "got",
    "make",
    "made",
    "take",
    "took",
    "come",
    "came",
    "go",
    "went",
    "know",
    "said",
    "says",
    "tell",
    "told",
    "give",
    "gave",
    "see",
    "seen",
    "seem",
    "seems",
    "seemed",
    "want",
    "like",
    "think",
    "thought",
    "call",
    "called",
    "show",
    "showed",
    # News-specific filler words
    "report",
    "reported",
    "reporting",
    "news",
    "today",
    "latest",
    "breaking",
    "update",
    "updates",
    "live",
    "watch",
    "read",
    "here",
    "full",
    "new",
    "top",
    "big",
    "major",
    "amid",
    "after",
    "before",
    "just",
    "also",
    "now",
    "first",
    "last",
    "week",
    "month",
    "year",
    "day",
    "time",
    "back",
    "still",
    "amid",
    "over",
    "amid",
    "than",
    "then",
    "when",
    "says",
    "amid",
    "amid",
    "amid",
    # Conjunctive adverbs & filler
    "however",
    "therefore",
    "moreover",
    "furthermore",
    "meanwhile",
    "according",
    "official",
    "officials",
    "sources",
    "source",
    "amid",
}


def load_data():
    conn = sqlite3.connect("data/news.db")
    df = pd.read_sql("SELECT headline FROM news", conn)
    conn.close()
    return df


def process_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)  # remove URLs
    text = re.sub(r"\d+", "", text)  # remove numbers
    text = re.sub(r"[^a-z\s]", "", text)  # remove punctuation

    words = text.split()

    # Filter: not a stopword, length > 4 (stricter than before)
    return [w for w in words if w not in STOPWORDS and len(w) > 4]


def simple_stem(word):
    """
    Lightweight suffix stripping for common English inflections.
    Handles: -ing, -ed, -er, -ers, -tion, -ness, -ment, -ly, -s
    """
    suffixes = ["tion", "ness", "ment", "ing", "ers", "er", "ed", "ly", "s"]
    for suffix in suffixes:
        if word.endswith(suffix) and len(word) - len(suffix) > 3:
            return word[: -len(suffix)]
    return word


def process_and_stem(text):
    words = process_text(text)
    return [simple_stem(w) for w in words]


CATEGORY_KEYWORDS = {
    "Crime": {
        "killed",
        "murder",
        "arrested",
        "attack",
        "crime",
        "police",
        "shoot",
        "robbery",
        "rape",
        "theft",
        "violence",
    },
    "Politics": {
        "government",
        "election",
        "minister",
        "policy",
        "court",
        "parliament",
        "party",
        "president",
        "vote",
        "congress",
    },
    "Sports": {
        "cricket",
        "match",
        "football",
        "tournament",
        "player",
        "batting",
        "bowling",
        "goal",
        "champion",
        "league",
        "score",
    },
    "Entertainment": {
        "bollywood",
        "movie",
        "actor",
        "film",
        "celebrity",
        "series",
        "release",
        "music",
        "award",
        "singer",
    },
    "Business": {
        "market",
        "stock",
        "company",
        "economy",
        "finance",
        "startup",
        "billion",
        "profit",
        "shares",
        "trading",
        "investment",
    },
    "Technology": {
        "tech",
        "software",
        "phone",
        "launch",
        "startup",
        "cyber",
        "internet",
        "digital",
        "mobile",
        "security",
    },
    "Health": {
        "hospital",
        "health",
        "disease",
        "vaccine",
        "patient",
        "cancer",
        "virus",
        "treatment",
        "doctor",
        "covid",
    },
}


def categorize_headline(headline):
    words = set(process_text(headline))
    matched = [cat for cat, kws in CATEGORY_KEYWORDS.items() if words & kws]
    return matched if matched else ["Other"]


def group_by_category(df):
    categories = defaultdict(list)
    for headline in df["headline"]:
        for category in categorize_headline(headline):
            categories[category].append(headline)
    return categories


def extract_trending_keywords(categories, top_n=10):
    """
    Extract top trending keywords per category using stemmed tokens.
    Returns a dict: { category: [(word, count), ...] }
    """
    category_keywords = {}

    for category, headlines in categories.items():
        all_words = []
        for headline in headlines:
            all_words.extend(process_and_stem(headline))

        # Remove category seed keywords from output (avoid obvious repeats)
        seed_stems = {simple_stem(k) for k in CATEGORY_KEYWORDS.get(category, set())}
        filtered = [w for w in all_words if w not in seed_stems]

        category_keywords[category] = Counter(filtered).most_common(top_n)

    return category_keywords


def extract_trending_with_weight(df, top_n=10):
    """
    Weight recent headlines more heavily (recency bias).
    Assumes df rows are ordered oldest → newest.
    """
    n = len(df)
    categories = defaultdict(list)

    for i, headline in enumerate(df["headline"]):
        # Recency weight: newer headlines score higher
        weight = (i + 1) / n
        for category in categorize_headline(headline):
            categories[category].append((headline, weight))

    category_keywords = {}

    for category, weighted_headlines in categories.items():
        word_scores = defaultdict(float)
        for headline, weight in weighted_headlines:
            for word in process_and_stem(headline):
                word_scores[word] += weight  # accumulate weighted score

        # Remove seed keywords
        seed_stems = {simple_stem(k) for k in CATEGORY_KEYWORDS.get(category, set())}
        filtered = {w: s for w, s in word_scores.items() if w not in seed_stems}

        # Sort by score descending
        top_words = sorted(filtered.items(), key=lambda x: x[1], reverse=True)[:top_n]
        category_keywords[category] = top_words

    return category_keywords


if __name__ == "__main__":
    df = load_data().tail(200)

    print("\n📊 Trending Keywords by Category (Recency-Weighted):\n")
    trending = extract_trending_with_weight(df, top_n=10)

    for category, keywords in sorted(trending.items()):
        print(
            f"\n🔹 {category} ({len([h for h in df['headline']])} headlines analysed):"
        )
        for word, score in keywords:
            print(f"   {word:<20} score: {score:.2f}")

    # Also show raw counts for comparison
    print("\n\n📈 Raw Keyword Counts by Category:\n")
    categories = group_by_category(df)
    raw = extract_trending_keywords(categories, top_n=10)

    for category, keywords in sorted(raw.items()):
        print(f"\n🔹 {category}:")
        for word, count in keywords:
            print(f"   {word:<20} count: {count}")


def get_category_insights(df, top_n=5):
    categories = defaultdict(list)

    # Group headlines
    for headline in df["headline"]:
        for category in categorize_headline(headline):
            categories[category].append(headline)

    result = {}

    for category, headlines in categories.items():
        # Keywords
        all_words = []
        for h in headlines:
            all_words.extend(process_and_stem(h))

        top_keywords = Counter(all_words).most_common(top_n)

        # Top headlines (just take latest ones)
        top_headlines = headlines[-top_n:]

        result[category] = {"keywords": top_keywords, "headlines": top_headlines}

    return result
