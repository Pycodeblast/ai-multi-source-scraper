# Multi-Source Data Scraper & Trust Scoring System

## Overview

This project implements a data scraping pipeline that collects structured content from multiple sources including blogs, YouTube videos, and PubMed articles. The system also calculates a trust score to evaluate the reliability of each source.

## Tools and Libraries

* Python
* BeautifulSoup
* Requests
* youtube-transcript-api
* langdetect
* YAKE (keyword extraction)

## Scraping Approach

Three different scrapers were implemented:

### Blog Scraper

Extracts:

* Author
* Publication date
* Article text
* Paragraph content

### YouTube Scraper

Extracts:

* Transcript
* Video metadata
* Channel information

### PubMed Scraper

Extracts:

* Article title
* Authors
* Abstract
* Publication information

## Topic Tagging

Topic tags are generated using YAKE keyword extraction which identifies the most relevant keywords from the content.

## Content Chunking

Long articles are divided into smaller segments (150 words per chunk) to support downstream processing.

## Trust Score Design

Trust Score = f(author credibility, citation count, domain authority, recency, medical disclaimer presence)

Weighted scoring model:

* Author credibility: 0.25
* Citation count: 0.20
* Domain authority: 0.20
* Recency: 0.20
* Medical disclaimer presence: 0.15

Final score ranges between **0 and 1**.

## Edge Cases Handled

* Missing author information
* Missing publish date
* Missing transcript
* Non-English content
* Long articles

## Limitations

* Some websites restrict scraping
* Domain authority is simplified
* Citation count is estimated

## How to Run

Install dependencies:

pip install requests beautifulsoup4 youtube-transcript-api langdetect yake

Run:

python main.py
