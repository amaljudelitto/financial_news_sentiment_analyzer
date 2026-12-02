import json
import os
import requests


COMPANY_QUERIES = {
    "RELIANCE.NS": "Reliance Industries",
    "TCS.NS": "Tata Consultancy Services OR TCS",
    "INFY.NS": "Infosys",
}


def fetch_news(tickers, output_path="data/sample_headlines.json", page_size=10, language="en"):
    api_key = os.getenv("NEWS_API_KEY", "").strip()
    all_news = []

    if not api_key:
        if os.path.exists(output_path):
            with open(output_path, "r", encoding="utf-8") as f:
                return json.load(f)
        raise ValueError(
            "Set NEWS_API_KEY environment variable or place sample headlines at data/sample_headlines.json."
        )

    for ticker in tickers:
        query = COMPANY_QUERIES.get(ticker, ticker)
        url = "https://newsapi.org/v2/everything"
        params = {
            "q": query,
            "language": language,
            "sortBy": "publishedAt",
            "pageSize": page_size,
            "apiKey": api_key,
        }
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            payload = response.json()
        except requests.RequestException:
            continue

        if payload.get("status") != "ok":
            continue

        for article in payload.get("articles", []):
            title = (article.get("title") or "").strip()
            published_at = (article.get("publishedAt") or "")[:10]
            if not title or title == "[Removed]" or len(published_at) != 10:
                continue
            all_news.append({
                "ticker": ticker,
                "title": title,
                "date": published_at,
                "source": (article.get("source") or {}).get("name", "Unknown"),
            })

    out_dir = os.path.dirname(output_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_news, f, indent=2)

    return all_news
