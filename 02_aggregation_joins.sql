-- Overall <=10 and strict <10
SELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) AS compliance_le_10, ROUND(COUNT(*)*100.0/(SELECT COUNT(delivery_minutes) FROM orders),2) AS compliance_lt_10 FROM orders WHERE delivery_minutes < 10;
-- City
SELECT s.city,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o INNER JOIN dark_stores s ON o.store_id=s.store_id WHERE o.status='Delivered' GROUP BY s.city;
-- Cluster
SELECT s.cluster,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o INNER JOIN dark_stores s ON o.store_id=s.store_id WHERE o.status='Delivered' GROUP BY s.cluster;
-- Hour band
SELECT h.band,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text WHERE o.status='Delivered' GROUP BY h.band;
-- Category >1000 delivered
SELECT category,COUNT(*) delivered_orders,ROUND(SUM(within_sla)*100.0/COUNT(*),2) compliance_pct FROM orders WHERE status='Delivered' GROUP BY category HAVING COUNT(*)>1000;
-- Stores including zero-order stores
SELECT s.store_name,COUNT(o.order_id) orders_handled FROM dark_stores s LEFT JOIN orders o ON s.store_id=o.store_id GROUP BY s.store_id ORDER BY orders_handled ASC;
