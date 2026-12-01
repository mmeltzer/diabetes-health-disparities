from pathlib import Path
import pandas as pd

# Project paths
project_root = Path(__file__).resolve().parents[1]

input_dir = project_root / "data" / "processed" / "ingestion"

# Load all ingested datasets
datasets = {
    file.stem: pd.read_parquet(file)
    for file in input_dir.glob("*.parquet")
}

# Check which datasets were loaded
print("Datasets loaded:")
for name, df in datasets.items():
    print(f"{name}: {df.shape}")

for name, df in datasets.items():

    print(f"\n--- {name.upper()} ---")

    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Duplicate rows:", df.duplicated().sum())
    print("Missing values:", df.isnull().sum())

    if "SEQN" in df.columns:
        print("Duplicate participant IDs:", df["SEQN"].duplicated().sum())
