# FMCG verification record

## Archive and data

The audit started at GitHub revision b38d2ea9e1011bed3c48acd3d6ce2dc375df18ac. The original archive SHA-256 is e662921098ada66471c9fd7e984fef22bd83ca1344fe7d8a5839befe7a4840f9. All 212 entries passed CRC and size checks. All 211 content files matched the internal checksum list. The manifest itself matched the original portfolio CSV.

[Archive audit](Archive_Audit.csv) compares the original 212 entries and 21 repository files. The old portfolio inventory covered all 212 archive entries and 19 direct files. It omitted the existing .gitignore and portfolio architecture document. No duplicate archive paths or empty files were found. Five identical pairs of configuration files belong to two independent Power BI projects and are retained. The older architecture notes describe synthetic design goals. They are not the data source for the US benchmark.

Public inputs are US Census Bureau series supplied through FRED. See [sources and licensing](../Documentation/Sources.md). Rebuilding the 1,254 records reproduced the cleaned CSVs for 418 months. No duplicate or missing observations occurred.

The Indian distributor is fictional. Its 80,200 input lines included 200 duplicates. Cleaning corrected 708 product labels, 332 blank states and 212 invoice dates. These counts describe field edits, which can overlap. The 80,000 accepted lines and 2,880 distributor-month summaries matched the original cleaned exports byte for byte. See [field definitions](../Synthetic/07_Documentation/Data_Dictionary.md).

## Execution and independent comparisons

PostgreSQL 16.2 ran in single-user mode. The runner created mis_1 and navodaya_mis, replacing client copy paths with equivalent server COPY paths. All 20 prior CSV results reproduced byte for byte. The public series coverage exception query and three invoice integrity checks returned no exceptions.

Run [06_Scorecard.sql](06_Scorecard.sql) after loading navodaya_mis to reproduce [Scorecard.csv](Scorecard.csv). The query aggregates sales before matching each monthly target. All 2,880 keys matched the two Excel source sheets and the company snapshot embedded in the three-page Power BI model. [Reconciliation](Reconciliation.csv) compares five metrics for 24 months. The PBIP column represents the decoded input, not an evaluated DAX measure.

| Simulated operating control | Result |
|---|---:|
| Distinct orders | 29,647 |
| Net sales INR | 182,315,676.80 |
| Gross profit INR | 47,241,205.28 |
| Delayed orders | 3,994 |
| 2025 net sales INR | 97,449,018.95 |
| 2025 plan INR | 100,806,400.00 |
| 2025 gap INR | −3,357,381.05 |

## Workbook and model checks

Review.xlsx contains 1,273 formulas, a PivotTable and one linked chart. The stored PivotTable aggregation was average despite a sum label. The corrected caption is Avg monthly sales. All 105 yearly series averages were checked, including the partial year. Operations.xlsx contains 201 formulas, one PivotTable and two linked charts. Both years for all 15 states matched quarterly SQL rollups. Product review uses 24 SQL product rows and adds margin and sales share formulas. Source workbooks remain in the original ZIP.

Both root files are macro-free. Native PivotCharts and slicers are absent. The separate VBA module is optional and untested. Native Excel refresh and Power Query execution require desktop testing.

[Report definitions](PowerBI_Pages.csv) cover 8 pages, 82 visual definitions and 27 slicers. JSON parsing, visual field references, page bounds, all 11 embedded data tables and 10 relationship key sets were checked. The detailed model includes the same 80,000 sales records and 2,880 plan amounts. The two public-project tables are intentionally disconnected. The projects contain 32 measure definitions. Power BI Desktop was unavailable. Visual rendering, measure execution, cross-filtering, Power Query refresh, screenshots and PBIX export remain outstanding.

### Recalculation test

LibreOffice initially retained cached values in edited test copies. Clearing the formula caches in those copies forced recalculation. With 2025 and Andhra Pradesh selected, net sales changed from INR 97,449,018.95 to INR 6,273,290.04. With H5 set to six, the benchmark trend omitted the oldest six observations and ended at 126,490. No formula error cells were found. The published workbooks retain their original default selections.
