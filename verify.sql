SELECT COUNT(*) FROM dark_stores; -- 13
SELECT COUNT(*) FROM hour_bands; -- 17
SELECT COUNT(*) FROM orders; -- 6000
SELECT status, COUNT(*) FROM orders GROUP BY status;
