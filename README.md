# FMCG sales and distribution

## 2025 operating review

[Interactive Excel dashboard](Executive.xlsx) · [Power BI source and DAX tests](Management_PBIP.zip) · [Validation](Dashboard_QA.md) · [Results](Reconciled.csv) · [Defect register](Dashboard_Defects.csv)

Choose a scope in B2 to compare 2025 with 2024. Breakdown compares all groups. The operating data are synthetic. External US benchmarks appear separately in Review.xlsx and on the benchmark report page.

![Executive workbook rendered with LibreOffice](Executive.png)

The revised Power BI source compares Net INR vs Plan INR by month and shows Profit INR by distributor. Extract the full archive and open Management/Sales.pbip. The existing PowerBI folder preserves the earlier version. Native desktop testing and PBIX export are pending.


**The simulated distributor sold ₹97.45 million in 2025, ₹3.36 million below plan.** Sales rose 14.8% against 2024. Andhra Pradesh had the largest annual gap. Start with the territory breakdown, then check whether weak product margins or dispatch delays warrant investigation. The figures describe a fictional distributor.

[Operations workbook](Operations.xlsx) · [Management PDF](Management.pdf) · [Commercial analysis](Synthetic/08_Project_Insights/Findings.md) · [Reconciliation](Verification/Reconciliation.csv)

![Excel sales and distribution dashboard for 2025](Operations.png)

[Data flow and definitions](01_Project_Requirements/Portfolio_Architecture.md) · [Current file checksums](Current_SHA256.txt)

## Sales review

Select the year in C5 and the market in F5 on Dashboard. Monthly shows the calculations and Pivot compares states. Product review ranks 24 products within category across both years. Its filters work independently of Dashboard.

| Task | Files |
|---|---|
| Trace invoice lines | [24 monthly exports](Synthetic/02_Datasets/Raw) · [Master tables](Synthetic/02_Datasets/Master_Data) · [Accepted sales](Synthetic/02_Datasets/Cleaned) |
| Reproduce cleaning | [Cleaning script](Synthetic/tools/clean.py) · [Power Query](Synthetic/04_Power_Query) · [Correction log](Synthetic/07_Documentation/Corrections.csv) |
| Check definitions | [Data dictionary](Synthetic/07_Documentation/Data_Dictionary.md) · [KPIs](Synthetic/01_Project_Requirements/KPIs.md) · [Guide](Synthetic/07_Documentation/Guide.md) |
| Run PostgreSQL | [Schema and queries](Synthetic/05_SQL) · [Instructions](Synthetic/05_SQL/Run.md) · [Results](Synthetic/Query_Results) · [Additional scorecard query](Verification/06_Scorecard.sql) |
| Inspect the sales model | [Power BI project](Synthetic/PowerBI) · [DAX](Synthetic/PowerBI/Measures.md) · [Expected controls](Synthetic/PowerBI/START_HERE.md) |

Run the operating scripts from Synthetic. The sales model has a separate plan table to avoid multiplying targets by the number of invoices.

## US benchmark

[Review workbook](Review.xlsx) · [Original series](Raw_Data) · [Cleaned series](Cleaned_Data) · [Sources and units](Documentation/Sources.md) · [Quality report](Data_Quality_Report/Checks.md)

US Census Bureau monthly figures from FRED cover grocery, beverage and health or personal care stores. The unadjusted combined value was **USD 126,490 million in October 2026** against USD 125,042 million one year earlier. The totals cover selected store groups only. They have no financial relationship to the INR simulation.

![US channels Excel dashboard](Excel.png)

Choose 6 or 12 periods in H5. Pivot reports monthly averages within each year. Run the [public database scripts](Database) from the repository root, then inspect [analysis SQL](SQL_Queries) and [results](Query_Results).

## Power BI and test coverage

The [three-page project](PowerBI) keeps public and simulated tables independent. The [five-page sales project](Synthetic/PowerBI) uses detailed invoice lines. Download the repository via Code → Download ZIP to keep each Sales.pbip beside its report and model directories.

[Verification report](Verification/Checks.md) · [Page inventory](Verification/PowerBI_Pages.csv) · [Original archive audit](Verification/Archive_Audit.csv)

Power BI Desktop was unavailable. PBIX export, visual interactions, DAX execution and refresh remain outstanding. The previews are Excel renders. The workbooks contain PivotTables and ordinary charts. The optional [Windows Excel module](Synthetic/03_Excel/Desktop_Extension.bas) for extra pivot controls has not been run.

The [original backup](FMCG_Sales_MIS.zip) and its [checksums](SHA256SUMS.txt) preserve the earlier snapshot. Use the root workbooks for the corrected PivotTable label and product analysis. The workbook under Synthetic/03_Excel is the original version.
