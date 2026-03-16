import json

from scraper.blog_scraper import scrape_blog
from scraper.youtube_scraper import scrape_youtube
from scraper.pubmed_scraper import scrape_pubmed


data = []

# Blogs
data.append(scrape_blog("https://www.geeksforgeeks.org/machine-learning/"))
data.append(scrape_blog("https://www.geeksforgeeks.org/artificial-intelligence-introduction/"))
data.append(scrape_blog("https://www.geeksforgeeks.org/deep-learning/"))

# YouTube
data.append(scrape_youtube("aircAruvnKk"))
data.append(scrape_youtube("ua-CiDNNj30"))

# PubMed
data.append(scrape_pubmed("https://pubmed.ncbi.nlm.nih.gov/31452104/"))

with open("output/scraped_data.json", "w") as f:
    json.dump(data, f, indent=4)

print("Scraping completed successfully")