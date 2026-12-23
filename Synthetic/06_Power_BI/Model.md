# Build the distribution report

Use Power BI Desktop in Import mode. Load Sales with the M query in 04_Power_Query. Import each of the eight Master_Data CSVs as a table using its filename without extension. Use whole numbers for all dimension IDs, sku, requested, packs, quarter_no, late, line_no and discount_bp. Use Date for day_id, month_start, week_monday and all event dates. Use Fixed decimal for INR columns. Keep invoice and order_id as text. Disable automatic date tables. Mark dates using day_id.

## Relationships
Remove automatic relationships. Use single-direction one-to-many filters from each dimension to each fact. Connect dates.day_id to Sales.invoice_date and targets.month_start. Connect territory.geo_id and distributor.dist_id to their matching columns in both facts. Connect product.sku, outlet.outlet_id, rep.rep_id and warehouse.warehouse_id only to Sales. Keep order_date and dispatch_date relationships inactive. Hide fact keys, copied labels, date fields on facts and non-key foreign IDs on dimensions. Use dimension fields for filtering. Never join Sales to targets. Exclude dates outside 2024 and 2025 using dates.month_start. Keep calendar months complete on target pages.

## Measures
Add each expression below with New measure. Format amounts as ₹ with two decimals and ratios as percentages. Month comparisons use the calendar month level. Target coverage assumes all 120 distributors have plans for every month, verified in the source build. Return blank for partial months and unsupported filters.

```dax
Total Revenue = SUM(Sales[gross])
Discounts = SUM(Sales[discount])
Net Sales = SUM(Sales[net])
Gross Profit = [Net Sales] - SUM(Sales[cogs])
Gross Margin % = DIVIDE([Gross Profit],[Net Sales])
Orders = DISTINCTCOUNT(Sales[order_id])
Average Order Value = DIVIDE([Net Sales],[Orders])
Previous Month Sales = CALCULATE([Net Sales], DATEADD('dates'[day_id],-1,MONTH))
Previous Year Sales = CALCULATE([Net Sales], DATEADD('dates'[day_id],-1,YEAR))
MoM Growth = IF(NOT ISBLANK([Previous Month Sales]),DIVIDE([Net Sales]-[Previous Month Sales],[Previous Month Sales]))
YoY Growth = IF(NOT ISBLANK([Previous Year Sales]),DIVIDE([Net Sales]-[Previous Year Sales],[Previous Year Sales]))
Target = 
VAR VisibleDays = COUNTROWS('dates')
VAR FullDays = SUMX(VALUES('dates'[month_start]),DAY(EOMONTH('dates'[month_start],0)))
VAR Unsupported = ISFILTERED('product') || ISFILTERED('outlet') || ISFILTERED('rep') || ISFILTERED('warehouse')
RETURN IF(NOT Unsupported && VisibleDays = FullDays,SUM(targets[target_inr]))
Target Achievement % = DIVIDE(COALESCE([Net Sales],0),[Target])
Variance = IF(NOT ISBLANK([Target]),COALESCE([Net Sales],0)-[Target])
Packs = SUM(Sales[packs])
Fill Rate = DIVIDE([Packs],SUM(Sales[requested]))
Delayed Orders = CALCULATE([Orders],Sales[late]=1)
On Time % = IF([Orders]>0,1-DIVIDE(COALESCE([Delayed Orders],0),[Orders]))
Discount Rate = DIVIDE([Discounts],[Total Revenue])
Heading = "Distribution performance | " & SELECTEDVALUE(territory[state],"Selected markets")
```

## Report design
Use 1280 × 720 pages with 32 px margins. Put page navigation and a reset button above a row of KPI cards. Reserve the lower two thirds for charts and a matrix. Use navy for actuals, blue dashed targets and rust for negative gaps. Show signed values with every colour flag. Set Heading through title conditional formatting.

1. Executive overview. Show revenue, profit, margin, orders and attainment. Use dates.month_start for a two-series actual and target line. Rank states by variance in a bar chart. Sync month and state filters. Use a year and quarter hierarchy derived from dates.
2. Product mix. Add category and SKU slicers. Drill from category into product in a revenue chart. Cross-highlight a monthly units chart. Use a matrix for discount rate, margin, units and prior-year growth. Remove target cards.
3. Market performance. Drill from state to market. Rank distributors by variance using distributor fields, display attainment below 90% in rust and sort ascending. Use the distributor slicer. Show outlets and representative rankings in separate visuals, with interactions into the plan visual disabled.
4. Order service. Compare warehouses by delayed orders and on-time rate. Plot fill rate by month. Add channel and representative slicers. Show requested minus shipped packs beside the operational KPIs.
5. Invoice detail. Add drill-through on distributor.dist_id from the distributor table, keep all filters, include a Back button. Use a searchable invoice slicer. Show invoice, line, outlet, product, order and dispatch dates, packs and net. Disable plan comparisons.
6. Tooltip. Create a hidden tooltip page with month, net, prior-year sales and margin. Assign to product and state points. Set page interactions to filter the detail matrix and highlight compatible charts. Create a reset bookmark per page with default selections and Data enabled. Assign buttons to these bookmarks.

## Desktop acceptance
Select 2025 and all markets. Check net ₹97,449,018.95, orders 15,429 and target ₹100,806,400. Select Andhra Pradesh to check net ₹6,273,290.04. Product filtering should blank the plan. Confirm a one-day filter also blanks the plan. Check drill-through totals match the selected distributor. Reset and test each bookmark, tooltips, hierarchy, cross-highlighting and navigation. Verify January 2024 has blank YoY. Save a PBIX and take screenshots only after completing desktop tests.
