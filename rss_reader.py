import feedparser
from datetime import datetime, timedelta, timezone
import requests
from bs4 import BeautifulSoup

def parse_feed(feed_url):
    return feedparser.parse(feed_url)

def entry_within_window(entry, lookback_hours):
    if not hasattr(entry, "published_parsed"):
        return True

    published = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
    cutoff = datetime.now(timezone.utc) - timedelta(hours=lookback_hours)
    return published >= cutoff

def collect_recent_articles(feeds, lookback_hours):
    articles = []

    for feed in feeds:
        parsed = parse_feed(feed["url"])
        for entry in parsed.entries:
            if entry_within_window(entry, lookback_hours):
                # Get the text of the article
                entry_url = entry.link
                response = requests.get(entry_url)
                soup = BeautifulSoup(response.content, 'html.parser')
                text = soup.get_text()

                articles.append({
                    "source": feed["name"],
                    "title": entry.title,
                    "link": entry.link,
                    "summary": getattr(entry, "summary", ""),
                    "text": text  # Add the article's text
                })

    return articles
