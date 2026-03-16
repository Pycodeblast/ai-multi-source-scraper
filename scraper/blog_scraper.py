import requests
from bs4 import BeautifulSoup
from langdetect import detect

from utils.tagging import generate_tags
from utils.chunking import chunk_text
from scoring.trust_score import calculate_trust_score


def scrape_blog(url):

    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    title = soup.title.text if soup.title else ""

    author_tag = soup.find("meta", {"name": "author"})
    author = author_tag["content"] if author_tag else "unknown"

    paragraphs = soup.find_all("p")
    text = " ".join([p.text for p in paragraphs])

    if len(text.strip()) > 50:
        language = detect(text)
    else:
        language = "unknown"

    tags = generate_tags(text)

    chunks = chunk_text(text)

    trust = calculate_trust_score(author, url, "2023")

    return {
        "source_url": url,
        "source_type": "blog",
        "author": author,
        "published_date": "2023",
        "language": language,
        "region": "",
        "topic_tags": tags,
        "trust_score": trust,
        "content_chunks": chunks
    }