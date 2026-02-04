from nltk.sentiment import SentimentIntensityAnalyzer
import nltk
nltk.download("vader_lexicon")

def run(data):
    sia = SentimentIntensityAnalyzer()
    results = []
    for text in data:
        results.append(sia.polarity_scores(text))
    return results
