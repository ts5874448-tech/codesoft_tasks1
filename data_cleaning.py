"""
TASK 1: DATA CLEANING & PREPROCESSING
"""

import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RAW_FILE = BASE_DIR / "data" / "raw_dataset.csv"
CLEANED_FILE = BASE_DIR / "data" / "cleaned_dataset.csv"

print("=" * 60)
print("TASK 1: DATA CLEANING & PREPROCESSING")
print("=" * 60)

# 1. Load dataset
df = pd.read_csv("raw_dataset.csv")

print("\n1. DATASET LOADED")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Inspect structure
print("\n2. FIRST 5 ROWS")
print(df.head())

print("\n3. DATA TYPES")
print(df.dtypes)

print("\n4. DATASET INFORMATION")
df.info()

# 3. Identify missing values
print("\n5. MISSING VALUES BEFORE CLEANING")
print(df.isnull().sum())

# 4. Identify duplicates
print("\n6. DUPLICATES BEFORE CLEANING")
print("Duplicate rows:", df.duplicated().sum())

# 5. Identify unique/inconsistent entries
print("\n7. UNIQUE GENDER VALUES BEFORE CLEANING")
print(df["Gender"].unique())

print("\n8. UNIQUE CITY VALUES BEFORE CLEANING")
print(df["City"].unique())

# 6. Standardize missing-value indicators
missing_indicators = [
    "", " ", "NA", "N/A", "n/a",
    "NULL", "null", "None", "none", "-"
]
df = df.replace(missing_indicators, np.nan)

# 7. Strip whitespace
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# 8. Standardize gender
gender_map = {
    "male": "Male",
    "m": "Male",
    "MALE": "Male",
    "female": "Female",
    "f": "Female",
    "FEMALE": "Female"
}
df["Gender"] = df["Gender"].str.lower().map(gender_map)

# 9. Standardize city names
df["City"] = df["City"].str.title()

# 10. Correct data types
df["Employee_ID"] = pd.to_numeric(
    df["Employee_ID"], errors="coerce"
).astype("Int64")

df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

df["Join_Date"] = pd.to_datetime(
    df["Join_Date"], errors="coerce"
)

# 11. Handle invalid values
# Age should reasonably be between 18 and 80.
df.loc[(df["Age"] < 18) | (df["Age"] > 80), "Age"] = np.nan

# Salary cannot be negative.
df.loc[df["Salary"] < 0, "Salary"] = np.nan

# 12. Remove duplicate records
duplicates_removed = df.duplicated().sum()
df = df.drop_duplicates().copy()

# 13. Handle missing numeric values using median
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

# 14. Handle missing categorical values using mode
df["Gender"] = df["Gender"].fillna(df["Gender"].mode()[0])
df["City"] = df["City"].fillna(df["City"].mode()[0])

# Email is not safely inferable, so use a transparent placeholder.
df["Email"] = df["Email"].fillna("not_provided@example.com")

# 15. Final checks
print("\n" + "=" * 60)
print("FINAL CLEANING RESULTS")
print("=" * 60)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicate rows after cleaning:")
print(df.duplicated().sum())

print("\nFinal data types:")
print(df.dtypes)

print("\nCleaned dataset:")
print(df.head())

# 16. Save cleaned CSV
df.to_csv("cleaned_dataset", index=False)

print("\n" + "=" * 60)
print("TASK 1 COMPLETED SUCCESSFULLY")
print("=" * 60)
print("Duplicates removed:", duplicates_removed)
print("Final rows:", len(df))
print("Final columns:", len(df.columns))
print("Cleaned file:", CLEANED_FILE)
