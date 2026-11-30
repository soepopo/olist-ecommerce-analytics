# Brazilian E-Commerce Analytics: Funnel, Cohort Retention & Churn Analysis

## Project Overview
An end-to-end data analytics project using the Brazilian E-Commerce Public Dataset by Olist. The project explores e-commerce sales performance, delivery operations, customer purchasing behavior, retention, and churn risk.

## Business Objectives
- Analyze order and sales trends over time.
- Evaluate delivery performance and late deliveries.
- Identify customer purchasing patterns and repeat purchase behavior.
- Analyze customer retention using cohort analysis.
- Segment customers using RFM (Recency, Frequency, Monetary) analysis.
- Identify customers who have become inactive.

## Tools & Technologies
- **SQL:** PostgreSQL
- **Python:** Pandas, NumPy, Matplotlib, Seaborn, SQLAlchemy
- **Visualization:** Power BI
- **Development:** VS Code, Git, GitHub

## Dataset
Source: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains approximately 100,000 orders from Brazil, including customer, product, seller, payment, review, and delivery information.

Dataset license: CC BY-NC-SA 4.0. Please refer to the original dataset page for licensing and attribution requirements.

Raw data is not included in this repository. Download it from the original source.

## Key Findings

- Analyzed 99,441 orders and 112,650 order items.
- Identified 93,350 unique customers among delivered orders.
- Average delivery time was approximately 12.56 days.
- Approximately 68.68% of delivered orders arrived within 14 days.
- Repeat purchase rate was approximately 3.00%.
- Approximately 58.92% of customers had no subsequent delivered purchase within the 180-day inactivity window used in this analysis.

## Analysis Performed

### SQL
- Monthly order and sales trends
- Product category performance
- Payment method analysis
- Review score distribution
- Delivery performance by state
- Late delivery analysis

### Python
- Customer-level RFM analysis
- Customer segmentation
- Cohort retention analysis
- Repeat purchase analysis
- Customer inactivity analysis
- Data visualization

### Power BI
- Executive Overview dashboard
- Customer Insights dashboard
- Sales and order trends
- Delivery performance
- Customer segmentation and retention

## Project Structure

```text
Data_Analytics_Portfolio/
├── sql/
├── python/
├── notebooks/
├── dashboards/
├── reports/
│   └── charts/
├── data/
├── docs/
└── README.md
```

## Important Definitions & Limitations
- Repeat customers are identified using `customer_unique_id`.
- Retention analysis uses delivered purchases and purchase timestamps.
- Inactivity is defined operationally as 180 or more days without another delivered purchase; it does not establish permanent customer churn.
- Delivered sales represent item-price totals for delivered orders, not profit.
- The latest delivered purchase timestamp in the analysis is August 29, 2018. The dataset includes other order activity beyond that date.
- Findings are descriptive and do not establish causal relationships.

## Author
Data Analytics Portfolio Project
