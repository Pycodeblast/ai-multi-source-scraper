import requests
from bs4 import BeautifulSoup

from utils.tagging import generate_tags
from utils.chunking import chunk_text
from scoring.trust_score import calculate_trust_score


def scrape_pubmed(url):

    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    title = soup.find("h1").text

    abstract = soup.find("div", class_="abstract-content").text

    authors = soup.find_all("a", class_="full-name")

    author_names = [a.text for a in authors]

    tags = generate_tags(abstract)

    chunks = chunk_text(abstract)

    trust = calculate_trust_score(author_names, url, "2019")

    return {
        "source_url": url,
        "source_type": "pubmed",
        "author": author_names,
        "published_date": "2019",
        "language": "en",
        "region": "",
        "topic_tags": tags,
        "trust_score": trust,
        "content_chunks": chunks
    }