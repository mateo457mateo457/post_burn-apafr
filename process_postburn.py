"""Describe the columns of the Post Burn ALL DATA file."""
from pathlib import Path

import pandas as pd

RAW = Path("data/raw/postburn_all_data_2026-04-30/"
           "Post Burn 2017-2023 ALL DATA FINAL 2025JAN27.xlsx")

df = pd.read_excel(RAW)

summary = pd.DataFrame({
    "dtype": df.dtypes.astype(str),
    "non_null": df.notna().sum(),
    "unique": df.nunique(),
    "example": pd.Series({c: df[c].dropna().unique()[:5].tolist() for c in df}),
})

print(f"Rows: {len(df):,}")
print(summary.to_string())
summary.to_csv("tables/explore_raw_columns.csv")

df = df.drop(columns=["DateNormalized", "BurnDateNormalized"])
df.to_csv("data/processed/postburn.csv", index=False)
print(f"{len(df):,} rows, {df.shape[1]} columns -> data/processed/postburn.csv")
