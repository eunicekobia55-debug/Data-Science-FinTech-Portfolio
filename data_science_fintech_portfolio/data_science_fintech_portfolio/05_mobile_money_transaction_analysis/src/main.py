"""
Mobile Money Transaction Analysis

Starter script. Complete this file after selecting and documenting a dataset.
Current status: planned / not yet completed.
"""
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_DIR / "data" / "raw"


def main():
    csv_files = list(DATA_DIR.glob("*.csv"))
    if not csv_files:
        print("No CSV dataset found in data/raw/. Add a permitted dataset and document its source.")
        return

    data_path = csv_files[0]
    df = pd.read_csv(data_path)

    print(f"Loaded dataset: {data_path.name}")
    print("\nDataset shape:", df.shape)
    print("\nFirst rows:")
    print(df.head())
    print("\nMissing values:")
    print(df.isna().sum())
    print("\nNext step: implement the analysis described in this project's README.")


if __name__ == "__main__":
    main()
