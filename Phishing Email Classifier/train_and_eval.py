#!/usr/bin/env python3
"""
Train a phishing email classifier (TF-IDF + Logistic Regression).
Expected input CSV columns: text,label  (label: 0 or 1)
Usage:
  python train_and_eval.py --data emails.csv --model phish_model.joblib
"""
import argparse, pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True)
    parser.add_argument("--model", default="phish_model.joblib")
    args = parser.parse_args()

    df = pd.read_csv(args.data)
    if 'text' not in df.columns or 'label' not in df.columns:
        print("CSV must contain 'text' and 'label' columns"); return

    X_train, X_test, y_train, y_test = train_test_split(df['text'], df['label'], test_size=0.2, random_state=42, stratify=df['label'])
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(max_features=20000, ngram_range=(1,2))),
        ("clf", LogisticRegression(max_iter=1000))
    ])
    pipeline.fit(X_train, y_train)
    preds = pipeline.predict(X_test)
    print(classification_report(y_test, preds))
    joblib.dump(pipeline, args.model)
    print("Model saved to", args.model)

if __name__ == "__main__":
    main()
