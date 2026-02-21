import requests

def summarize_articles(articles, ollama_url, model):
    if not articles:
        return "No new articles found today."

    corpus = "\n\n".join(
        f"[{a['source']}] {a['title']}\n"
        f"**Summary:**\n{a['summary']}\n"
        f"**Text:**\n{a['text']}"
        for a in articles
    )

    prompt = f"""
You are summarizing daily local and state news.

From the following articles:
- Identify the main news topics of the day
- Group related stories together
- Highlight major civic, public safety, government, or community issues
- Keep it concise and factual
- Add links to the relevant stories under each summary

Articles:
{corpus}

Return a bullet-point summary organized by topic.
"""

    response = requests.post(
        ollama_url,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False
        },
        timeout=12000
    )

    response.raise_for_status()
    return response.json()["response"]
