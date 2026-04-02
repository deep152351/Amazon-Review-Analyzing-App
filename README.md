# AI-Powered Amazon Review Analyzer

## Overview

This project is a Python-based application that extracts customer reviews from Amazon product pages and performs structured analysis using natural language processing techniques. The system scrapes review data, preprocesses the text, classifies sentiment, and generates concise summaries for each review.

The objective of this project is to demonstrate the integration of web scraping, data preprocessing, and machine learning-based text analysis into a modular and robust pipeline.

---

## Key Features

* Scrapes customer reviews from Amazon product review pages
* Supports multi-page extraction (configurable, default up to 5 pages)
* Extracts review text, rating, and date
* Cleans and preprocesses text data
* Performs sentiment analysis using transformer-based models
* Generates short, meaningful summaries aligned with sentiment
* Stores structured output in CSV format
* Modular design for scalability and clarity

---

## Sample Product URL

Use the following Amazon product link for testing:

https://www.amazon.in/Leos-Fitness-Shoes-Waterproof-Activities/dp/B0DBVKLBYD/?_encoding=UTF8&pd_rd_w=u9Ra6&content-id=amzn1.sym.1cde463e-0316-4b4b-a52e-a6bd52339fb2&pf_rd_p=1cde463e-0316-4b4b-a52e-a6bd52339fb2&pf_rd_r=C9T075RQK5PXHGR2E2V9&pd_rd_wg=UEh7C&pd_rd_r=5a6eb981-b103-499f-b467-d364d3f0f452&ref_=pd_hp_d_atf_dealz_cs&th=1&psc=1

---
## Video Demonstration 

[Demo:](https://drive.google.com/drive/folders/1_e2G-z11WBlBdFQFon876efuADNxcf8Y?usp=sharing)

## Project Structure

```
review-analyzer/
│
├── main.py
├── requirements.txt
├── README.md
│
├── scraper/
│   └── scraper.py
│
├── preprocessing/
│   └── cleaner.py
│
├── llm/
│   └── analyzer.py
│
├── output/
│   └── results.csv
```

---

## System Architecture

1. Input Layer
   User provides an Amazon product URL

2. Scraping Layer
   Playwright is used to load dynamic content and extract reviews

3. Preprocessing Layer
   Text is cleaned to remove noise and encoding issues

4. Analysis Layer

   * Sentiment classification using transformer models
   * Summary generation aligned with sentiment

5. Storage Layer
   Results are stored in CSV format

---

## Technologies Used

* Python
* Playwright
* Hugging Face Transformers
* Pandas
* Regular Expressions

---

## Installation and Setup

### 1. Clone the repository

```
git clone <your-repo-link>
cd review-analyzer
```

### 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
playwright install
```

---

## Running the Application

```
python main.py
```

Enter the Amazon product URL when prompted.

---

## Output

Results are saved in:

```
output/results.csv
```

Columns include:

* review
* rating
* date
* sentiment
* summary

---

## Design Decisions

* Playwright is used to handle dynamic content and avoid incomplete scraping
* The system is focused on Amazon to ensure reliability
* A hybrid approach is used for analysis:

  * Transformer-based sentiment classification
  * Controlled summarization logic for stability
* Pagination is limited to prevent blocking

---

## Limitations

* Currently supports Amazon review pages only
* Dependent on page structure (may break if layout changes)
* Lightweight summarization approach
* Possible interruptions due to anti-bot mechanisms

---

## Future Improvements

* Multi-platform support
* Advanced LLM-based summarization
* Async scraping for scalability
* Dashboard for visualization
* Keyword and topic extraction

---

