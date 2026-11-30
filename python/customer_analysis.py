
import getpass
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. DATABASE CONNECTION
# --------------------------------------------------

password = getpass.getpass("Enter PostgreSQL password: ")

connection_url = URL.create(
    drivername="postgresql+psycopg",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="olist_ecommerce",
)

engine = create_engine(connection_url)


# --------------------------------------------------
# 3. RETRIEVE CUSTOMER ORDER DATA
# --------------------------------------------------

query = """
WITH order_values AS (
    SELECT
        order_id,
        SUM(price) AS order_value
    FROM order_items
    GROUP BY order_id
)

SELECT
    c.customer_unique_id,
    o.order_id,
    v.order_purchase_timestamp AS purchase_timestamp,
    COALESCE(ov.order_value, 0) AS order_value

FROM vw_delivered_orders v

JOIN orders o
    ON v.order_id = o.order_id

JOIN customers c
    ON o.customer_id = c.customer_id

LEFT JOIN order_values ov
    ON o.order_id = ov.order_id;
"""

with engine.connect() as connection:
    orders = pd.read_sql_query(
        text(query),
        connection,
        parse_dates=["purchase_timestamp"],
    )

print("\nDatabase connection successful.")
print("Delivered order records:", len(orders))
print("Unique customers:", orders["customer_unique_id"].nunique())


# --------------------------------------------------
# 4. PREPARE CUSTOMER DATA
# --------------------------------------------------

orders["purchase_month"] = (
    orders["purchase_timestamp"].dt.to_period("M")
)

snapshot_date = orders["purchase_timestamp"].max()

print("\nData observation date:", snapshot_date)


# --------------------------------------------------
# 5. CUSTOMER PURCHASE FREQUENCY
# --------------------------------------------------

customer_summary = (
    orders.groupby("customer_unique_id")
    .agg(
        first_purchase=("purchase_timestamp", "min"),
        last_purchase=("purchase_timestamp", "max"),
        frequency=("order_id", "nunique"),
        monetary=("order_value", "sum"),
    )
    .reset_index()
)

customer_summary["recency_days"] = (
    snapshot_date - customer_summary["last_purchase"]
).dt.days

customer_summary["churn_status"] = (
    customer_summary["recency_days"]
    .apply(
        lambda days:
        "Churned (180+ days)"
        if days > 180
        else "Purchased within 180 days"
    )
)

customer_summary.to_csv(
    OUTPUT_DIR / "customer_rfm.csv",
    index=False,
)

total_customers = len(customer_summary)

repeat_customers = (
    customer_summary["frequency"] >= 2
).sum()

repeat_purchase_rate = (
    repeat_customers / total_customers * 100
)

print("\nCUSTOMER PURCHASE SUMMARY")
print("-------------------------")
print("Total customers:", total_customers)
print("Repeat customers:", repeat_customers)
print("Repeat purchase rate:", round(repeat_purchase_rate, 2), "%")


# --------------------------------------------------
# 6. MONTHLY COHORT RETENTION
# --------------------------------------------------

orders["cohort_month"] = (
    orders.groupby("customer_unique_id")["purchase_month"]
    .transform("min")
)

orders["cohort_index"] = (
    (orders["purchase_month"].dt.year - orders["cohort_month"].dt.year) * 12
    + (orders["purchase_month"].dt.month - orders["cohort_month"].dt.month)
)

cohort_data = (
    orders.groupby(
        ["cohort_month", "cohort_index"]
    )["customer_unique_id"]
    .nunique()
    .reset_index(name="customer_count")
)

cohort_pivot = cohort_data.pivot(
    index="cohort_month",
    columns="cohort_index",
    values="customer_count",
)

cohort_sizes = cohort_pivot[0]

retention = cohort_pivot.divide(
    cohort_sizes,
    axis=0,
) * 100

retention = retention.round(2)

retention.to_csv(
    OUTPUT_DIR / "cohort_retention.csv"
)

print("\nCOHORT RETENTION")
print("----------------")
print(retention)


# --------------------------------------------------
# 7. MONTHLY CUSTOMER METRICS
# --------------------------------------------------

monthly_customers = (
    orders.groupby("purchase_month")
    .agg(
        total_orders=("order_id", "nunique"),
        active_customers=("customer_unique_id", "nunique"),
    )
    .reset_index()
)

monthly_customers.to_csv(
    OUTPUT_DIR / "monthly_customer_metrics.csv",
    index=False,
)


# --------------------------------------------------
# 8. CHURN SUMMARY
# --------------------------------------------------

churn_summary = (
    customer_summary.groupby("churn_status")
    .agg(
        customer_count=("customer_unique_id", "count")
    )
    .reset_index()
)

churn_summary["percentage"] = (
    churn_summary["customer_count"]
    / total_customers * 100
).round(2)

churn_summary.to_csv(
    OUTPUT_DIR / "churn_summary.csv",
    index=False,
)

print("\nCHURN SUMMARY")
print("-------------")
print(churn_summary)



# --------------------------------------------------
# 9. RFM CUSTOMER SEGMENTATION
# --------------------------------------------------

# Recency score: more recent customers get higher scores.
customer_summary["R_score"] = pd.qcut(
    customer_summary["recency_days"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1],
).astype(int)

# Frequency score.
customer_summary["F_score"] = customer_summary["frequency"].apply(
    lambda x: 5 if x >= 5 else
    4 if x == 4 else
    3 if x == 3 else
    2 if x == 2 else 1
)

# Monetary score: higher spending gets a higher score.
customer_summary["M_score"] = pd.qcut(
    customer_summary["monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5],
).astype(int)

customer_summary["RFM_score"] = (
    customer_summary["R_score"].astype(str)
    + customer_summary["F_score"].astype(str)
    + customer_summary["M_score"].astype(str)
)

# Assign customer segments using recency and frequency.
def assign_segment(row):
    if row["frequency"] >= 4 and row["recency_days"] <= 180:
        return "Champions"
    elif row["frequency"] >= 2 and row["recency_days"] <= 180:
        return "Loyal Customers"
    elif row["frequency"] == 1 and row["recency_days"] <= 90:
        return "Recent One-Time"
    elif row["frequency"] >= 2:
        return "At Risk"
    else:
        return "Inactive One-Time"

customer_summary["customer_segment"] = customer_summary.apply(
    assign_segment,
    axis=1,
)

# Update customer-level CSV with RFM scores and segments.
customer_summary.to_csv(
    OUTPUT_DIR / "customer_rfm.csv",
    index=False,
)

# Create segment summary.
segment_summary = (
    customer_summary.groupby("customer_segment")
    .agg(
        customer_count=("customer_unique_id", "count"),
        average_recency_days=("recency_days", "mean"),
        average_frequency=("frequency", "mean"),
        average_monetary=("monetary", "mean"),
    )
    .reset_index()
)

segment_summary["customer_percentage"] = (
    segment_summary["customer_count"]
    / len(customer_summary) * 100
).round(2)

segment_summary.to_csv(
    OUTPUT_DIR / "rfm_segment_summary.csv",
    index=False,
)

print("\nRFM CUSTOMER SEGMENTS")
print("---------------------")
print(segment_summary)
