
from pathlib import Path
import pandas as pd

# Location of the raw CSV files
DATA_FOLDER = Path("data/raw")

print("=" * 60)
print("OLIST DATASET INSPECTION")
print("=" * 60)

csv_files = sorted(DATA_FOLDER.glob("*.csv"))

if not csv_files:
    print("No CSV files found. Check the data/raw folder.")
else:
    for file in csv_files:
        print(f"\nFILE: {file.name}")
        print("-" * 60)

        try:
            df = pd.read_csv(file, low_memory=False)

            print(f"Rows: {df.shape[0]:,}")
            print(f"Columns: {df.shape[1]}")

            print("\nColumn names:")
            print(list(df.columns))

            print("\nMissing values:")
            missing = df.isnull().sum()
            missing = missing[missing > 0]

            if missing.empty:
                print("No missing values found.")
            else:
                print(missing.sort_values(ascending=False).head(10))

            print(f"\nDuplicate rows: {df.duplicated().sum():,}")

        except Exception as error:
            print(f"Error reading file: {error}")

print("\n" + "=" * 60)
print("DATASET INSPECTION COMPLETE")
print("=" * 60)
