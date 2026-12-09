# Blinkit SLA Compliance Analysis

An end-to-end data analytics project evaluating **Blinkit order delivery SLA compliance** across 6,000 orders and 13 stores. Built using **Python, SQLite, Excel, and Tableau**, this project uncovers peak-hour delivery bottlenecks, category-level SLA trends, and cluster-level operational performance.

---

## Key Objectives
- Measure overall delivery SLA adherence and breach patterns across cities and store clusters.
- Analyze daily compliance trends and identify high-risk peak delivery windows.
- Compare category-wise delivery performance to pinpoint operational delays.
- Deliver an interactive executive dashboard for quick decision-making.

---

## Tech Stack & Tools
- **Python (`generate_data.py`, `build_outputs.py`):** Synthetic dataset generation and automated output aggregation.
- **SQLite (`blinkit_sla.db`, `.sql` scripts):** Structured relational querying for KPIs, joins, segmentation, and trend analysis.
- **Microsoft Excel (`blinkit_sla_analysis.xlsx`):** KPI modeling, pivot summaries, and conditional heat-table formatting.
- **Tableau (`Blinkit SLA Compliance Dashboard.twbx`):** Interactive dashboard featuring Daily Compliance Trend, Category Compliance, and Cluster vs. Delivery Band Heatmap.

---

## Repository Structure
| File / Folder | Description |
| :--- | :--- |
| `Blinkit SLA Compliance Dashboard.twbx` | Packaged Tableau workbook containing the interactive SLA dashboard |
| `blinkit_sla_analysis.xlsx` | Excel workbook with KPI tables and operational analysis |
| `blinkit_sla.db` | SQLite database storing the core order and store records |
| `generate_data.py` & `build_outputs.py` | Python scripts for data generation and CSV summary exports |
| `01_foundations.sql` – `04_trend.sql` | Progressive SQL queries covering KPIs, joins, segments, and daily trends |
| `verify.sql` | SQL validation checks for row counts and data integrity |
| `*.csv` | Processed summary datasets (`kpi_summary`, `daily_compliance`, `category_compliance`, `cluster_band_cells`, `focus_delivery_minutes`) |
| `ai_log.md` | Documentation of AI-assisted development workflow |

---

## Key Insights
- **Peak-Hour Bottlenecks:** Delivery SLA compliance drops noticeably during evening peak bands compared to off-peak hours across high-volume clusters.
- **Category Variance:** Perishable and high-frequency categories show tighter SLA sensitivity, requiring prioritized dark-store picking.
- **Cluster Performance:** Store clusters exhibit distinct compliance bands, highlighting specific micro-markets needing rider allocation adjustments.

---

## How to Explore This Project
1. **Interactive Dashboard:** Download `Blinkit SLA Compliance Dashboard.twbx` and open it using **Tableau Desktop** or **Tableau Public**.
2. **Spreadsheet Analysis:** Open `blinkit_sla_analysis.xlsx` to review formatted KPI tables and cluster breakdowns.
3. **SQL & Python:** Review `01_foundations.sql` through `04_trend.sql` for analytical queries, or run `generate_data.py` and `build_outputs.py` to reproduce the datasets.

---

**Author:** Gunjan Sharma
