
from pathlib import Path
import pandas as pd

# Find the main project folder
PROJECT_FOLDER = Path(__file__).resolve().parents[1]

RAW_FOLDER = PROJECT_FOLDER / "data" / "raw"
PROCESSED_FOLDER = PROJECT_FOLDER / "data" / "processed"

PROCESSED_FOLDER.mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("OLIST DATA CLEANING")
print("=" * 60)

csv_files = sorted(RAW_FOLDER.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in data/raw.")

for file in csv_files:

    print(f"\nProcessing: {file.name}")

    df = pd.read_csv(file, low_memory=False)

    original_rows = len(df)

    # Remove only exact duplicate rows from geolocation
    if file.name == "olist_geolocation_dataset.csv":
        df = df.drop_duplicates()

    cleaned_rows = len(df)
    removed_rows = original_rows - cleaned_rows

    # Save cleaned copy
    output_file = PROCESSED_FOLDER / file.name

    df.to_csv(output_file, index=False)

    print(f"Original rows: {original_rows:,}")
    print(f"Processed rows: {cleaned_rows:,}")
    print(f"Rows removed: {removed_rows:,}")
    print(f"Saved to: {output_file}")

print("\n" + "=" * 60)
print("CLEANING COMPLETE")
print("=" * 60)

print("\nOriginal data remains unchanged in data/raw.")
print("Processed data is saved in data/processed.")
