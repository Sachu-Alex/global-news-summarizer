import requests
from bs4 import BeautifulSoup

def scrape_google_news():
    rss_url = "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en"
    response = requests.get(rss_url)

    if response.status_code != 200:
        print(f"[Error] Failed to fetch RSS feed: {response.status_code}")
        return []

    soup = BeautifulSoup(response.content, "lxml-xml")
    items = soup.find_all("item")

    articles = []
    for item in items:
        title = item.title.text.strip()
        link = item.link.text.strip()
        articles.append({"title": title, "link": link})

    print(f"[Scraped {len(articles)} headlines.]")
    return articles
