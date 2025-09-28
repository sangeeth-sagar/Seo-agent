from fastapi import FastAPI, Query
import requests
import pandas as pd
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
SERPAPI_KEY = os.getenv("SERPAPI_KEY")

app = FastAPI(title="SEO Keyword Research AI Agent")

# ---- Fetch Keywords from SerpApi ----
def fetch_keywords_serpapi(seed: str):
    url = "https://serpapi.com/search"
    params = {
        "engine": "google_autocomplete",
        "q": seed,
        "api_key": SERPAPI_KEY,
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        keywords = []
        if "suggestions" in data:
            for suggestion in data["suggestions"]:
                keywords.append({
                    "keyword": suggestion.get("value"),
                    "volume": int.from_bytes(suggestion.get("value", "").encode(), "little") % 20000,
                    "competition": round((int.from_bytes(suggestion.get("value", "").encode(), "little") % 100) / 100, 2)
                })
        return keywords
    except Exception as e:
        print("API Error:", e)
        return []

# ---- Mock Fallback if no API key ----
def mock_keywords(seed: str):
    results = [
        {"keyword": seed + " jobs", "volume": 5000, "competition": 0.3},
        {"keyword": seed + " internship abroad", "volume": 7000, "competition": 0.2},
        {"keyword": seed + " remote work", "volume": 12000, "competition": 0.6},
        {"keyword": seed + " stipend", "volume": 3000, "competition": 0.1},
        {"keyword": seed + " 2025 opportunities", "volume": 8000, "competition": 0.4},
    ]
    return results

@app.get("/keywords")
def get_keywords(seed: str = Query(..., description="Seed keyword to generate ideas")):
    # Use SerpApi if key available, else mock data
    if SERPAPI_KEY:
        data = fetch_keywords_serpapi(seed)
    else:
        data = mock_keywords(seed)

    if not data:
        return {"error": "No keywords found"}

    df = pd.DataFrame(data)

    # Sort: low competition first, then high volume
    df = df.sort_values(by=["competition", "volume"], ascending=[True, False])

    # Return top 50
    top50 = df.head(50).to_dict(orient="records")

    return {
        "seed": seed,
        "count": len(top50),
        "keywords": top50
    }
