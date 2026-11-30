
import pandas as pd
from pathlib import Path

DATA = Path("data/raw")

orders = pd.read_csv(DATA / "olist_orders_dataset.csv")

print("=" * 60)
print("ORDER DATE INVESTIGATION")
print("=" * 60)

print("\nDelivered orders:")
delivered = orders[orders["order_status"] == "delivered"]

print("Total delivered:", len(delivered))

print(
    "Delivered orders missing delivery date:",
    delivered["order_delivered_customer_date"].isna().sum()
)

print(
    "Delivered orders missing carrier date:",
    delivered["order_delivered_carrier_date"].isna().sum()
)

print(
    "Delivered orders missing approval date:",
    delivered["order_approved_at"].isna().sum()
)

print("\nMissing delivery dates by order status:")

print(
    orders.groupby("order_status")[
        "order_delivered_customer_date"
    ].apply(lambda x: x.isna().sum())
)

print("\nInvestigation complete.")
