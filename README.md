# Brazilian E-Commerce Analytics
### Sales Performance · Delivery Operations · Customer Segmentation · Cohort Retention

An end-to-end analytics project using the **Brazilian E-Commerce Public Dataset by Olist**. The analysis combines PostgreSQL, Python, and Power BI to examine marketplace sales, fulfillment performance, customer purchasing behavior, retention, and inactivity.

[![SQL](https://img.shields.io/badge/SQL-PostgreSQL-336791?logo=postgresql&logoColor=white)](sql/02_business_analysis.sql)
[![Python](https://img.shields.io/badge/Python-Pandas%20%7C%20NumPy-3776AB?logo=python&logoColor=white)](python/customer_analysis.py)
[![Visualization](https://img.shields.io/badge/Visualization-Power%20BI-F2C811?logo=powerbi&logoColor=black)](#power-bi-report)
[![License](https://img.shields.io/badge/Dataset%20license-CC%20BY--NC--SA%204.0-lightgrey)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

---

## Project at a glance

| Area | What was analyzed |
|---|---|
| Commercial performance | Monthly orders, delivered item sales, product categories, payment methods |
| Fulfillment | Delivery duration, delivery performance by state, late deliveries |
| Customer behavior | One-time vs repeat purchases, purchase frequency |
| Customer value | RFM segmentation using recency, frequency, and monetary value |
| Retention | Monthly cohorts and subsequent delivered purchases |
| Inactivity | Customers with 180+ days since their last delivered purchase |

## Business questions

1. How do order volume and delivered item sales change over time?
2. Which product categories and payment methods are most prominent?
3. How long do customers wait for delivery, and how does performance vary by state?
4. How many customers make another delivered purchase?
5. How does customer retention change across acquisition cohorts?
6. Which customer groups may warrant differentiated retention efforts?

> **Scope note:** The dataset contains order and fulfillment records, not website sessions, product-page views, or cart events. This project analyzes order-status and purchase behavior; it does not calculate a website visit-to-purchase conversion funnel.

## Key findings

| Metric | Result |
|---|---:|
| Orders in source data | 99,441 |
| Order items | 112,650 |
| Delivered orders analyzed | 96,470 |
| Unique delivered customers | 93,350 |
| Delivered item sales | **R$13.22M** |
| Average delivered item revenue per order | **R$137.04** |
| Average purchase-to-delivery time | **12.56 days** |
| Delivered within 14 days | **68.68%** |
| Repeat purchase rate | **3.00%** |
| Customers inactive for 180+ days | **58.92%** |

*Metrics are based on the project's analysis outputs. Monetary values are Brazilian reais (BRL). Delivered item sales are the sum of item prices for delivered orders; they are not profit, margin, or necessarily total marketplace revenue. The repeat-purchase and inactivity rates use the delivered-customer analysis population.*

## Data and preparation

**Source:** [Brazilian E-Commerce Public Dataset by Olist (Kaggle)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The project uses nine related source tables: customers, orders, order items, order payments, order reviews, products, sellers, geolocation, and product category translation.

Preparation and quality checks included:
- Inspecting schemas, data types, missing values, and duplicate records.
- Removing exact duplicate geolocation rows in the processed analysis dataset.
- Loading source tables into PostgreSQL and validating row counts and table relationships.
- Using `customer_unique_id` as the customer identity for repeat-purchase and retention analysis. The order-level `customer_id` is not a stable cross-order customer identifier.
- Restricting completed-delivery metrics to delivered orders with a valid customer delivery timestamp.

Raw data is **not** included in this repository. Download it from the source and follow the dataset's license terms.

## Methodology

### 1. PostgreSQL / SQL
The SQL analysis in [`sql/02_business_analysis.sql`](sql/02_business_analysis.sql) covers:
- Monthly order trends.
- Delivered item sales and freight.
- Top product categories.
- Payment method distribution.
- Review score distribution.
- Delivery performance by customer state.
- Late-delivery performance.

### 2. Python
The Python workflow uses Pandas and NumPy for data preparation and customer analysis, with Matplotlib and Seaborn for charts.

Analyses include:
- Customer purchase frequency and repeat-purchase rate.
- RFM scoring and rule-based customer segments.
- Monthly active delivered customers.
- Cohort retention based on the month of first delivered purchase.
- 180-day customer inactivity summary.
- Reproducible chart exports in `reports/charts/`.

Main scripts:
- [Customer analysis](python/customer_analysis.py)
- [Chart generation](python/visualize_analysis.py)

### 3. Power BI
The local Power BI report contains two report pages:

**Executive Overview**
- Delivered sales, delivered orders, delivered customers, average order value, and average delivery days.
- Monthly delivered sales and order trends.
- Order-status distribution.
- Average delivery time by customer state.

**Customer Insights**
- RFM customer segments.
- Monthly cohort retention matrix.
- Repeat versus one-time customers.
- Monthly active customers.

The `.pbix` file is intentionally excluded from this public repository because it contains imported data at customer/order level. The screenshots of report pages should contain aggregate visuals only.

## Visual analysis

### Cohort retention
![Cohort retention heatmap](reports/charts/cohort_retention_heatmap.png)

### RFM customer segments
![RFM customer segments](reports/charts/customer_segments.png)

### Monthly active customers
![Monthly active customers](reports/charts/monthly_active_customers.png)

### Repeat versus one-time customers
![Repeat versus one-time customers](reports/charts/repeat_vs_one_time_customers.png)

### Power BI report previews

The Power BI report is built locally in Power BI Desktop. Actual screenshots of the **Executive Overview** and **Customer Insights** report pages will be added here after exporting/capturing the aggregate-only report canvas. The four analytical charts above are generated from the Python analysis and are already available in this repository.

## Business recommendations

These are evidence-informed opportunities to investigate; they are not claims that a particular intervention will necessarily improve outcomes.

1. **Investigate delivery bottlenecks.** Since 31.32% of delivered orders took more than 14 days, compare states, sellers, and delivery routes to identify where operational review may have the greatest value.
2. **Test repeat-purchase initiatives.** The observed repeat-purchase rate is 3.00%. Consider post-delivery engagement, relevant product recommendations, or carefully designed reactivation campaigns, then measure incremental repeat purchases against a suitable comparison group.
3. **Use RFM segments to tailor engagement.** Prioritize retention experiments for high-value and loyal groups, while testing lower-cost re-engagement for at-risk or inactive groups.
4. **Monitor inactivity as a signal, not a verdict.** Use the 180-day threshold to create a monitoring cohort, but validate whether reactivation is commercially worthwhile before treating these customers as permanently churned.
5. **Review delivery experience alongside feedback.** Compare late-delivery patterns with review scores to identify areas for investigation. This descriptive analysis does not prove that delays cause lower ratings.

## Definitions and limitations

- **Delivered order:** `order_status = 'delivered'` with a non-null customer delivery timestamp for delivery-duration analysis.
- **Delivery duration:** elapsed time between purchase timestamp and customer delivery timestamp, calculated at order level.
- **Delivered item sales:** sum of `order_items.price` for delivered orders. This excludes profit, cost, and other financial adjustments.
- **Average order value:** delivered item sales divided by distinct delivered orders; it is an item-price-based average, not a full accounting revenue measure.
- **Repeat customer:** a `customer_unique_id` with more than one delivered purchase.
- **Cohort:** month of the customer's first delivered purchase; retention is based on subsequent delivered purchases.
- **Inactivity:** 180 or more days since the customer's last delivered purchase relative to the analysis reference date. It is an operational definition, not proof of permanent churn.
- The latest delivered-order purchase timestamp used in the customer analysis is **29 August 2018**. The source dataset contains other order activity beyond that date.
- Findings are historical and descriptive; they do not establish causal relationships or represent current marketplace performance.

## Repository structure

```text
olist-ecommerce-analytics/
├── .gitignore
├── README.md
├── sql/
│   └── 02_business_analysis.sql
├── python/
│   ├── customer_analysis.py
│   ├── visualize_analysis.py
│   └── ... (supporting analysis and data-quality scripts)
├── reports/
│   └── charts/
│       ├── cohort_retention_heatmap.png
│       ├── customer_segments.png
│       ├── monthly_active_customers.png
│       └── repeat_vs_one_time_customers.png
└── docs/
    └── images/  (aggregate-only Power BI screenshots; to be added)
```

## Reproducing the analysis

1. Download the source CSV files from the [Olist Kaggle dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).
2. Place them in your local `data/raw/` folder (not committed to Git).
3. Create the PostgreSQL database and import the nine source tables.
4. Run the SQL analysis script in `sql/`.
5. Set up the Python environment and configure your local database connection without committing credentials.
6. Run the Python analysis and chart-generation scripts in `python/`.
7. Open the local Power BI report in Power BI Desktop to explore the dashboards.

## Tools demonstrated

**PostgreSQL · SQL · Python · Pandas · NumPy · Matplotlib · Seaborn · Power BI · DAX · Data Modeling · RFM Analysis · Cohort Retention · Git · GitHub**

## Dataset attribution and license

Brazilian E-Commerce Public Dataset by Olist, distributed via Kaggle. The dataset is licensed under **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. Review the [original dataset page](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and its license before redistributing data or derivatives.

---

**Portfolio project:** Data Analytics  
**Repository:** [soepopo/olist-ecommerce-analytics](https://github.com/soepopo/olist-ecommerce-analytics)
