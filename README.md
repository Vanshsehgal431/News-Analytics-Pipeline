# News Analytics System

An end-to-end news analytics platform that collects, processes, and analyzes news headlines to identify trending topics across different categories.

---

## Features

* Automated data collection by scraping news headlines from online sources
* Data preprocessing pipeline for cleaning and filtering text
* Keyword extraction and trend analysis using frequency and recency-based scoring
* Multi-category classification of news into domains such as Crime, Politics, Sports, Business, Technology, Health, and Entertainment
* REST API built with FastAPI to serve analytics results
* Frontend dashboard to display trends, keywords, and headlines

---

## Project Architecture

```
Scraper → Database → Processing Pipeline → API → Frontend
```

---

## Tech Stack

* Backend: Python, FastAPI
* Data Processing: Pandas, Regex
* Database: SQLite
* Frontend: (Add your frontend technology here)
* Version Control: Git, GitHub

---

## API Endpoints

### Get Insights

```
GET /insights
```

Returns category-wise trends including keywords and headlines.

### Get Category Data

```
GET /category/{category_name}
```

Returns insights for a specific category.

### Top Categories

```
GET /top-categories
```

Returns the most active categories based on news volume.

### Health Check

```
GET /health
```

Checks if the API is running.

---

## Installation and Setup

### Clone the repository

```
git clone https://github.com/your-username/news-analytics-system.git
cd news-analytics-system
```

### Install dependencies

```
pip install -r requirements.txt
```

### Run the backend API

```
uvicorn app.api:app --reload
```

### Run the data pipeline (optional)

```
python run_pipeline.py
```

---

## How It Works

1. News headlines are scraped from online sources
2. Data is stored in a database
3. Text is cleaned and processed
4. Keywords and trends are extracted
5. News is categorized into domains
6. Results are served through API endpoints
7. Frontend displays insights

---

## Key Highlights

* Designed and implemented a complete data pipeline
* Applied recency-based weighting for trend detection
* Built a rule-based multi-category classification system
* Developed REST APIs for accessing analytics results
* Integrated backend with a frontend interface

---

## Future Improvements

* Improve categorization using advanced techniques
* Deploy the system on cloud infrastructure
* Add real-time data streaming
* Enhance frontend design and interactivity

---

## Author

Vansh
