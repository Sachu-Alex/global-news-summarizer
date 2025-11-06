"""
Global News Tracker - Main Pipeline
===================================

This script orchestrates the complete news tracking pipeline:
1. Scrapes recent news articles from Google News
2. Groups similar headlines using clustering
3. Generates AI-powered summaries for each topic cluster
4. Saves results for analysis

Author: Global News Tracker
"""

from app.scraper import scrape_google_news
from app.summarizer import summarize_topic
from app.topics import cluster_headlines
from app.utils import save_summary, save_raw_articles


def run_news_summary_pipeline():
    """
    Execute the complete news summarization pipeline.
    
    This function coordinates all the steps needed to fetch, process,
    and summarize news articles into digestible topic clusters.
    
    Pipeline Steps:
    1. Scrape latest news articles from Google News
    2. Extract headlines from the articles
    3. Save raw articles for backup
    4. Group similar headlines into topic clusters
    5. Generate AI summaries for each cluster
    6. Save the final results with summaries
    
    Raises:
        Exception: If any step in the pipeline fails, errors are caught
                  and logged in the summary results
    """
    print("\n[ Scraping Google News... ]")
    # Fetch the latest news articles from Google News RSS feed
    articles = scrape_google_news()
    
    # Extract headlines for clustering, filtering out empty titles
    headlines = [a["title"] for a in articles if a["title"]]
    
    # Save raw articles as backup before processing
    save_raw_articles(articles)

    print(f"\n[ Clustering {len(headlines)} headlines... ]")
    # Group similar headlines together using semantic similarity
    clusters = cluster_headlines(headlines)

    print("\n[ Generating summaries... ]")
    results = []
    
    # Process each cluster to generate a summary
    for i, cluster in enumerate(clusters):
        try:
            # Generate AI-powered summary for this topic cluster
            summary = summarize_topic(cluster)
            results.append({"cluster": cluster, "summary": summary})
        except Exception as e:
            # If summarization fails, log the error but continue processing
            results.append({
                "cluster": cluster, 
                "summary": f"[Error] Could not summarize: {str(e)}"
            })

    # Save the final results with summaries
    save_summary(results)
    print("\nSummary pipeline complete.")


if __name__ == "__main__":
    # Run the main pipeline when script is executed directly
    run_news_summary_pipeline()