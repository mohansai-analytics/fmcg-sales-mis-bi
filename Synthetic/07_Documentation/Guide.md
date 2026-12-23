# Operating guide and reconciliation

## How to review the workbook
Open 03_Excel/MIS_Workbook.xlsx and select Dashboard. Choose calendar year in C5 and India or a state in F5. Compare net sales with target. Negative bars indicate a shortfall. Month 1 means January. Monthly reports the monthly source of all annual KPIs. Insights shows the count of misses and the most negative gap month, plus two dated national findings that stay fixed. Enter a product ID from 1 through 24 in C15 for a product lookup.

Pivot is an independent state-by-year comparison for both years. Refresh it from Cleaned after a source change. Engine aggregates the Monthly results. Cleaned holds the full 2,880-row monthly extract. Raw and Trace show the opening January source and corrected samples for line-level tracing. Full transaction detail lives in the CSV files. Products lists the SKU reference data. Checks compares source controls to workbook totals. Its sample duplicate check expects two copies of the first line. For a different snapshot replace controls only after independent reconciliation.

## Rebuild and refresh
Use Python 3.12 from the extracted project root. Run python tools/test.py for a read-only check. In a separate copy run python tools/build.py to regenerate synthetic input and corrected CSVs with seed 2821. To reprocess supplied CSVs without regeneration run python tools/clean.py. The two scripts overwrite corresponding output files in the copy. Use the supplied master IDs and file naming. Save local edits separately.

For spreadsheet refresh use the 15 columns of Cleaned/monthly.csv in order, excluding the header. Replace Cleaned!B6:P2885 in the workbook as values, preserving numeric months and numeric IDs. Refresh the PivotTable and recalculate. The fixed range assumes 120 distributors for each of 24 months. Resize formulas and pivot source before changing that scope. Compare Checks differences to zero. Power Query code is supplied separately. SQL instructions and the semantic model are in their own folders.

## Data quality and controls
Each source row belongs to one monthly CSV. Corrections.csv records filename, original row including header, invoice and line, field and before/after values. The source contains 80,200 rows. Remove 200 exact repeats by invoice plus line after verifying all attributes agree. There are 80,000 unique accepted lines and zero rejected rows. The cleaner stops on a conflict. Restore 708 product names and 332 state labels by trusted key. Parse 212 dates from day/month/year to ISO format. Multiple corrections may affect one row. No quantities or selling prices were imputed.

| Measure | 2024 | 2025 | Both years |
|---|---:|---:|---:|
| Net revenue (₹) | 84,866,657.85 | 97,449,018.95 | 182,315,676.80 |
| Gross profit (₹) | 21,724,861.47 | 25,516,343.81 | 47,241,205.28 |
| Orders | 14,218 | 15,429 | 29,647 |
| Delayed | 1,935 | 2,059 | 3,994 |
| Target (₹) | 93,339,100 | 100,806,400 | 194,145,500 |

Gross ₹189,272,576.88 less discounts ₹6,956,900.08 reconciles to net. Cost was ₹135,074,471.52. Shipped packs totalled 3,495,564 against 3,517,842 requested.

## Verification record
The initial build caught an out-of-range geography lookup. The corrected generator converts one-based territory IDs to zero-based positions. The first spreadsheet calculation shifted monthly amounts by one column. The corrected export passed the following tests.

* Python checked master relationships, timing, quantities, duplicates, header consistency and target coverage. SQLite independently matched sales, profit, order counts, delayed orders, shipped packs and plan across all 2,880 groups. See SQLite_checks.txt.
* Spreadsheet formula recalculation matched net ₹84,866,657.85 for India 2024, ₹6,273,290.04 for Andhra Pradesh 2025 and ₹97,449,018.95 for India 2025. All six check differences were zero. The default was restored. A LibreOffice round trip preserved the PivotTable object, both dashboard validation rules and the eight headline measures within rounding. No saved cell errors were found. Dashboard.png is a workbook render.
* Excel Desktop dropdown clicks, PivotTable refresh, interactive chart behaviour, Power Query refresh, and Power BI measures remain unverified. No PBIX or Power BI screenshots are included. The Excel charts are ordinary linked charts. The optional desktop extension is separate and untested.

## Optional Windows Excel extension
Inspect Desktop_Extension.bas before using it. Save a disposable copy as XLSM, open the VBA editor, import the module and run AddReviewTools once in the copy. The code adds a Period column, a separate pivot with chart, a state slicer, a timeline and a state-dependent distributor list. Select B27 and then reselect C27 after any state change. The lookup below the pivot covers all dates. Confirm the chart is linked to the pivot and test every control in Excel before distributing. No macros are embedded in the supplied XLSX.
