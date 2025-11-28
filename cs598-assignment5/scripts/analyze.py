"""
CS598-FDC

Simple analysis script:
- Read inspections CSV
- Filter to restaurants that failed
- Parse violation strings into (code, description, comment)
- Write top 10 violation codes to output/top-violations.csv
"""

import pandas as pd
import os

df = pd.read_csv("data/inspections.csv").convert_dtypes()

df = df[(df["Facility Type"] == "Restaurant") & (df["Results"] == "Fail")]

# Extract and normalize violation fields
pattern = r"^\s*(\d+)\.\s*(.*?)\s*(?:-\s*Comments?:\s*(.*))?$"
violations_df = (
    df["Violations"]
    .str.split("|")
    .explode()
    .str.extract(pattern)
    .set_axis(["Violation_Code", "Violation_Description", "Violation_Comment"], axis=1)
)

# Merge with the original dataframe
df = df.join(violations_df)


# Make output dir and write to disk
os.makedirs("output", exist_ok=True)
df["Violation_Code"].value_counts().head(10).to_csv("output/top-violations.csv")
