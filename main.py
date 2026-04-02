from scraper.scraper import scrape_reviews
from preprocessing.cleaner import clean_text
from llm.analyzer import analyze_review
import pandas as pd

def main():

    url = input("Enter Amazon review URL: ")

    print("\n Scraping reviews...")
    reviews = scrape_reviews(url, max_pages=5)

    print(f"\nTotal reviews scraped: {len(reviews)}")

    if len(reviews) == 0:
        print(" No reviews found. Exiting.")
        return

    results = []

    
    for i, r in enumerate(reviews[:50]):

        print(f"\nProcessing review {i+1}...")

        cleaned = clean_text(r["review"])

        if not cleaned:
            continue

        sentiment, summary = analyze_review(cleaned)

        results.append({
            "review": cleaned,
            "rating": r["rating"],
            "date": r["date"],
            "sentiment": sentiment,
            "summary": summary
        })

    df = pd.DataFrame(results)
    df.to_csv("output/results.csv", index=False)

    print("\nDone! Saved to output/results.csv")

if __name__ == "__main__":
    main()