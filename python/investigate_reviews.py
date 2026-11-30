
import pandas as pd
from pathlib import Path

DATA = Path("data/raw")

reviews = pd.read_csv(DATA / "olist_order_reviews_dataset.csv")

print("=" * 60)
print("REVIEW ID INVESTIGATION")
print("=" * 60)

# Count how many times each review ID appears
review_counts = reviews["review_id"].value_counts()

repeated_ids = review_counts[review_counts > 1]

print("\nTotal review records:", len(reviews))
print("Unique review IDs:", reviews["review_id"].nunique())
print("Review IDs appearing more than once:", len(repeated_ids))
print("Rows belonging to repeated IDs:", repeated_ids.sum())
print("Extra rows beyond one per ID:", repeated_ids.sum() - len(repeated_ids))

# Display the most frequently repeated IDs
print("\nMost frequently repeated review IDs:")
print(repeated_ids.head(10))

# Show all records for the first repeated review ID
if not repeated_ids.empty:
    example_id = repeated_ids.index[0]

    print("\nExample repeated review ID:", example_id)

    print(
        reviews[reviews["review_id"] == example_id]
        .to_string(index=False)
    )

# Check whether repeated IDs have different order IDs
repeated_reviews = reviews[
    reviews["review_id"].isin(repeated_ids.index)
]

orders_per_review = (
    repeated_reviews.groupby("review_id")["order_id"].nunique()
)

print("\nRepeated review IDs linked to multiple orders:")
print((orders_per_review > 1).sum())

print("\nInvestigation complete.")
