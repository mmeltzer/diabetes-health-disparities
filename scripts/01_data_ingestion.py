import pandas as pd
from pathlib import Path

# Locate the project root based on this script's location
project_root = Path(__file__).resolve().parents[1]

# Define the raw data directory
input_dir = project_root / "data" / "raw"
output_dir = project_root / "data" / "processed" / "ingestion"

# Demographics, income, education, survey design, weights
demog = pd.read_sas(input_dir / "DEMO_L.XPT", format="xport")
# Diabetes questionnaire
diq = pd.read_sas(input_dir / "DIQ_L.XPT", format="xport")
# Glycohemoglobin (HbA1c)
ghb = pd.read_sas(input_dir / "GHB_L.XPT", format="xport")
# Body measurements
bmx = pd.read_sas(input_dir / "BMX_L.XPT", format="xport")
# Measured blood pressure
bpxo = pd.read_sas(input_dir / "BPXO_L.XPT", format="xport")
# Food security questionnaire
fsq = pd.read_sas(input_dir / "FSQ_L.XPT", format="xport")
# Blood pressure questionnaire
bpq = pd.read_sas(input_dir / "BPQ_L.XPT", format="xport")
# Physical activity questionnaire
paq = pd.read_sas(input_dir / "PAQ_L.XPT", format="xport")
# Smoking questionnaire
smq = pd.read_sas(input_dir / "SMQ_L.XPT", format="xport")

datasets = {
    "demog": demog,
    "diq": diq,
    "ghb": ghb,
    "bmx": bmx,
    "bpq": bpq,
    "bpxo": bpxo,
    "smq": smq,
    "paq": paq,
    "fsq": fsq
}

# Save each DataFrame to Parquet
for name, df in datasets.items():
    output_file = output_dir / f"{name}.parquet"
    df.to_parquet(output_file, index=False)
    print(f"Saved {name}: {df.shape} -> {output_file}")