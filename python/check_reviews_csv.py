
import csv
from pathlib import Path

project_folder = Path(__file__).resolve().parents[1]
csv_file = project_folder / "data" / "processed" / "olist_order_reviews_dataset.csv"

column_names = [
    "review_id",
    "order_id",
    "review_score",
    "review_comment_title",
    "review_comment_message",
    "review_creation_date",
    "review_answer_timestamp",
]

max_lengths = [0] * 7
long_ids = []
empty_ids = 0

with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)

    for row_number, row in enumerate(reader, start=2):
        for i, value in enumerate(row):
            max_lengths[i] = max(max_lengths[i], len(value))

        if not row[0]:
            empty_ids += 1

        if len(row[0]) > 32:
            long_ids.append((row_number, row[0], row))

print("Maximum value lengths:")
for name, length in zip(column_names, max_lengths):
    print(f"{name}: {length}")

print("\nEmpty review IDs:", empty_ids)
print("Review IDs longer than 32 characters:", len(long_ids))

if long_ids:
    print("\nFirst 5 problematic records:")
    for line_number, review_id, row in long_ids[:5]:
        print("CSV line:", line_number)
        print("Review ID value:", repr(review_id))
        print("Full record:", row)
