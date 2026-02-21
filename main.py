import yaml
import json
from pathlib import Path
from datetime import datetime
import logging

from rss_reader import collect_recent_articles
from summarizer import summarize_articles

# Configure logging to store logs in a subdirectory named "logs"
LOG_DIR = Path("logs")
if not LOG_DIR.exists():
    LOG_DIR.mkdir()
LOG_FILE = LOG_DIR / "run.log"

# Set up logging with level INFO and file output
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)



STATE_FILE = Path("seen_articles.json")

def load_seen():
    if STATE_FILE.exists():
        return set(json.loads(STATE_FILE.read_text()))
    return set()

def save_seen(seen):
    STATE_FILE.write_text(json.dumps(list(seen)))
def dedupe_articles(articles, seen):
    fresh = []
    for a in articles:
        key = a["link"]
        if key not in seen:
            seen.add(key)
            fresh.append(a)
    return fresh

def main():
    with open("config.yaml", "r") as f:
        config = yaml.safe_load(f)

    # Log loading configuration
    logging.info("Loading configuration...")

    seen = load_seen()

    articles = collect_recent_articles(
        config["feeds"],
        config["settings"]["lookback_hours"]
    )

    logging.info("Collected %d recent articles", len(articles))

    articles = dedupe_articles(articles, seen)

    logging.info("%d unique articles found", len(articles))

    summary = summarize_articles(
        articles,
        config["ollama"]["url"],
        config["ollama"]["model"]
    )

    # Log summary
    logging.info("Generated summary of %d characters", len(summary))

    output_dir = Path("daily_digest")
    if not output_dir.exists():
        output_dir.mkdir()
    time = datetime.now().strftime("%Y-%m-%d")
    with open(output_dir / (time + ".md"), "w", encoding="utf-8") as f:
        f.write("# Daily News Digest\n")
        f.write(f"Date: {time}\n\n")
        f.write(summary)

    # Log output
    logging.info("Written summary named 'Daily News Digest' to %s", output_dir / (time + ".md"))

    save_seen(seen)
    logging.info("Saved seen articles to state file")

if __name__ == "__main__":
    main()
