import yake

def generate_tags(text):

    extractor = yake.KeywordExtractor(top=5)

    keywords = extractor.extract_keywords(text)

    tags = [k[0] for k in keywords]

    return tags