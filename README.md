# FMCG sales and distribution

In 2026-10, selected channels reached 126,490.00 USD million, compared with 125,042.00 a year earlier. This US benchmark is separate from the synthetic operating case in INR.

![Excel dashboard](Excel.png)

## Management question

Compare grocery, beer/wine/liquor retailers and health or personal care stores. These are store classifications. The selected sum does not represent all FMCG products. Check outlet coverage and pack mix in the slowest growing channel before adding new promotions.

## Operating case

D9 in 2025-10 recorded the largest sales shortfall (INR) at 79,509.01. Ties show the first occurrence. Check distributor shortfalls before increasing discounts. Delayed counts orders dispatched more than two calendar days after invoice.


## Downloads

[Project ZIP](FMCG_Sales_MIS.zip) · [Benchmark workbook](Review.xlsx) · [Management PDF](Management.pdf) · [File list and SHA-256 checksums](SHA256SUMS.txt)

Extract the ZIP before opening the files. The file list uses paths inside the archive. It includes the original public extracts, cleaned tables, SQL scripts and exported results. The Synthetic folder holds a separate simulated case. Public and simulated records are never joined.

[Simulated operations workbook](Operations.xlsx)

![Simulated operations dashboard](Operations.png)

Power BI sources are provided as PBIP projects inside the ZIP. Power BI Desktop testing and PBIX export remain outstanding. The images above show spreadsheet dashboards.

# Consumer staples channels

US Census Bureau via FRED, Federal Reserve Bank of St. Louis. Retrieved 23 December 2026. Public domain, citation requested. The CSV files in Raw_Data retain the downloaded bytes. The three store groups are unadjusted. Data can be revised.

* a = [Grocery](https://fred.stlouisfed.org/series/MRTSSM4451USN), USD million. [CSV](https://fred.stlouisfed.org/graph/fredgraph.csv?id=MRTSSM4451USN)
* b = [Beverage stores](https://fred.stlouisfed.org/series/MRTSSM4453USN), USD million. [CSV](https://fred.stlouisfed.org/graph/fredgraph.csv?id=MRTSSM4453USN)
* c = [Health and care](https://fred.stlouisfed.org/series/MRTSSM446USN), USD million. [CSV](https://fred.stlouisfed.org/graph/fredgraph.csv?id=MRTSSM446USN)

One observation per period start and series. The series table defines units and labels. The performance table pivots observations by exact period. The indicator is a+b+c. Raw files are independent of the synthetic operating example.
