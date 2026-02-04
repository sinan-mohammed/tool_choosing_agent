from transformers import pipeline

def run(data):
    classifier = pipeline("sentiment-analysis")
    return classifier(data)
