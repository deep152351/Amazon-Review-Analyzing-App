def get_prompt(review):
    return f"""
You are a product review analyst.

Analyze the review and provide:
1. Sentiment (Positive / Neutral / Negative)
2. A short summary (max 20 words)

Review:
{review}
"""