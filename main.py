from app.scraper import scrape_google_news
from app.summarizer import summarize_topic
from app.topics import cluster_headlines
from app.utils import save_summary, save_raw_articles

def run_news_summary_pipeline():
    print("\n[ Scraping Google News... ]")
    articles = scrape_google_news()
    headlines = [a["title"] for a in articles if a["title"]]
    save_raw_articles(articles)

    print(f"\n[ Clustering {len(headlines)} headlines... ]")
    clusters = cluster_headlines(headlines)

    print("\n[ Generating summaries... ]")
    results = []
    for i, cluster in enumerate(clusters):
        try:
            summary = summarize_topic(cluster)
            results.append({"cluster": cluster, "summary": summary})
        except Exception as e:
            results.append({"cluster": cluster, "summary": f"[Error] Could not summarize: {str(e)}"})

    save_summary(results)
    print("\nSummary pipeline complete.")



if __name__ == "__main__":
    run_news_summary_pipeline()
