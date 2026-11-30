
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR = PROJECT_ROOT / "reports" / "charts"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", palette="deep")


# --------------------------------------------------
# 2. LOAD ANALYSIS FILES
# --------------------------------------------------

cohort = pd.read_csv(
    DATA_DIR / "cohort_retention.csv",
    index_col=0,
)

monthly = pd.read_csv(
    DATA_DIR / "monthly_customer_metrics.csv",
)

segments = pd.read_csv(
    DATA_DIR / "rfm_segment_summary.csv",
)

customers = pd.read_csv(
    DATA_DIR / "customer_rfm.csv",
)


# --------------------------------------------------
# 3. COHORT RETENTION HEATMAP
# --------------------------------------------------

plt.figure(figsize=(16, 9))

sns.heatmap(
    cohort,
    annot=True,
    fmt=".1f",
    cmap="Blues",
    vmin=0,
    vmax=100,
)

plt.title("Monthly Customer Cohort Retention (%)")
plt.xlabel("Months Since First Purchase")
plt.ylabel("Customer Acquisition Cohort")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "cohort_retention_heatmap.png",
    dpi=300,
)

plt.close()


# --------------------------------------------------
# 4. MONTHLY ACTIVE CUSTOMERS
# --------------------------------------------------

monthly["purchase_month"] = monthly["purchase_month"].astype(str)

plt.figure(figsize=(14, 6))

sns.lineplot(
    data=monthly,
    x="purchase_month",
    y="active_customers",
    marker="o",
)

plt.title("Monthly Active Customers")
plt.xlabel("Purchase Month")
plt.ylabel("Unique Active Customers")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "monthly_active_customers.png",
    dpi=300,
)

plt.close()


# --------------------------------------------------
# 5. CUSTOMER SEGMENT DISTRIBUTION
# --------------------------------------------------

segments = segments.sort_values(
    "customer_count",
    ascending=False,
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=segments,
    x="customer_segment",
    y="customer_count",
)

plt.title("Customer Distribution by Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(rotation=25, ha="right")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "customer_segments.png",
    dpi=300,
)

plt.close()


# --------------------------------------------------
# 6. REPEAT VS ONE-TIME CUSTOMERS
# --------------------------------------------------

customers["purchase_type"] = customers["frequency"].apply(
    lambda x: "Repeat Customer" if x >= 2 else "One-Time Customer"
)

purchase_counts = (
    customers["purchase_type"]
    .value_counts()
    .rename_axis("purchase_type")
    .reset_index(name="customer_count")
)

plt.figure(figsize=(8, 6))

sns.barplot(
    data=purchase_counts,
    x="purchase_type",
    y="customer_count",
)

plt.title("Repeat vs One-Time Customers")
plt.xlabel("Purchase Type")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "repeat_vs_one_time_customers.png",
    dpi=300,
)

plt.close()


# --------------------------------------------------
# 7. FINISH
# --------------------------------------------------

print("All visualizations created successfully.")
print("Chart folder:", OUTPUT_DIR)
