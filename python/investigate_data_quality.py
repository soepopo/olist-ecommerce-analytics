
from pathlib import Path
import pandas as pd

DATA = Path("data/raw")

# Load the files we want to investigate
geo = pd.read_csv(DATA / "olist_geolocation_dataset.csv")
orders = pd.read_csv(DATA / "olist_orders_dataset.csv")
customers = pd.read_csv(DATA / "olist_customers_dataset.csv")
items = pd.read_csv(DATA / "olist_order_items_dataset.csv")
payments = pd.read_csv(DATA / "olist_order_payments_dataset.csv")
reviews = pd.read_csv(DATA / "olist_order_reviews_dataset.csv")

print("\n========== GEOLOCATION ==========")

print("Exact duplicate rows:", geo.duplicated().sum())
print("Unique ZIP prefixes:", geo["geolocation_zip_code_prefix"].nunique())
print("Total ZIP prefix records:", len(geo))

print("\nRows per ZIP prefix (top 10):")
print(
    geo.groupby("geolocation_zip_code_prefix")
       .size()
       .sort_values(ascending=False)
       .head(10)
)

print("\n========== ORDER STATUS ==========")

print(orders["order_status"].value_counts(dropna=False))

print("\n========== ORDER DATES ==========")

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(orders[column], errors="coerce")
    print(
        column,
        "| Missing:", orders[column].isna().sum(),
        "| Earliest:", orders[column].min(),
        "| Latest:", orders[column].max()
    )

print("\n========== IDENTIFIER CHECKS ==========")

print("Customer IDs duplicated:", customers["customer_id"].duplicated().sum())
print("Unique customer identities:", customers["customer_unique_id"].nunique())

print("Order IDs duplicated:", orders["order_id"].duplicated().sum())
print("Product IDs in order items:", items["product_id"].nunique())
print("Seller IDs in order items:", items["seller_id"].nunique())

print(
    "Duplicate order-item combinations:",
    items.duplicated(subset=["order_id", "order_item_id"]).sum()
)

print(
    "Duplicate payment combinations:",
    payments.duplicated(subset=["order_id", "payment_sequential"]).sum()
)

print("Review IDs duplicated:", reviews["review_id"].duplicated().sum())

print("\n========== INVESTIGATION COMPLETE ==========")
