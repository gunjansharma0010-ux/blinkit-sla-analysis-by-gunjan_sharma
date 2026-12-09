-- a) Mumbai stores
SELECT * FROM dark_stores WHERE city='Mumbai';
-- b) distinct clusters
SELECT DISTINCT cluster FROM dark_stores;
-- c) store names starting Powai
SELECT * FROM dark_stores WHERE store_name LIKE 'Powai%';
-- d) five slowest orders
SELECT order_id,delivery_minutes FROM orders WHERE delivery_minutes IS NOT NULL ORDER BY delivery_minutes DESC,order_id ASC LIMIT 5;
-- e) 11 to 15 minutes
SELECT * FROM orders WHERE delivery_minutes BETWEEN 11 AND 15;
-- f) missing delivery time
SELECT * FROM orders WHERE delivery_minutes IS NULL;
-- g) minutes over SLA
SELECT order_id,delivery_minutes-10 AS minutes_over_sla FROM orders WHERE status='Delivered';
