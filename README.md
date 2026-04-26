# Scalable Sentiment Analysis Pipeline (PySpark)

## Overview

This project implements a scalable sentiment analysis pipeline using PySpark. It processes review data, performs NLP preprocessing, trains a machine learning model, and generates sentiment predictions along with summary insights.

---

## Features

* Distributed data processing using PySpark
* Text preprocessing (tokenization and stopword removal)
* Machine learning pipeline using TF-IDF and Logistic Regression
* Sentiment prediction for text reviews
* Aggregation of prediction results

---

## Project Structure

```
sentiment-analysis/
 ├── pipeline/
 │    ├── data_ingestion.py
 │    ├── preprocessing.py
 │    ├── model_training.py
 │
 ├── sentiment_pipeline.py
 ├── requirements.txt
 ├── README.md
```

---

## How It Works

1. **Data Ingestion**

   * Loads CSV data using Spark

2. **Preprocessing**

   * Tokenizes text
   * Removes stopwords

3. **Model Training**

   * Converts text into features using TF-IDF
   * Trains Logistic Regression model

4. **Prediction**

   * Generates sentiment predictions

5. **Aggregation**

   * Counts predictions to analyze distribution

---

## How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run the pipeline

```
python sentiment_pipeline.py
```

---

## Input Format

The dataset must be a CSV file (`reviews.csv`) with columns:

```
review_text, sentiment
```

Example:

```
"This phone is great","positive"
"Battery is bad","negative"
```

---

## Output

* Sample predictions:

  ```
  review_text → prediction
  ```

* Aggregated summary:

  ```
  prediction → count
  ```

---

## Prediction Labels

* 0 → Negative
* 1 → Positive
* 2 → Neutral

---

## Tech Stack

* Python
* PySpark
* Spark ML (TF-IDF + Logistic Regression)

---

## Author

Jershom
M.Tech Data Science
