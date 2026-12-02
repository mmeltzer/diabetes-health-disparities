from pathlib import Path
import pandas as pd

# Define project directories
project_root = Path(__file__).resolve().parents[1]

input_dir = project_root / "data" / "processed" / "ingestion"
output_dir = project_root / "data" / "processed" / "preprocessing"

output_dir.mkdir(parents=True, exist_ok=True)

# Load imported datasets
datasets = {
    file.stem: pd.read_parquet(file)
    for file in input_dir.glob("*.parquet")
}

# Start with demographics
analysis_df = datasets["demog"].copy()

# Datasets to merge
merge_order = [
    "diq", "ghb", "bmx", "bpq",
    "bpxo", "smq", "paq", "fsq"
]

# Merge datasets
for name in merge_order:
    if name in datasets:
        df = datasets[name]

        # Check for duplicate participant IDs
        if df["SEQN"].duplicated().any():
            raise ValueError(
                f"Duplicate SEQN values found in {name}"
            )

        analysis_df = analysis_df.merge(
            df,
            on="SEQN",
            how="left",
            validate="one_to_one"
        )

        print(f"Merged {name}: {analysis_df.shape}")

# Save merged dataset
analysis_df.to_parquet(
    output_dir / "analysis_df.parquet",
    index=False
)

print("Final dataset shape:", analysis_df.shape)