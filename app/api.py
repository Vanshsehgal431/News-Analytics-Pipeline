from fastapi import FastAPI

from src.transform import extract_trending_with_weight, get_category_insights, load_data

app = FastAPI()


@app.get("/")
def home():
    return {"message": "News Analytics API"}


@app.get("/trends")
def get_trends():
    df = load_data().tail(200)
    trends = extract_trending_with_weight(df)

    return trends


@app.get("/insights")
def get_insights():
    df = load_data().tail(200)
    return get_category_insights(df)
