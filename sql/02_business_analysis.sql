-- 1. Delivery performance by customer state
SELECT
    c.customer_state,
    COUNT(*) AS total_delivered_orders,
    ROUND(
        AVG(
            EXTRACT(EPOCH FROM (
                v.order_delivered_customer_date - v.order_purchase_timestamp
            )) / 86400.0
        )::numeric, 2
    ) AS average_delivery_days,
    ROUND(
        PERCENTILE_CONT(0.5) WITHIN GROUP (
            ORDER BY EXTRACT(EPOCH FROM (
                v.order_delivered_customer_date - v.order_purchase_timestamp
            )) / 86400.0
        )::numeric, 2
    ) AS median_delivery_days
FROM vw_delivered_orders v
JOIN orders o ON v.order_id = o.order_id
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_state
HAVING COUNT(*) >= 100
ORDER BY average_delivery_days DESC;

-- 2. Monthly order trends
SELECT
    DATE_TRUNC('month', order_purchase_timestamp)::date AS purchase_month,
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE order_status = 'delivered') AS delivered_orders,
    COUNT(*) FILTER (WHERE order_status = 'canceled') AS canceled_orders
FROM orders
GROUP BY purchase_month
ORDER BY purchase_month;

-- 3. Monthly sales and freight revenue
SELECT
    DATE_TRUNC('month', v.order_purchase_timestamp)::date AS purchase_month,
    COUNT(DISTINCT v.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS product_sales,
    ROUND(SUM(oi.freight_value), 2) AS freight_revenue,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS total_item_value
FROM vw_delivered_orders v
JOIN order_items oi ON v.order_id = oi.order_id
GROUP BY purchase_month
ORDER BY purchase_month;

-- 4. Top 15 product categories by sales
SELECT
    COALESCE(
        NULLIF(BTRIM(ct.product_category_name_english), ''),
        NULLIF(BTRIM(p.product_category_name), ''),
        'Uncategorized'
    ) AS category_name,
    COUNT(*) AS total_items_sold,
    ROUND(SUM(oi.price), 2) AS product_sales,
    ROUND(AVG(oi.price), 2) AS average_item_price
FROM vw_delivered_orders v
JOIN order_items oi ON v.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN category_translation ct
    ON p.product_category_name = ct.product_category_name
GROUP BY category_name
ORDER BY product_sales DESC
LIMIT 15;

-- 5. Payment method analysis
SELECT
    payment_type,
    COUNT(*) AS payment_records,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(payment_value), 2) AS total_payment_value,
    ROUND(AVG(payment_value), 2) AS average_payment_value
FROM order_payments
GROUP BY payment_type
ORDER BY total_payment_value DESC;

-- 6. Customer review analysis
SELECT
    review_score,
    COUNT(*) AS review_count,
    ROUND(
        COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2
    ) AS percentage_of_reviews
FROM order_reviews
GROUP BY review_score
ORDER BY review_score;

-- 7. Late delivery performance
SELECT
    COUNT(*) AS total_delivered_orders,
    COUNT(*) FILTER (
        WHERE order_delivered_customer_date > order_estimated_delivery_date
    ) AS late_delivered_orders,
    ROUND(
        COUNT(*) FILTER (
            WHERE order_delivered_customer_date > order_estimated_delivery_date
        ) * 100.0 / COUNT(*),
        2
    ) AS late_delivery_percentage,
    ROUND(
        AVG(
            EXTRACT(EPOCH FROM (
                order_delivered_customer_date - order_estimated_delivery_date
            )) / 86400.0
        ) FILTER (
            WHERE order_delivered_customer_date > order_estimated_delivery_date
        )::numeric,
        2
    ) AS average_days_late
FROM vw_delivered_orders;