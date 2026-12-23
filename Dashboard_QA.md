# FMCG dashboard verification

## FIXED AND VERIFIED

The new [workbook](Executive.xlsx) shows four annual cards, monthly values, year-on-year changes and a group comparison. [Preview](Executive.png) is the first page of a LibreOffice export. The amber B2 cell changes the operating scope. Source is a hidden static sheet.

* Compared 80,000 synthetic input records with operating controls. Verified 2,880 group-months against [PostgreSQL results](Verification/Scorecard.csv). This pass reads existing SQL exports. State totals use distributor assignments in Synthetic/02_Datasets/Cleaned/monthly.csv. InvoiceDetail/Sales.pbip retains the five detailed pages. The eight 2025 Operations cards match invoice and plan calculations.
* Recomputed 418 external indicators from component fields and checked the [SQL series](Query_Results/Indicators.csv), Review performance column and all six benchmark cards. Public and simulated data stay separate.
* Removed cached formula values from test copies. LibreOffice recalculated all four annual cards for All and Andhra Pradesh, each group's annual figures and 12 monthly rows per selection including prior-year comparison and difference. [Control values](Reconciled.csv) use unrounded ratios. Numeric tolerance was 0.000005 in the stored units.
* Existing workbook XML and charts were checked for broken references and saved error cells. Existing workbooks and original archives are preserved.

## FIXED BUT NOT INDEPENDENTLY VERIFIED

[Management_PBIP.zip](Management_PBIP.zip) contains 8 pages and 82 visuals. The overview opens on synthetic operations and compares Net INR vs Plan INR. Detail compares Profit INR by distributor. The benchmark page remains separate. Visual field references and page bounds passed static checks. Check.dax covers 32 model measures across the included project files. Expected.csv contains source-based expectations, not DAX runtime results.

## BLOCKED BY ENVIRONMENT

This Linux environment has LibreOffice but no native Microsoft Excel or Power BI Desktop. PivotTable refresh, M refresh, slicer interactions, DAX execution, native rendering and PBIX export are untested.

## STILL OPEN

Run each Check.dax in the matching project's DAX query view after refresh. Compare the monthly detail and one filtered selection with Reconciled.csv where the dimensions agree. Test Excel PivotTables and filters, confirm refresh and capture genuine Power BI images before distributing PBIX. See [defects](Dashboard_Defects.csv).
