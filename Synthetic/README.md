# FMCG Sales & Distribution BI

Navodaya Consumer Products is a fictional Indian food distributor. This synthetic case examines a practical question. Where did the business fall short of plan despite rising sales, and which dispatch operation merits attention first?

![Workbook render for 2025](03_Excel/Dashboard.png)

## Results

Sales grew 14.8% to ₹97.45 million in 2025, ending ₹3.36 million below plan. Andhra Pradesh recorded the largest annual gap. Over the full two years, 22.5% of Lucknow orders dispatched late compared with 13.5% nationally. See the [commercial review](08_Project_Insights/Findings.md) for the comparisons and suggested follow-up.

## Explore the case

1. Open the [Excel workbook](03_Excel/MIS_Workbook.xlsx). Select Dashboard, change the year and market, and review the monthly variance chart. Compare national results on Pivot.
2. Trace the [raw inputs](02_Datasets/Raw) through the [correction log](07_Documentation/Corrections.csv) to [accepted sales](02_Datasets/Cleaned/sales.csv). The 24 monthly exports cover 29,647 invoices, 80,000 unique lines, 24 products, 120 distributors and 1,500 outlets. Targets remain separate from lines.
3. From the project root run `python tools/test.py` for independent SQLite checks. Read the [operating guide](07_Documentation/Guide.md) for refresh instructions and test results.

| Folder | Contents |
|---|---|
| 01_Project_Requirements | Scope, architecture and metrics |
| 02_Datasets | Monthly extracts, masters, distributor plans and accepted data |
| 03_Excel | Workbook, dashboard render and optional Windows Excel extension |
| 04_Power_Query | Standalone folder import and cleaning query |
| 05_SQL | PostgreSQL schema, client imports, checks, analyses and view |
| 06_Power_BI | Star schema, DAX, five report pages and tooltip instructions |
| 07_Documentation | Data definitions, audit trail, test results and usage |
| 08_Project_Insights | Findings and proposed management actions |
| tools | Python generation, cleaning and validation |

## Test coverage

Python, independent SQLite totals, spreadsheet calculation checks and a LibreOffice round trip were completed. Excel Desktop controls and extension, Power Query refresh and Power BI remain unverified. The Power BI folder contains build instructions and measures. See PowerBI for the editable model. PostgreSQL 16.2 reproduced 80,000 lines, INR 182,315,676.80 net and INR 47,241,205.28 gross profit.
