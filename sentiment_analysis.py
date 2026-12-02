import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def classify_sentiment(compound_score: float) -> str:
    if compound_score >= 0.05:
        return "Positive"
    if compound_score <= -0.05:
        return "Negative"
    return "Neutral"


def analyze_sentiment(news):
    if not news:
        return pd.DataFrame(
            columns=[
                "ticker",
                "date",
                "headline_count",
                "mean_sentiment",
                "positive_share",
                "negative_share",
            ]
        )

    analyzer = SentimentIntensityAnalyzer()
    rows = []

    for article in news:
        title = str(article.get("title", "")).strip()
        date_str = str(article.get("date", ""))[:10]
        if not title:
            continue
        compound = analyzer.polarity_scores(title)["compound"]
        rows.append({
            "ticker": article.get("ticker", "UNKNOWN"),
            "date": date_str,
            "compound": compound,
            "label": classify_sentiment(compound),
        })

    if not rows:
        return pd.DataFrame(
            columns=[
                "ticker",
                "date",
                "headline_count",
                "mean_sentiment",
                "positive_share",
                "negative_share",
            ]
        )

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])

    daily_df = (
        df.groupby(["ticker", "date"], as_index=False)
        .agg(
            headline_count=("compound", "count"),
            mean_sentiment=("compound", "mean"),
            positive_share=("label", lambda s: (s == "Positive").mean()),
            negative_share=("label", lambda s: (s == "Negative").mean()),
        )
        .sort_values(["date", "ticker"])
        .reset_index(drop=True)
    )
    return daily_df
