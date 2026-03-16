# Multi-Source Data Scraper and Trust Scoring System

## 1. Introduction

The goal of this project is to build a system that collects and structures information from multiple online sources such as blogs, YouTube videos, and PubMed articles. The system extracts relevant metadata and content, generates topic tags, divides long text into smaller chunks, and assigns a trust score to each source.

This structured dataset can later be used for AI applications such as retrieval systems, knowledge bases, or large language model pipelines.

---

## 2. Data Sources

The system collects data from three types of sources:

### Blogs

Blog articles are scraped using HTTP requests and parsed using BeautifulSoup. The scraper extracts the following information:

* Article text
* Author (if available)
* Publication date
* Source URL

Example sources include technology blogs and educational articles.

### YouTube Videos

YouTube videos are processed using the `youtube-transcript-api`. The system retrieves the transcript of the video and treats it as textual content. The following information is extracted:

* Video URL
* Transcript text
* Channel information

### PubMed Articles

Scientific articles from PubMed are scraped using HTML parsing. The scraper extracts:

* Article title
* Abstract
* Author list
* Publication details

---

## 3. Data Processing Pipeline

After collecting the raw content, the system performs several processing steps.

### Language Detection

The language of the content is identified using the `langdetect` library. This ensures the system can identify non-English content and maintain consistent metadata.

### Content Chunking

Long pieces of text are divided into smaller segments (chunks) of approximately 150 words. Chunking helps make the data easier to process for downstream AI models such as embeddings or retrieval systems.

### Topic Tag Extraction

Topic tags are generated using the YAKE keyword extraction algorithm. YAKE identifies the most relevant keywords from the text based on frequency and statistical importance.

Each source is assigned approximately five topic tags.

---

## 4. Trust Score Design

A heuristic trust scoring model is implemented to estimate the reliability of each source.

The trust score is calculated using several factors:

* Author credibility
* Citation count (for scientific articles)
* Domain authority
* Content recency
* Presence of medical or scientific disclaimers

Each factor is assigned a weight in the scoring formula:

Trust Score =
0.25 × Author Credibility +
0.20 × Citation Count +
0.20 × Domain Authority +
0.20 × Recency +
0.15 × Disclaimer Presence

The final trust score ranges between **0 and 1**, where higher scores indicate more reliable sources.

---

## 5. Edge Cases Handled

Several edge cases were considered during implementation:

* Missing author information
* Missing publication dates
* Non-English content
* Missing transcripts in YouTube videos
* Very long articles

In such cases, the system assigns default values or safely skips unavailable data.

---

## 6. Limitations

Although the system performs basic trust scoring and data extraction, there are some limitations:

* Domain authority is approximated rather than calculated using real SEO metrics.
* Citation counts may not always be available for all sources.
* Some websites may restrict scraping due to anti-bot mechanisms.
* Keyword extraction quality depends on the input text.

---

## 7. Conclusion

This project demonstrates a pipeline that collects information from multiple sources, processes textual data, extracts topics, and assigns trust scores. The structured output can support many AI applications such as search systems, knowledge graphs, or retrieval-augmented generation pipelines.

The modular architecture also allows the system to be extended with additional data sources or more advanced scoring models in the future.
