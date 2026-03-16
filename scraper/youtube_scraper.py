from youtube_transcript_api import YouTubeTranscriptApi
from langdetect import detect

from utils.tagging import generate_tags
from utils.chunking import chunk_text
from scoring.trust_score import calculate_trust_score


def scrape_youtube(video_id):

    try:
        api = YouTubeTranscriptApi()
        transcript = api.fetch(video_id)

        text = " ".join([t.text for t in transcript])

    except:
        text = "Transcript not available"

    if len(text) > 50:
        language = detect(text)
    else:
        language = "unknown"

    tags = generate_tags(text)

    chunks = chunk_text(text)

    trust = calculate_trust_score("youtube_channel", "youtube.com", "2023")

    return {
        "source_url": f"https://youtube.com/watch?v={video_id}",
        "source_type": "youtube",
        "author": "youtube_channel",
        "published_date": "2023",
        "language": language,
        "region": "",
        "topic_tags": tags,
        "trust_score": trust,
        "content_chunks": chunks
    }