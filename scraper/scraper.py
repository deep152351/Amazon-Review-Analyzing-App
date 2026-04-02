from playwright.sync_api import sync_playwright

def scrape_reviews(base_url, max_pages=5):
    reviews = []

    if "amazon" not in base_url:
        print("Only Amazon review pages supported")
        return []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        for page_num in range(1, max_pages + 1):
            url = f"{base_url}?pageNumber={page_num}"
            print(f"\n Scraping page {page_num}...")

            try:
                page.goto(url, timeout=60000)
                page.wait_for_timeout(4000)
            except:
                print("Failed to load page")
                continue

            review_blocks = page.query_selector_all('[data-hook="review"]')

            print(f"Found {len(review_blocks)} reviews")

            if len(review_blocks) == 0:
                print("No more reviews. Stopping.")
                break

            for r in review_blocks:
                try:
                    text = r.query_selector('[data-hook="review-body"]').inner_text()
                    rating = r.query_selector('[data-hook="review-star-rating"]').inner_text()
                    date = r.query_selector('[data-hook="review-date"]').inner_text()

                    reviews.append({
                        "review": text,
                        "rating": rating,
                        "date": date
                    })

                except:
                    continue

        browser.close()

    return reviews