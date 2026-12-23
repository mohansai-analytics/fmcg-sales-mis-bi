# Navodaya • FMCG sales and distribution
This editable Power BI project contains synthetic invoice data for India from January 2024 through December 2025. Extract the entire archive to a short local folder on Windows. Keep both project folders beside Sales.pbip.

1. Open Sales.pbip in a current Power BI Desktop installation that supports Power BI projects and the enhanced PBIR report format. If project support is disabled, check File > Options and settings > Options > Preview features and restart after enabling the relevant project features.
2. Choose Home > Refresh. The semantic model stores the nine source tables as compressed snapshots inside Power Query expressions. No separate CSV paths or credentials are needed. Editing the original CSVs will not update this fixed snapshot.
3. On Executive overview, choose Year 2025. Leave quarter, state and distributor clear. Compare the results to the row below. Then select Andhra Pradesh and check ₹6,273,290.04 net sales. Clear slicers using the eraser control. Each page has independent filters.
4. Use Product economics for pack margins, Distribution network for plan gaps, Dispatch and fulfilment for service and Outlet and invoice detail to trace orders. Sort the month axes ascending by Month and the gap chart by gap ascending if needed.
5. After checking the totals and interactions, use File > Save As and choose Power BI Desktop (.pbix) to create a single report file.

## Expected controls in INR

| Selection | Net sales | Plan | Gross profit | Orders |
|---|---:|---:|---:|---:|
| 2024 | 84,866,657.85 | 93,339,100.00 | 21,724,861.47 | 14,218 |
| 2025 | 97,449,018.95 | 100,806,400.00 | 25,516,343.81 | 15,429 |
| Both years | 182,315,676.80 | 194,145,500.00 | 47,241,205.28 | 29,647 |

Gross profit excludes operating expenses. A delay means dispatch more than two calendar days after invoicing. Fill rate divides shipped packs by requested packs. Plan is recorded once per distributor per calendar month. Compare plan only at the full month, territory and distributor levels. Quarterly and yearly totals sum the relevant complete months. Use the Dates dimension for time filters.

## Checks and limits
The build checked JSON parsing, page geometry, model field bindings, 10 relationship key sets, duplicate line keys, snapshot decompression and source totals. The model uses a calendar limited to the two full invoice years. Only invoice date drives reporting. The plan is separate from invoice lines. Measures.md contains the calculation expressions.

Power BI Desktop was unavailable for execution. Schema compatibility, native report rendering, DAX evaluation, refresh, sort order and click interactions remain unverified. No PBIX is included. The project has standard page tabs, slicers and tables. Custom bookmarks, dedicated drill-through and tooltip pages are outside this build.
