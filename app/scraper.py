"""
News Scraper Module
==================

This module handles fetching news articles from Google News RSS feed.
It parses the XML feed and extracts article titles and links.

Dependencies:
- requests: For HTTP requests to the RSS feed
- BeautifulSoup: For parsing XML content

Author: Global News Tracker
"""

import requests
from bs4 import BeautifulSoup


def scrape_google_news():
    """
    Scrape latest news articles from Google News RSS feed.
    
    This function fetches the Google News RSS feed for Indian English news
    and extracts article titles and links from the XML content.
    
    Returns:
        list: A list of dictionaries, each containing:
            - title (str): The article headline
            - link (str): The URL to the full article
            
        Returns an empty list if the request fails or no articles are found.
        
    Raises:
        requests.RequestException: If the HTTP request fails
        
    Example:
        >>> articles = scrape_google_news()
        >>> print(f"Found {len(articles)} articles")
        >>> if articles:
        ...     print(f"First headline: {articles[0]['title']}")
    """
    # Google News RSS feed URL for Indian English news
    rss_url = "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en"
    
    try:
        # Fetch the RSS feed content
        response = requests.get(rss_url)
        
        # Check if the request was successful
        if response.status_code != 200:
            print(f"[Error] Failed to fetch RSS feed: {response.status_code}")
            return []

        # Parse the XML content using BeautifulSoup
        soup = BeautifulSoup(response.content, "lxml-xml")
        
        # Find all news item elements in the RSS feed
        items = soup.find_all("item")

        articles = []
        # Extract title and link from each news item
        for item in items:
            # Get the article title and clean whitespace
            title = item.title.text.strip()
            
            # Get the article link
            link = item.link.text.strip()
            
            # Add the article to our collection
            articles.append({"title": title, "link": link})

        print(f"[Scraped {len(articles)} headlines.]")
        return articles
        
    except requests.RequestException as e:
        print(f"[Error] Network error while fetching RSS feed: {e}")
        return []
    except Exception as e:
        print(f"[Error] Unexpected error during scraping: {e}")
        return []