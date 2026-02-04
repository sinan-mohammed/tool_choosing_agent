POSITIVE = ["good", "great", "awesome", "love"]
NEGATIVE = ["bad", "worst", "hate", "poor"]

def run(data):
    results = []
    for text in data:
        score = 0
        for p in POSITIVE:
            if p in text.lower():
                score += 1
        for n in NEGATIVE:
            if n in text.lower():
                score -= 1
        results.append({"sentiment": "positive" if score > 0 else "negative"})
    return results
