from transformers import pipeline

sentiment_pipeline = None

def load_models():
    global sentiment_pipeline

    if sentiment_pipeline is None:
        print("Loading sentiment model...")
        sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model="distilbert-base-uncased-finetuned-sst-2-english"
        )

def generate_summary(review, sentiment):
    """
    Smart summary without LLM issues
    """

    review = review.replace("\n", " ").strip()

   
    sentences = review.split(".")
    sentences = [s.strip() for s in sentences if len(s.strip()) > 50]

    if len(sentences) == 0:
        return review[:120]

    base = sentences[0]

    
    if sentiment == "NEGATIVE":
        return f"Negative experience: {base[:100]}"
    elif sentiment == "POSITIVE":
        return f"Positive feedback: {base[:100]}"
    else:
        return base[:120]

def analyze_review(review):

    try:
        load_models()

        sentiment = sentiment_pipeline(review[:512])[0]['label']

        summary = generate_summary(review, sentiment)

        return sentiment, summary

    except Exception as e:
        print("LLM Error:", e)
        return "ERROR", "Summary failed"