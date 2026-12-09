import sqlite3, pandas as pd
c=sqlite3.connect('blinkit_sla.db')
queries={
'cluster_band_cells.csv':'''WITH cells AS (SELECT s.city,s.cluster,h.band,s.cluster || ' - ' || h.band AS cell_label,COUNT(*) delivered_orders,SUM(o.within_sla) within_sla_orders,ROUND(SUM(o.within_sla)*100.0/COUNT(*),2) compliance_pct,ROUND(AVG(o.delivery_minutes),2) avg_minutes FROM orders o JOIN dark_stores s ON o.store_id=s.store_id JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text WHERE o.status='Delivered' GROUP BY s.city,s.cluster,h.band HAVING COUNT(*)>=150) SELECT *,RANK() OVER(ORDER BY compliance_pct ASC) rank_overall FROM cells ORDER BY rank_overall''',
'daily_compliance.csv':'''SELECT order_date,COUNT(delivery_minutes) delivered_orders,ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) compliance_pct FROM orders GROUP BY order_date ORDER BY order_date''',
'category_compliance.csv':'''SELECT category,COUNT(*) delivered_orders,ROUND(SUM(within_sla)*100.0/COUNT(*),2) compliance_pct FROM orders WHERE status='Delivered' GROUP BY category ORDER BY compliance_pct ASC''',
'kpi_summary.csv':'''SELECT ROUND((SELECT SUM(within_sla)*100.0/COUNT(delivery_minutes) FROM orders),2) overall_compliance_pct,ROUND((SELECT SUM(within_sla)*100.0/COUNT(delivery_minutes) FROM orders WHERE order_date BETWEEN '2026-10-05' AND '2026-10-11'),2) first_7_days_pct,ROUND((SELECT SUM(within_sla)*100.0/COUNT(delivery_minutes) FROM orders WHERE order_date BETWEEN '2026-10-26' AND '2026-11-01'),2) last_7_days_pct'''
}
for f,q in queries.items(): pd.read_sql_query(q,c).to_csv(f,index=False)
# focus rows: worst in each city + best overall
cells=pd.read_sql_query(queries['cluster_band_cells.csv'],c)
# determine rank within city, lowest compliance cell each city
focus=cells.sort_values('compliance_pct').groupby('city').head(1)
best=cells.sort_values('compliance_pct',ascending=False).head(1)
selected=pd.concat([focus,best]).drop_duplicates(subset=['cell_label'])
conds=[]
for _,r in selected.iterrows(): conds.append(f"(s.cluster={r.cluster!r} AND h.band={r.band!r})")
where=' OR '.join(conds)
q=f'''SELECT o.order_id,s.city,s.cluster,h.band,o.delivery_minutes FROM orders o JOIN dark_stores s ON o.store_id=s.store_id JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text WHERE o.status='Delivered' AND ({where}) ORDER BY s.cluster,h.band,o.order_id'''
pd.read_sql_query(q,c).to_csv('focus_delivery_minutes.csv',index=False)
# SQL scripts
open('verify.sql','w').write("SELECT COUNT(*) FROM dark_stores; -- 13\nSELECT COUNT(*) FROM hour_bands; -- 17\nSELECT COUNT(*) FROM orders; -- 6000\nSELECT status, COUNT(*) FROM orders GROUP BY status;\n")
open('01_foundations.sql','w').write("-- a) Mumbai stores\nSELECT * FROM dark_stores WHERE city='Mumbai';\n-- b) distinct clusters\nSELECT DISTINCT cluster FROM dark_stores;\n-- c) store names starting Powai\nSELECT * FROM dark_stores WHERE store_name LIKE 'Powai%';\n-- d) five slowest orders\nSELECT order_id,delivery_minutes FROM orders WHERE delivery_minutes IS NOT NULL ORDER BY delivery_minutes DESC,order_id ASC LIMIT 5;\n-- e) 11 to 15 minutes\nSELECT * FROM orders WHERE delivery_minutes BETWEEN 11 AND 15;\n-- f) missing delivery time\nSELECT * FROM orders WHERE delivery_minutes IS NULL;\n-- g) minutes over SLA\nSELECT order_id,delivery_minutes-10 AS minutes_over_sla FROM orders WHERE status='Delivered';\n")
open('02_aggregation_joins.sql','w').write("-- Overall <=10 and strict <10\nSELECT ROUND(SUM(within_sla)*100.0/COUNT(delivery_minutes),2) AS compliance_le_10, ROUND(COUNT(*)*100.0/(SELECT COUNT(delivery_minutes) FROM orders),2) AS compliance_lt_10 FROM orders WHERE delivery_minutes < 10;\n-- City\nSELECT s.city,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o INNER JOIN dark_stores s ON o.store_id=s.store_id WHERE o.status='Delivered' GROUP BY s.city;\n-- Cluster\nSELECT s.cluster,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o INNER JOIN dark_stores s ON o.store_id=s.store_id WHERE o.status='Delivered' GROUP BY s.cluster;\n-- Hour band\nSELECT h.band,ROUND(SUM(o.within_sla)*100.0/COUNT(o.delivery_minutes),2) compliance_pct FROM orders o JOIN hour_bands h ON STRFTIME('%H',o.order_ts)=h.hour_text WHERE o.status='Delivered' GROUP BY h.band;\n-- Category >1000 delivered\nSELECT category,COUNT(*) delivered_orders,ROUND(SUM(within_sla)*100.0/COUNT(*),2) compliance_pct FROM orders WHERE status='Delivered' GROUP BY category HAVING COUNT(*)>1000;\n-- Stores including zero-order stores\nSELECT s.store_name,COUNT(o.order_id) orders_handled FROM dark_stores s LEFT JOIN orders o ON s.store_id=o.store_id GROUP BY s.store_id ORDER BY orders_handled ASC;\n")
open('03_segments.sql','w').write(queries['cluster_band_cells.csv']+';\n')
open('04_trend.sql','w').write(queries['daily_compliance.csv']+';\n'+queries['kpi_summary.csv']+';\n')
c.close()
