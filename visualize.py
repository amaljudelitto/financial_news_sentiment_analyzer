import matplotlib.pyplot as plt
import seaborn as sns


def plot_sentiment_trend(df, output_path="sentiment_trend.png"):
    if df.empty:
        print("No sentiment data available to plot.")
        return

    plt.figure(figsize=(12, 6))
    sns.lineplot(
        data=df,
        x="date",
        y="mean_sentiment",
        hue="ticker",
        size="headline_count",
        sizes=(40, 180),
        marker="o",
    )
    plt.axhline(0.0, linestyle="--", linewidth=1, color="gray", alpha=0.7)
    plt.title("Daily Mean News Sentiment & Coverage Volume")
    plt.ylabel("Mean VADER Compound Score (-1 to +1)")
    plt.xlabel("Date")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.show()
