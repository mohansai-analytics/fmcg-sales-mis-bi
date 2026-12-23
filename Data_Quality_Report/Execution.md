# FMCG verification · 23 December 2026

| Check | Outcome |
|---|---|
| Public raw to cleaned | Rebuilt from three FRED extracts. All three output files matched byte for byte. |
| Simulated raw to cleaned | Reprocessed 80,200 lines. Removed 200 duplicates, repaired 708 products, 332 states and 212 invoice dates. Both cleaned files matched byte for byte. Corrections count fields and may overlap. |
| Independent calculation | SQLite matched 2,880 distributor-month groups. |
| PostgreSQL 16.2 | Created separate mis_1 and navodaya_mis databases in single-user mode using server COPY in place of client copy. Executed schema, imports, queries and views. Scripts and CSV inputs allow rebuilding. |
| Public results | Compared all 418 periods and three components with the cleaned table. October 2026 total was 126,490 million USD. |
| Simulated results | All 24 monthly revenue, profit and order totals matched the cleaned monthly file. Two-year net sales of INR 182,315,676.80 and gross profit of INR 47,241,205.28 across 29,647 orders. Three invoice and master exception queries returned zero rows. |
| Excel | Review contains 1,273 formulas and the simulated workbook has 153. Each contains a PivotTable, validation controls, charts and conditional formatting. No error cells before or after a LibreOffice round trip. The public total, prior year and difference matched. India 2025 net, target and variance matched to cents. Native Excel refresh and VBA remain untested. |
| Power BI | Parsed report and model JSON, decompressed 11 embedded tables and checked 10 relationship keys for uniqueness and coverage in the operating model. Matched 80,000 sales rows to the CSV and 418 public totals to the performance table. No Desktop runtime, PBIX export, DAX execution or visual interaction tests. PNGs show spreadsheet dashboards. |

Each Query_Results filename ends in the statement number in the corresponding SQL file, counting CREATE VIEW. Header-only results indicate zero exceptions. Indicators.csv exports SELECT * FROM indicators ORDER BY period. The two databases are independent. Files in Synthetic are entirely simulated.
