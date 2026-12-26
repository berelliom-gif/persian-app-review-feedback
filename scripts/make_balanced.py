"""Create the class-balanced dataset by random undersampling (no duplicated rows).

Usage (from the repository root):  python scripts/make_balanced.py
Input : data/dataset_full.csv      (all labeled reviews, natural class distribution)
Output: data/dataset_balanced.csv and .json  (the same number of reviews for every class)
"""
import json
import pandas as pd

SEED = 42
df = pd.read_csv("data/dataset_full.csv", dtype={"id": str})

n = df.label.value_counts().min()  # size of the smallest class
balanced = (
    df.groupby("label")
      .sample(n=n, random_state=SEED)         # n random reviews from every class
      .sample(frac=1, random_state=SEED)      # shuffle rows
      .reset_index(drop=True)
)
balanced.to_csv("data/dataset_balanced.csv", index=False)
records = balanced.astype(object).where(balanced.notna(), None).to_dict("records")
with open("data/dataset_balanced.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2, default=int)
print(f"{n} reviews per class, {len(balanced)} reviews in total")
print(balanced.label.value_counts().to_dict())
